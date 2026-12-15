#!/usr/bin/env python3
"""Builds docs/API-SIGNATURES.md from tools/data/*.txt.

The data files hold what the real Loom compiler (loom_diagnostics, Telegram 13.5.0) reported
for each name, collected with tools/scan_api.py. Re-run the scan after a Telegram update.
"""
from collections import OrderedDict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "tools" / "data"
reads = [l.strip() for l in (DATA / "telegram-reads.txt").read_text(encoding="utf-8").splitlines() if l.strip()]
writes = [l.strip() for l in (DATA / "telegram-writes.txt").read_text(encoding="utf-8").splitlines() if l.strip()]
other = [l.strip().split("|", 2) for l in (DATA / "addon-libraries.txt").read_text(encoding="utf-8").splitlines() if l.strip()]

groups = OrderedDict()
for sig in reads:
    ns = sig.split(".")[1]
    groups.setdefault(ns, []).append(sig)

out = []
out.append("# Add-on API signatures (generated)\n")
out.append("Telegram 13.5.0 for macOS. **Generated** by `tools/gen_signatures.py` from `tools/data/*.txt`. Do not edit by hand.\n")
out.append(
    "Every line below is what the real Loom compiler (`loom_diagnostics`) reported for a plugin document at `user` trust: "
    "the name exists for add-ons, its parameter names, and which are optional (`?`). Collected with `tools/scan_api.py`, "
    "one candidate per document. Return shapes are not known from this; see `PLATFORM.md` and `TELEGRAM-API.md` for the ones seen live.\n"
)
out.append("> Argument **labels are not checked** by the compiler: `f(peerId: x)` compiles even when `f` has no `peerId`. Whether labels or positions decide at run time is not verified, so use the names **and** the order shown here.\n")
out.append(f"## `telegram.*` reads: {len(reads)} live sources\n")
out.append("All of them are sources: `state x = nil from telegram.chats.list(\"root\", 30, nil)`. They need the matching read permission (`messages.read`, `chats.read`, `contacts.read`, `profile.read`, `calls.read`, `stickers.read`, `stories.read`, `gifts.read`, `localization.read`).\n")
for ns, sigs in groups.items():
    out.append(f"### `telegram.{ns}` ({len(sigs)})\n")
    out.append("```")
    out.extend(sigs)
    out.append("```\n")
out.append(f"## `telegram.write.*`: {len(writes)} confirmed writes\n")
out.append("All are `async`: `let r = await telegram.write.sendText(peerId, text)` from a foreground action. Telegram asks the user to approve each one. See `PLATFORM.md` for the approval sheet and the result format.\n")
out.append("```")
out.extend(writes)
out.append("```\n")
out.append("## Other add-on libraries\n")
out.append("Libraries an add-on can import: `telegram`, `plugin`, `store`, `network`, `socket`, `bot`, `audio`, `motion`, `format`, `text`, `time`, `p2d`, `g3d`. "
           "Not available to add-ons (`unknown library`): `ui`, `navigate`, `events`, `scroll`, `inbox`, `finder`, `journal`, `l10n`; these belong to Telegram's own screens or the demo gallery.\n")
out.append("| kind | call | what it does (from Telegram's own description) |")
out.append("|---|---|---|")
for kind, call, desc in other:
    out.append(f"| {kind} | `{call}` | {desc} |")
out.append("")
out.append("`store`: `get(key)`, `keys(prefix)`, `usage()` (pure); `set(key, value)`, `remove(key)`, `clear()` (actions); `flush()` (async); `watch(key, default)` (source).\n")
(ROOT / "docs" / "API-SIGNATURES.md").write_text("\n".join(out), encoding="utf-8")
print(f"docs/API-SIGNATURES.md: {len(reads)} reads, {len(writes)} writes, {len(other)} other")
