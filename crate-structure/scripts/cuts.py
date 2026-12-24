#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.14"
# dependencies = []
# ///
"""Rank direct Cargo dependencies by the packages reachable only through them."""

import argparse
import json
import subprocess
from collections import Counter, defaultdict
from collections.abc import Iterable
from dataclasses import asdict, dataclass
from typing import NewType

Package = NewType("Package", str)


@dataclass(frozen=True, slots=True, order=True)
class Variant:
    package: Package
    features: str


type Roots = dict[Package, set[Variant]]
type Edges = dict[Variant, set[Variant]]


@dataclass(frozen=True, slots=True)
class Cut:
    consumer: Package
    dependency: Package
    branch: int
    exclusive: list[Package]


def parse(lines: Iterable[str]) -> tuple[Roots, Edges]:
    roots: Roots = defaultdict(set)
    stack: list[Variant] = []
    edges: Edges = {}
    for row in lines:
        if not row:
            continue
        depth, label, features = row.removesuffix(" (*)").split("|")
        level = int(depth)
        if not 0 <= level <= len(stack) or " v" not in label:
            raise ValueError(f"unexpected cargo tree row: {row!r}")
        node = Variant(Package(label), features)
        edges.setdefault(node, set())
        if level:
            edges[stack[level - 1]].add(node)
        else:
            roots[node.package].add(node)
        stack[level:] = [node]
    if not roots:
        raise ValueError("cargo tree returned no roots")
    return roots, edges


def branches_from(roots: set[Variant], edges: Edges) -> dict[Package, set[Package]]:
    branches: dict[Package, set[Package]] = defaultdict(set)
    for dependency in {child for r in roots for child in edges[r]}:
        seen = roots.copy()
        pending = [dependency]
        while pending:
            node = pending.pop()
            if node in seen:
                continue
            seen.add(node)
            branches[dependency.package].add(node.package)
            pending.extend(edges[node] - seen)
    return dict(branches)


def name(package: Package) -> str:
    return package.partition(" ")[0]


def report(args: argparse.Namespace) -> None:
    scope = [f"--package={args.package}" if args.package else "--workspace"]
    scope += [
        f"--target={args.target}",
        "--edges=normal,build,dev" if args.dev else "--edges=normal,build",
    ]
    if args.features:
        scope.append(f"--features={args.features}")
    if args.no_default_features:
        scope.append("--no-default-features")
    if args.all_features:
        scope.append("--all-features")
    tree = subprocess.check_output(
        [
            "cargo",
            "tree",
            "--frozen",
            "--color=never",
            "--prefix=depth",
            "--format=|{p}|{f}",
            *scope,
        ],
        text=True,
    )
    roots, edges = parse(tree.splitlines())
    reach: dict[Package, list[Package]] = {r: [] for r in sorted(roots)}
    ranked: list[Cut] = []
    for root in sorted(roots):
        branches = branches_from(roots[root], edges)
        # Count distinct first hops, never paths. A diamond below one hop costs once.
        hops = Counter(p for branch in branches.values() for p in branch)
        for member in reach.keys() & hops.keys():
            reach[member].append(root)
        for dep, branch in branches.items():
            lost = sorted(p for p in branch if hops[p] == 1)
            ranked.append(Cut(root, dep, len(branch), lost))
    ranked.sort(key=lambda c: (-len(c.exclusive), c.consumer, c.dependency))
    features: dict[Package, list[str]] = defaultdict(list)
    for node in sorted(edges):
        features[node.package].append(node.features)
    versions = Counter(name(p) for p in features)
    repeated = sorted(p for p, count in versions.items() if count > 1)
    if args.json:
        print(
            json.dumps(
                {
                    "scope": scope,
                    "features": features,
                    "reverse_roots": reach,
                    "multiple_identities": repeated,
                    "cuts": [asdict(c) for c in ranked],
                },
                indent=2,
            )
        )
        return
    print(" ".join(scope))
    print(
        f"Roots: {len(roots)} · Packages including roots: {len(features)} · Names with multiple identities: {len(repeated)}"
    )
    if any(reach.values()):
        print("Reached by other roots:")
        hubs = sorted(reach, key=lambda p: (-len(reach[p]), p))
        for hub in hubs[: args.limit]:
            if reach[hub]:
                print(f"{len(reach[hub]):6}  {name(hub)}")
    print("Exclusive / branch   consumer → direct dependency")
    for cut in ranked[: args.limit]:
        print(
            f"{len(cut.exclusive):9} / {cut.branch:6}   {name(cut.consumer)} → {cut.dependency.partition(' (')[0]}"
        )


def main() -> None:
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument(
        "-p", "--package", help="one package, resolved separately (default: workspace)"
    )
    cli.add_argument(
        "--target", default="host-tuple", help="Cargo target triple (default: host)"
    )
    cli.add_argument("-F", "--features")
    cli.add_argument("--no-default-features", action="store_true")
    cli.add_argument("--all-features", action="store_true")
    cli.add_argument("--dev", action="store_true", help="include development edges")
    cli.add_argument(
        "--json",
        action="store_true",
        help="full local report with source paths and feature sets",
    )
    cli.add_argument(
        "--limit", type=int, default=12, help="rows per section (default: 12)"
    )
    args = cli.parse_args()
    if args.limit < 1:
        cli.error("--limit must be positive")
    try:
        report(args)
    except subprocess.CalledProcessError as error:
        raise SystemExit(error.returncode) from None
    except (OSError, ValueError) as error:
        raise SystemExit(f"cannot survey dependencies: {error}") from None


if __name__ == "__main__":
    main()
