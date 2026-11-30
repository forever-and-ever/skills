---
name: draught
description: Apply Draught, the house language for web interfaces, through its shared stylesheet. Use whenever building, restyling, or reviewing the visual design of a house web UI, such as a loopback navigator, LAN panel, or any page a house project serves to a browser.
---

# Draught

Draught is the house web language and the stylesheet that implements it. Its repository, `/home/main/programming/projects/draught`, owns the doctrine in `README.md` and the tokens, primitives and fonts; read the README before designing or reviewing a page. `$ui-doctrine` decides what earns a place; Draught decides how it looks.

- A page links Draught's stylesheet before its own and serves Draught's assets. Rust depends on the `draught` crate with feature `axum`, merges `draught::router()` and links `draught::STYLESHEET`; Python depends on the `draught` package and serves `draught.ASSETS` below `draught.MOUNT`. Both pin a Git revision.
- A product stylesheet adds layout and product classes only. It reads Draught's tokens and defines no palette, typeface, font weight, radius, shadow or dark variant; a product signal binds to a Draught hue by setting `--sig` and `--sig-ink`.
- A Draught primitive replaces any product class with the same role. A rule every product needs belongs in Draught.
- A Draught change reaches a product only when the product bumps its pin and redeploys.
