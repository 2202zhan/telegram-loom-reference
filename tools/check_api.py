#!/usr/bin/env python3
"""Ищет в .loom-файле функции, модификаторы и вызовы библиотек, которых нет ни в одном демо из docs/.

Запуск: python3 tools/check_api.py examples/catch-up/documents/main.loom
Совпадение по имени не гарантирует, что аргументы верные: это сигнал «проверить», а не компилятор.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STRING = re.compile(r'"(?:\\.|[^"\\])*"')
COMMENT = re.compile(r"//[^\n]*")
MODIFIER = re.compile(r"\.([a-zA-Z_][a-zA-Z0-9_]*)\s*[({]")
CALL = re.compile(r"(?<![.\w])([a-zA-Z_][a-zA-Z0-9_]*)\s*\(")
LIBCALL = re.compile(r"\b((?:telegram|inbox|store|ui|time|p2d|g3d|events|journal|finder|network|plugin|navigate|socket|bot|audio|motion|format|text)(?:\.[a-zA-Z]+)+)\s*\(")


def clean(text):
    return STRING.sub('""', COMMENT.sub("", text))


def names(text):
    t = clean(text)
    return set(MODIFIER.findall(t)), set(CALL.findall(t)), set(LIBCALL.findall(t))


known_mod, known_call, known_lib = set(), set(), set()
# Эталон: официальные демо + наш код, который уже проверен в живом Telegram.
VERIFIED = [ROOT / "examples" / "chat-stats" / "v1" / "main.loom", ROOT / "examples" / "chat-wrapped" / "documents" / "main.loom", ROOT / "examples" / "quick-reply" / "documents" / "main.loom"]
# Блоки ```loom из docs/PLATFORM.md: проверены компилятором Loom (loom_diagnostics).
# docs/official/ (если извлечена tools/extract_official_docs.sh) попадает в rglob сама.
PLATFORM = ROOT / "docs" / "PLATFORM.md"
sources = [p.read_text(encoding="utf-8") for p in list((ROOT / "docs").rglob("*.loom")) + VERIFIED]
sources += re.findall(r"```loom\n(.*?)```", PLATFORM.read_text(encoding="utf-8"), re.S)
# Имена, которые компилятор подтвердил при сканировании (tools/scan_api.py → tools/data/).
for data in (ROOT / "tools" / "data").glob("*.txt"):
    for line in data.read_text(encoding="utf-8").splitlines():
        m_ = re.search(r"\b((?:telegram|plugin|network|socket|bot|time)(?:\.[a-zA-Z]+)+)\(", line)
        if m_:
            known_lib.add(m_.group(1))
            known_mod.add(m_.group(1).rsplit(".", 1)[1])
# Блоки ```loom из официальной документации (если извлечена).
for md in (ROOT / "docs" / "official").rglob("*.md"):
    for block in re.findall(r"```loom\n(.*?)```", md.read_text(encoding="utf-8"), re.S):
        m_, c_, l_ = names(block)
        known_mod |= m_
        known_call |= c_
        known_lib |= l_
for src in sources:
    m, c, l = names(src)
    known_mod |= m
    known_call |= c
    known_lib |= l

bad = 0
for arg in sys.argv[1:]:
    text = Path(arg).read_text(encoding="utf-8")
    own = set(re.findall(r"\b(?:func|component|async func|on)\s+([a-zA-Z_]\w*)", text))
    # Функции и компоненты из локальных модулей: import util from "./lib/util.loom"
    for mod in re.findall(r'import\s+\w+\s+from\s+"(\./[^"]+)"', text):
        path = Path(arg).parent / mod
        if path.exists():
            own |= set(re.findall(r"\b(?:func|component|let)\s+([a-zA-Z_]\w*)", path.read_text(encoding="utf-8")))
    mods_own = own
    mods, calls, libs = names(text)
    unknown = sorted({f".{m}" for m in mods - known_mod - mods_own} | {c for c in calls - known_call - own} | {l for l in libs - known_lib})
    if unknown:
        bad += 1
        print(f"{arg}: нет в демо → {', '.join(unknown)}")
    else:
        print(f"ok {arg}")
sys.exit(1 if bad else 0)
