#!/usr/bin/env python3
"""Asks the real Loom compiler which names exist, one candidate per document.

The compiler reports one error per document, so each candidate gets its own file.
Error messages give the answer:
  "unknown function plugin.x" / "unknown library x"  -> does not exist
  "plugin.x(a, b?) takes 1…2 arguments"              -> exists, with its signature
  "plugin.x is async; call it with `await`"          -> exists, async
  "plugin.x is a source; use it as `state x = …`"     -> exists, a live source
  "plugin.x is an action; call it in an action block" -> exists, an action
  no error at all                                     -> exists and the call as written compiles

Usage:
  1. Create a plugin project in Loom Developer (or with the MCP tool loom_create_project).
  2. python3 tools/scan_api.py make <project dir> <candidates.txt>
     candidates.txt: one call per line, written as it would be called in an action, e.g.
         plugin.setBadge()
         let x = await plugin.confirm()
         import socket | socket.open()       (text before " | " is extra imports)
         state x = nil from telegram.chats.list(1,2,3,4,5,6,7,8)   (a source: top level; extra args reveal its signature)
  3. Run loom_diagnostics on the project (MCP) or open it in Loom Developer; save the JSON to diag.json.
  4. python3 tools/scan_api.py read <project dir> diag.json
"""
import json
import re
import sys
from pathlib import Path


def make(project, cand_file):
    project = Path(project)
    docs_dir = project / "documents"
    for old in docs_dir.glob("*.loom"):
        old.unlink()
    lines = [l.strip() for l in Path(cand_file).read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")]
    docs = {"main": "documents/main.loom"}
    (docs_dir / "main.loom").write_text('state context = [:]\nText("")\n', encoding="utf-8")
    for i, line in enumerate(lines):
        extra, _, call = line.rpartition(" | ")
        libs = set(re.findall(r"\b([a-z][a-zA-Z0-9]*)\.[a-zA-Z]", call)) - {"x", "context"}
        imports = "".join(f"import {l}\n" for l in sorted(libs)) + (extra.replace("; ", "\n") + "\n" if extra else "")
        body = f"{call}\n" if call.startswith("state ") else f"on f() {{ {call} }}\n"
        (docs_dir / f"s{i}.loom").write_text(f"{imports}state context = [:]\n{body}Text(\"\")\n", encoding="utf-8")
        docs[f"s{i}"] = f"documents/s{i}.loom"
    manifest = {
        "author": "scan", "documents": docs, "format": 1, "id": "dev.api-scan",
        "extensions": [{"document": "main", "id": "m", "point": "floatingPanel", "title": "scan"}],
        "minimumEngineVersion": "1.0.0", "name": "scan", "permissions": [], "version": "1.0.0",
    }
    (project / "plugin.json").write_text(json.dumps(manifest, indent=1), encoding="utf-8")
    (project / "scan-candidates.json").write_text(json.dumps(lines, ensure_ascii=False), encoding="utf-8")
    print(f"{len(lines)} candidates written; now run loom_diagnostics on {project}")


def read(project, diag_file):
    lines = json.loads((Path(project) / "scan-candidates.json").read_text(encoding="utf-8"))
    diags = json.loads(Path(diag_file).read_text(encoding="utf-8"))
    by_doc = {}
    for d in diags:
        m = re.search(r"documents/s(\d+)\.loom", d["file"].replace("\\/", "/"))
        if m and m.group(1) not in by_doc:
            by_doc[int(m.group(1))] = d["message"]
    for i, line in enumerate(lines):
        msg = by_doc.get(i)
        if msg is None:
            verdict = "✅ compiles as written"
        elif msg.startswith("unknown"):
            verdict = "❌ " + msg
        else:
            verdict = "✅ " + msg
        print(f"{line:55s} {verdict}")


if __name__ == "__main__":
    if len(sys.argv) != 4 or sys.argv[1] not in ("make", "read"):
        print(__doc__)
        sys.exit(1)
    (make if sys.argv[1] == "make" else read)(sys.argv[2], sys.argv[3])
