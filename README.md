# telegram-loom-reference — unofficial Telegram Loom reference

**Loom** is the language and UI framework behind Telegram for macOS (announced December 2026). You write add-ons in it: floating panels, chat-menu actions, widgets, games. There is no public documentation yet. This repo collects what we know: the official demos from the in-app editor, a cheatsheet, a generated API index, working plugins, and rules **confirmed against the real compiler and live Telegram**.

> Not affiliated with Telegram. The demos in `docs/` are copied from the Loom Developer gallery so they can be searched and linked. Everything else here is community work.
>
> 🇷🇺 Основная часть шпаргалки пока на русском — см. [ниже](#по-русски).
> 🇰🇿 Қазақша сипаттама — [төменде](#қазақша).

## Start here

1. Open Loom Developer: Telegram for macOS → Settings → General → **Loom Developer**.
2. Read [`docs/PLATFORM.md`](docs/PLATFORM.md): all 24 places an add-on can appear, every permission, **writing to Telegram** (`telegram.write.*`: send, reply, react, pin, schedule… with the user's approval), network, notifications, limits.
3. Run `sh tools/extract_official_docs.sh`: the **complete official Loom docs** ship inside Telegram.app (31 topics, recipes, Telegram's components and design rules); the script copies them to `docs/official/` on your Mac.
4. Read [`docs/CHEATSHEET.md`](docs/CHEATSHEET.md) (syntax, built-ins, layout, charts, games, the Telegram API patterns).
5. To check whether a `telegram.*` method exists, look it up in [`docs/TELEGRAM-API.md`](docs/TELEGRAM-API.md) (210 methods, generated from the demos).
6. Start from a working plugin: [`examples/chat-wrapped/`](examples/chat-wrapped) is a full project verified in a live chat.

### Let an AI assistant build with you

Loom Developer → **Connect AI Tools** gives a command that exposes Loom to Claude Code, Codex or any MCP app:

```sh
claude mcp add telegram -- '/Applications/Telegram.app/Contents/MacOS/Telegram' --loom-mcp
```

Keep Loom Developer open; Telegram asks you to allow the first connection. The assistant then gets `loom_docs` (the full built-in language docs), `loom_create_project`, `loom_diagnostics` (the real compiler), `loom_screenshot` / `loom_tree` (offline preview), `loom_run` and `loom_logs`. [`CLAUDE.md`](CLAUDE.md) describes the workflow we use.

## Confirmed rules that are not obvious

Each one cost us a failed run. Details and more in the cheatsheet, section *«Подтверждено через MCP»*.

| Topic | What actually happens |
|---|---|
| `plugin.json` | Real format: `documents`, `extensions[{document, id, point, title}]`, `format: 1`, `permissions[{id, required, reason}]`. A `chatMenu` extension opens its own panel; adding `floatingPanel` too gives two identical menu items. |
| `context` | From the chat menu: `{peerId, point: "chatMenu"}`. Run with ▶: no `peerId`. |
| Rate limit | About **6 quick `telegram.*` requests in a row**, then `nil` or silence. Pace requests (~2 s) and retry after ~15 s. Telegram's guide: **4 reads at a time per view**. |
| Too many sources | ~16 `state … from …` sources in one document: some never start. Use one source and change its arguments step by step. |
| Live sources | `messages.inRange` can deliver the same response again. Accept each step once (compare `page.from`). |
| Restarting a source | Only a changed argument restarts it; assigning `"__loading__"` is not enough. |
| `store` | Declare it in `plugin.json` (`{"id": "store", …}`). In *User* access mode every `store.set` shows a review sheet with the JSON. In the offline preview `store.watch` emits nothing. |
| Timers | A timer block cannot call your action `func` (`await is not allowed in a timer`): `emit("x")` and handle `on x()`. The offline preview does not run timers at all. |
| `groupBy` | The key is not the original number: `g.key == 5` fails. Read the key from `g.value[0]`. |
| Functions | A function cannot be passed as a parameter and called. |
| `analytics.messageStats` | Counts over history loaded on this Mac; `countsBySender` is `[{count, peerId, share, title}]`. |

## What's inside

| Path | Contents |
|---|---|
| [`docs/PLATFORM.md`](docs/PLATFORM.md) | Extension points, permissions, `telegram.write.*`, other add-on libraries, limits, overriding Telegram's own screens |
| `docs/official/` | Not in git: run `tools/extract_official_docs.sh` to copy the official docs from your Telegram.app |
| [`docs/CHEATSHEET.md`](docs/CHEATSHEET.md) | Syntax and API cheatsheet, with what is confirmed and what is a guess |
| [`docs/TELEGRAM-API.md`](docs/TELEGRAM-API.md) | Generated index of `telegram.*` and `inbox.*` methods: arguments, live/once, which demo uses it |
| [`docs/basics/`](docs/basics) | Official demos: layout, text, controls, charts, visuals, motion, media, state, storage, async |
| [`docs/telegram/`](docs/telegram) | 26 official demos with real Telegram data |
| [`docs/developer-tools/`](docs/developer-tools) | Editor tools: journal, profile, snapshots, record & replay |
| [`docs/games/`](docs/games) | 2D physics (`p2d`) and 3D (`g3d`) demos |
| [`docs/templates/`](docs/templates) | Official project templates |
| [`examples/`](examples) | Community plugins with their status (verified / not run yet) |
| [`tools/`](tools) | `check_brackets.py`, `check_api.py` (flags names not seen in any demo or verified code), `gen_telegram_api.py`, `extract_official_docs.sh` |

## Contributing

Found something that works, or something that breaks? Open an issue or a PR with the smallest `.loom` snippet that shows it and what Loom Developer said (Errors / Journal tab or the compiler message). Mark it **confirmed** only if it ran in Loom. Never commit real chat data, names or peer ids.

---

## По-русски

Неофициальный справочник по Telegram Loom — языку плагинов Telegram для macOS. Публичной документации нет, поэтому здесь собраны официальные демо из Loom Developer, шпаргалка [`docs/CHEATSHEET.md`](docs/CHEATSHEET.md), справочник API [`docs/TELEGRAM-API.md`](docs/TELEGRAM-API.md) и рабочие плагины в [`examples/`](examples).

С чего начать:

1. Откройте Loom Developer: Telegram → Настройки → Общие → **Loom Developer**.
2. Прочитайте [`docs/PLATFORM.md`](docs/PLATFORM.md): 24 места, где может появиться плагин, все права доступа, запись в Telegram (`telegram.write.*`: отправить, ответить, реакция, закрепить — каждое действие подтверждает пользователь), сеть, уведомления, лимиты.
3. Запустите `sh tools/extract_official_docs.sh`: полная официальная документация Loom лежит внутри Telegram.app, скрипт копирует её в `docs/official/` на вашем Mac.
4. Начните с готового плагина: [`examples/chat-wrapped/`](examples/chat-wrapped) («Итоги года») проверен в живом чате.

Самое ценное — правила, проверенные настоящим компилятором и в живом Telegram: таблица выше, `docs/PLATFORM.md` и раздел шпаргалки «Подтверждено через MCP Loom Developer».

Нашли что-то новое — присылайте issue или PR с минимальным примером и тем, что ответил Loom. Никогда не коммитьте настоящие данные чатов, имена и peer id.

## Қазақша

macOS-қа арналған Telegram-ның плагин тілі — Telegram Loom бойынша бейресми анықтамалық. Ресми жария құжаттама әзірге жоқ, сондықтан мұнда Loom Developer-дегі ресми демолар, қысқаша анықтамалық [`docs/CHEATSHEET.md`](docs/CHEATSHEET.md), API анықтамалығы [`docs/TELEGRAM-API.md`](docs/TELEGRAM-API.md) және жұмыс істейтін плагиндер [`examples/`](examples) жиналған.

Неден бастау керек:

1. Loom Developer-ді ашыңыз: Telegram → Баптаулар → Жалпы → **Loom Developer**.
2. [`docs/PLATFORM.md`](docs/PLATFORM.md) құжатын оқыңыз: плагин пайда бола алатын 24 орын, барлық рұқсаттар, Telegram-ға жазу (`telegram.write.*`: хабар жіберу, жауап беру, реакция қою, бекіту — әр әрекетті пайдаланушы өзі растайды), желі, хабарландырулар, шектеулер.
3. `sh tools/extract_official_docs.sh` скриптін іске қосыңыз: Loom-ның толық ресми құжаттамасы Telegram.app ішінде жатыр, скрипт оны Mac-тағы `docs/official/` қалтасына көшіреді.
4. Дайын плагиннен бастаңыз: [`examples/chat-wrapped/`](examples/chat-wrapped) («Жыл қорытындысы») тірі чатта тексерілген.

Ең құндысы — нағыз компиляторда және тірі Telegram-да тексерілген ережелер: жоғарыдағы кесте, `docs/PLATFORM.md` және қысқаша анықтамалықтағы «Подтверждено через MCP Loom Developer» бөлімі. Құжаттардың негізгі бөлігі әзірге ағылшын және орыс тілдерінде.

Жаңа нәрсе тапсаңыз, шағын мысалмен және Loom не жауап бергенін көрсетіп, issue немесе PR жіберіңіз. Нақты чат деректерін, адам аттарын және peer id-лерді ешқашан коммиттемеңіз.
