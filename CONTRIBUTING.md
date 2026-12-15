# Contributing

This reference is only as good as its evidence. A rule goes in as **confirmed** when it ran in Loom Developer or live Telegram; everything else is marked as a guess.

## Report a finding

Open an issue with the **Finding** template and include:

- the smallest `.loom` snippet that shows it;
- what Loom said: the compiler message, the Errors or Journal tab, or what you saw on screen;
- your Telegram for macOS version.

## Send a pull request

1. Keep the project layout: `plugin.json`, `documents/main.loom`, `tests/main.mock.json`, `tests/main.test.loom`.
2. Run the checks:
   ```sh
   python3 tools/check_brackets.py path/to/main.loom
   python3 tools/check_api.py      path/to/main.loom
   ```
3. If you added a demo, regenerate the index: `python3 tools/gen_telegram_api.py`. Do not edit `docs/TELEGRAM-API.md` or `docs/API-SIGNATURES.md` by hand.
4. Put the status in the plugin's README: ✅ ran in Loom, ⚠️ not run yet, ❌ broken, with the date.

## Privacy

Never commit real chat data, names, phone numbers, usernames or peer ids, not even in mocks or screenshots. Use made-up data.

## Language

English, Russian or Kazakh are all welcome.
