#!/bin/sh
# Copies the official Loom documentation that ships inside Telegram for macOS
# into docs/official/ (git-ignored: it is Telegram's text, we don't redistribute it).
#
#   sh tools/extract_official_docs.sh [/Applications/Telegram.app]
#
# What you get:
#   docs/official/language/*.md         31 topics of the Loom language (start.md first)
#   docs/official/language/recipes/     chat, media and profile recipes with tests and mocks
#   docs/official/language/modules/     reusable modules: vec2, vec3, steer, chase, flight, weather, wind
#   docs/official/telegram/prelude.md   Telegram's components (Screen, Card, Row, PeerRow, ...)
#   docs/official/telegram/prelude.loom their source
#   docs/official/telegram/design.md    Telegram's design rules
#   docs/official/telegram/TelegramLibraries.json  376 libraries of Telegram's own screens,
#                                       2771 functions with access level (app / user / public)
#   docs/official/screens/              source of every Telegram screen shipped as .loom
#   docs/official/VERSION               the Telegram version these came from
set -eu

APP="${1:-/Applications/Telegram.app}"
RES="$APP/Contents/Resources"
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
OUT="$ROOT/docs/official"

if [ ! -d "$RES/Loom_LoomCompiler.bundle" ]; then
    echo "No Loom docs in $APP. Is this Telegram for macOS with Loom?" >&2
    exit 1
fi

rm -rf "$OUT"
mkdir -p "$OUT/language" "$OUT/telegram" "$OUT/screens"

cp -R "$RES/Loom_LoomCompiler.bundle/Contents/Resources/Docs/." "$OUT/language/"
cp "$RES/LoomTelegram_LoomTelegram.bundle/Contents/Resources/"prelude.md \
   "$RES/LoomTelegram_LoomTelegram.bundle/Contents/Resources/"prelude.loom \
   "$RES/LoomTelegram_LoomTelegram.bundle/Contents/Resources/"design.md \
   "$RES/LoomTelegram_LoomTelegram.bundle/Contents/Resources/"TelegramLibraries.json \
   "$OUT/telegram/"

# Screens that ship as readable .loom source (most ship compiled as .loomb).
find "$APP" -name '*.loom' -type f -not -path '*Loom_LoomCompiler.bundle*' | while read -r f; do
    cp "$f" "$OUT/screens/"
done

defaults read "$APP/Contents/Info.plist" CFBundleShortVersionString > "$OUT/VERSION" 2>/dev/null || true

echo "Telegram $(cat "$OUT/VERSION" 2>/dev/null || echo '?'): docs copied to docs/official/"
echo "  $(ls "$OUT/language"/*.md | wc -l | tr -d ' ') language topics, $(ls "$OUT/screens" | wc -l | tr -d ' ') screen sources"
echo "Start with docs/official/language/start.md"
