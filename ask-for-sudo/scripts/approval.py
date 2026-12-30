"""One desktop decision per command. Run only through the façade or socket unit."""

import enum
import os
import selectors
import shlex
import socket
import struct
import subprocess
import sys
import tempfile
from pathlib import Path

RUNTIME = Path("/run/user") / str(os.getuid())
ADDRESS = RUNTIME / "codex-approval" / "request"
ASKPASS = Path(__file__).with_name("codex-sudo-askpass")
LIMIT = 64 * 1024
HEADER = struct.Struct("!BI")
STDOUT, STDERR, STATUS = 1, 2, 3


class Mode(enum.StrEnum):
    ROOT = "root"
    USER = "user"
    HOST = "host"


def validate(mode: Mode, reason: str, args: list[str]) -> None:
    # A desktop install shows the unit text above the separate command field.
    lines = reason.split("\n") if mode is Mode.USER else [reason]
    if not reason.strip() or not all(line.isprintable() for line in lines):
        raise ValueError("give a printable reason")
    if not args or not args[0].startswith("/") or any("\0" in arg for arg in args):
        raise ValueError("use an absolute executable path")
    if mode is Mode.HOST and args != ["/usr/bin/true"]:
        raise ValueError("host authentication takes no command")


def approve(mode: Mode, reason: str, args: list[str]) -> int:
    validate(mode, reason, args)
    # Keep the receipt off the shared runtime mounts. Even a NOPASSWD rule
    # must not turn a request into unattended execution.
    with tempfile.TemporaryDirectory(dir=RUNTIME, prefix="approval-") as private:
        receipt = Path(private) / "present"
        display = " ".join(
            shlex.quote(arg) if arg.isprintable() else ascii(arg) for arg in args
        )
        env = os.environ | {
            "SUDO_ASKPASS": str(ASKPASS),
            # For desktop commands and HOST sessions sudo only checks attendance.
            "CODEX_SUDO_TARGET_UID": "0" if mode is Mode.ROOT else str(os.geteuid()),
            "CODEX_SUDO_HOST_SESSION": "1" if mode is Mode.HOST else "0",
            "CODEX_SUDO_REASON": reason,
            "CODEX_SUDO_COMMAND": display,
            "CODEX_SUDO_ATTENDANCE": str(receipt),
        }
        command = ["/usr/bin/true"]
        if mode is Mode.ROOT:
            # Fixed program, no interpolation. The requested argv is data.
            command = [
                "/usr/bin/sh",
                "-c",
                'test -f "$1" || exit 125; shift; exec "$@"',
                "codex-sudo",
                str(receipt),
                *args,
            ]
        result = subprocess.run(
            [
                "/usr/bin/sudo",
                "-kA",
                "-p",
                "Codex requests administrator authentication.",
                "--",
                *command,
            ],
            stdin=subprocess.DEVNULL,
            env=env,
            check=False,
        )
        if result.returncode:
            return result.returncode
        if not receipt.is_file():
            raise PermissionError("no fresh graphical approval")
    if mode is Mode.USER:
        return subprocess.run(args, stdin=subprocess.DEVNULL, check=False).returncode
    return 0


def send(peer: socket.socket, kind: int, data: bytes) -> None:
    peer.sendall(HEADER.pack(kind, len(data)) + data)


def receive(peer: socket.socket, count: int) -> bytes:
    data = bytearray()
    while len(data) < count:
        chunk = peer.recv(count - len(data))
        if not chunk:
            raise ConnectionError(
                "approval connection closed; check the result before retrying"
            )
        data.extend(chunk)
    return bytes(data)


def check_user(peer: socket.socket) -> None:
    _, uid, _ = struct.unpack(
        "3i", peer.getsockopt(socket.SOL_SOCKET, socket.SO_PEERCRED, 12)
    )
    if uid != os.getuid():
        raise PermissionError("approval socket belongs to another user")


def request(mode: Mode, reason: str, args: list[str]) -> int:
    validate(mode, reason, args)
    if mode is Mode.HOST:
        raise PermissionError("start --host from your own terminal")
    payload = "\0".join((mode, reason, *args)).encode()
    if len(payload) > LIMIT:
        raise ValueError("approval request too large")
    with socket.socket(socket.AF_UNIX) as peer:
        peer.connect(str(ADDRESS))
        check_user(peer)
        send(peer, 0, payload)
        while True:
            kind, count = HEADER.unpack(receive(peer, HEADER.size))
            if count > LIMIT:
                raise ValueError("invalid response")
            data = receive(peer, count)
            if kind == STATUS and len(data) == 1:
                return data[0]
            if kind not in (STDOUT, STDERR):
                raise ValueError("invalid stream")
            output = sys.stdout.buffer if kind == STDOUT else sys.stderr.buffer
            output.write(data)
            output.flush()


def read_review() -> str:
    data = sys.stdin.buffer.read(LIMIT + 1)
    if len(data) > LIMIT:
        raise ValueError("approval request too large")
    return data.decode("utf-8")


def serve(peer: socket.socket) -> int:
    check_user(peer)
    peer.settimeout(10)
    kind, count = HEADER.unpack(receive(peer, HEADER.size))
    if kind or count > LIMIT:
        raise ValueError("invalid request")
    intent, reason, *args = receive(peer, count).decode().split("\0")
    mode = Mode(intent)
    if mode is Mode.HOST:
        raise PermissionError("host admission is never a bridge operation")
    validate(mode, reason, args)
    # Don't inherit the connection as command stdin, accept a client-chosen
    # environment or pass descriptors. The socket unit owns the entire job.
    # Unit text can contain private settings. Never put it in the process list.
    with tempfile.TemporaryFile(dir=RUNTIME) as review:
        review.write(reason.encode())
        review.seek(0)
        return relay(peer, mode, args, review.fileno())


def relay(peer: socket.socket, mode: Mode, args: list[str], review: int) -> int:
    with (
        selectors.DefaultSelector() as streams,
        subprocess.Popen(
            [
                str(ASKPASS.with_name("codex-sudo")),
                "--from-bridge",
                *(["--as-user"] if mode is Mode.USER else []),
                "--review-stdin",
                "--",
                *args,
            ],
            cwd=Path.home(),
            stdin=review,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        ) as process,
    ):
        assert process.stdout and process.stderr
        streams.register(process.stdout, selectors.EVENT_READ, STDOUT)
        streams.register(process.stderr, selectors.EVENT_READ, STDERR)
        streams.register(peer, selectors.EVENT_READ)
        while len(streams.get_map()) > 1:
            for key, _ in streams.select():
                if key.fileobj is peer:
                    process.terminate()
                    return 1
                data = os.read(key.fd, LIMIT)
                if data:
                    send(peer, key.data, data)
                else:
                    streams.unregister(key.fd)
        code = process.wait()
        send(peer, STATUS, bytes([code if code >= 0 else 128 - code]))
    return 0


def main(argv: list[str]) -> int:
    match argv:
        case ["serve"]:
            with socket.socket(fileno=0) as peer:
                return serve(peer)
        case ["request-review", *args]:
            return request(Mode.USER, read_review(), args)
        case ["bridge-review", intent, *args]:
            mode = Mode(intent)
            if mode is Mode.HOST:
                raise PermissionError("host admission is never a bridge operation")
            return approve(mode, read_review(), args)
        case ["request", intent, reason, *args]:
            return request(Mode(intent), reason, args)
        case ["direct", intent, reason, *args]:
            return approve(Mode(intent), reason, args)
        case _:
            raise ValueError("use codex-sudo")


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except (OSError, ValueError) as error:
        raise SystemExit(f"codex-sudo: {error}") from error
