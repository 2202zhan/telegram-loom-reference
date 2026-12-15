<p align="center">
  <img src="assets/banner.svg" alt="LOOM woven from threads: the unofficial Telegram Loom reference" width="100%">
</p>

<p align="center">
  <img alt="Platform: Telegram for macOS" src="https://img.shields.io/badge/platform-Telegram%20for%20macOS-2AABEE?style=flat-square&logo=telegram&logoColor=white">
  <img alt="Status: unofficial" src="https://img.shields.io/badge/status-unofficial-F5B544?style=flat-square">
  <img alt="Checked with the real compiler" src="https://img.shields.io/badge/checked%20with-real%20compiler-14213D?style=flat-square">
  <img alt="Docs in English, Russian, Kazakh" src="https://img.shields.io/badge/docs-EN%20%7C%20RU%20%7C%20KK-9FB3D1?style=flat-square">
</p>

<p align="center">
  <a href="#start-here">Start here</a> ·
  <a href="#whats-inside">What's inside</a> ·
  <a href="#plugins">Plugins</a> ·
  <a href="#confirmed-rules">Confirmed rules</a> ·
  <a href="#build-with-an-ai-assistant">AI assistant</a> ·
  <a href="#по-русски">По-русски</a> ·
  <a href="#қазақша">Қазақша</a>
</p>

---

**Loom** is the language and UI framework behind Telegram for macOS, announced in December 2026. You write add-ons in it: floating panels, chat-menu actions, widgets, games, even changes to Telegram's own screens. There is no public documentation yet, so this repo collects what is known:

- the official demos from the in-app editor, searchable and linkable;
- a cheatsheet and a generated index of **every add-on function**;
- working plugins, each marked as verified or not yet run;
- rules **confirmed against the real compiler and live Telegram**, not guessed.

| 53 | 216 + 31 | 24 | 6 |
|:---:|:---:|:---:|:---:|
| official demos | `telegram.*` reads + writes | places an add-on can appear | community plugins |

> [!NOTE]
> Not affiliated with Telegram. The demos in `docs/` are copied from the Loom Developer gallery so they can be searched and linked. Everything else is community work.

## Start here

1. **Open Loom Developer:** Telegram for macOS → Settings → General → **Loom Developer**.
2. **Learn the platform:** [`docs/PLATFORM.md`](docs/PLATFORM.md) lists all 24 places an add-on can appear, every permission, **writing to Telegram** (`telegram.write.*`: send, reply, react, pin, schedule, each approved by the user), network, notifications and limits.
3. **Get the official docs:** run `sh tools/extract_official_docs.sh`. The complete Loom docs ship inside Telegram.app (31 topics, recipes, Telegram's components and design rules); the script copies them to `docs/official/` on your Mac.
4. **Learn the syntax:** [`docs/CHEATSHEET.md`](docs/CHEATSHEET.md) covers syntax, built-ins, layout, charts, games and the Telegram API patterns.
5. **Look up a function:** [`docs/API-SIGNATURES.md`](docs/API-SIGNATURES.md) has all 216 `telegram.*` reads, 31 writes and the `plugin`, `network`, `socket` and `bot` libraries, with parameters as the compiler reports them. [`docs/TELEGRAM-API.md`](docs/TELEGRAM-API.md) shows how the demos call them.
6. **Start from a working plugin:** [`examples/chat-wrapped/`](examples/chat-wrapped) is a full project verified in a live chat.

## What's inside

| | Path | Contents |
|---|---|---|
| 🧭 | [`docs/PLATFORM.md`](docs/PLATFORM.md) | Extension points, permissions, `telegram.write.*`, add-on libraries, limits, overriding Telegram's own screens |
| 🔎 | [`docs/API-SIGNATURES.md`](docs/API-SIGNATURES.md) | Every add-on function with its parameters, generated from the real compiler |
| 📝 | [`docs/CHEATSHEET.md`](docs/CHEATSHEET.md) | Syntax and API, with what is confirmed and what is a guess |
| 🗂 | [`docs/TELEGRAM-API.md`](docs/TELEGRAM-API.md) | Generated index of `telegram.*` and `inbox.*`: arguments, live or once, which demo uses it |
| 🧱 | [`docs/basics/`](docs/basics) | 13 official demos: layout, text, controls, charts, visuals, motion, media, state, storage, async |
| ✈️ | [`docs/telegram/`](docs/telegram) | 26 official demos with real Telegram data: chats, search, profiles, stickers, stories, calls, statistics |
| 🎮 | [`docs/games/`](docs/games) | 14 demos: 2D physics (`p2d`) and 3D (`g3d`) |
| 🛠 | [`docs/developer-tools/`](docs/developer-tools) | Editor tools: journal, profile, snapshots, record and replay |
| 📦 | [`docs/templates/`](docs/templates) | Official project templates |
| 🧩 | [`examples/`](examples) | Community plugins with their status |
| ⚙️ | [`tools/`](tools) | Checkers and generators, listed below |
| 📚 | `docs/official/` | Not in git: created on your Mac by `tools/extract_official_docs.sh` |

<details>
<summary><b>Tools</b></summary>

| Script | What it does |
|---|---|
| `check_brackets.py` | Finds unbalanced brackets in a `.loom` file |
| `check_api.py` | Flags functions, modifiers and API calls not seen in any demo or verified code |
| `scan_api.py` | Asks the compiler which names exist, one candidate per document |
| `gen_signatures.py` | Builds `docs/API-SIGNATURES.md` |
| `gen_telegram_api.py` | Builds `docs/TELEGRAM-API.md` from the demos |
| `extract_official_docs.sh` | Copies the official docs out of Telegram.app |

```sh
python3 tools/check_brackets.py examples/<plugin>/documents/main.loom
python3 tools/check_api.py      examples/<plugin>/documents/main.loom
```

</details>

## Plugins

| Plugin | What it does | Status |
|---|---|---|
| [Chat Wrapped](examples/chat-wrapped) | A year in review for a one-on-one chat, from the chat menu | ✅ works in a live chat |
| [Quick Reply](examples/quick-reply) | Reply from templates in the message menu, with undo | ✅ sending works · ❌ undo reports success but keeps the message |
| [Chat Stats](examples/chat-stats) | Floating panel with statistics of the open chat | ✅ v1 works · ⚠️ v3 not run yet |
| [Catch Up](examples/catch-up) | Unread chats, mentions and a word cloud of what you missed | ⚠️ not run yet |
| [Chat Dossier](examples/chat-dossier) | A card about a chat: members, reply times, activity, media | ⚠️ not run yet |
| [Unread Widget](examples/unread-widget) | Unread counter widget | ⚠️ not run yet |

Each project has the Loom Developer layout: `plugin.json`, `documents/main.loom`, `tests/main.mock.json`, `tests/main.test.loom`. Install notes are in [`examples/README.md`](examples/README.md).

## Confirmed rules

Each of these cost a failed run. More in the cheatsheet, section *«Подтверждено через MCP»*.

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
| Argument labels | The compiler checks only how many arguments you pass, not their labels. |
| `analytics.messageStats` | Counts over history loaded on this Mac; `countsBySender` is `[{count, peerId, share, title}]`. |

## Build with an AI assistant

Loom Developer → **Connect AI Tools** gives a command that exposes Loom to Claude Code, Codex or any MCP app:

```sh
claude mcp add telegram -- '/Applications/Telegram.app/Contents/MacOS/Telegram' --loom-mcp
```

Keep Loom Developer open; Telegram asks you to allow the first connection. The assistant then gets `loom_docs` (the built-in language docs), `loom_create_project`, `loom_diagnostics` (the real compiler), `loom_screenshot` and `loom_tree` (offline preview), `loom_run` and `loom_logs`, plus tools that restyle Telegram's own screens. [`CLAUDE.md`](CLAUDE.md) describes the workflow used here.

## Contributing

Found something that works, or something that breaks? See [`CONTRIBUTING.md`](CONTRIBUTING.md), then open an issue or a pull request with the smallest `.loom` snippet that shows it and what Loom Developer said. Mark it **confirmed** only if it ran in Loom. Never commit real chat data, names or peer ids.

---

## По-русски

Неофициальный справочник по Telegram Loom — языку плагинов Telegram для macOS. Публичной документации нет, поэтому здесь собраны официальные демо из Loom Developer, шпаргалка [`docs/CHEATSHEET.md`](docs/CHEATSHEET.md), справочник функций [`docs/API-SIGNATURES.md`](docs/API-SIGNATURES.md) и рабочие плагины в [`examples/`](examples).

С чего начать:

1. Откройте Loom Developer: Telegram → Настройки → Общие → **Loom Developer**.
2. Прочитайте [`docs/PLATFORM.md`](docs/PLATFORM.md): 24 места, где может появиться плагин, все права доступа, запись в Telegram (`telegram.write.*`: отправить, ответить, реакция, закрепить — каждое действие подтверждает пользователь), сеть, уведомления, лимиты.
3. Запустите `sh tools/extract_official_docs.sh`: полная официальная документация Loom лежит внутри Telegram.app, скрипт копирует её в `docs/official/` на вашем Mac.
4. Начните с готового плагина: [`examples/chat-wrapped/`](examples/chat-wrapped) («Итоги года») проверен в живом чате.

Самое ценное — правила, проверенные настоящим компилятором и в живом Telegram: [таблица выше](#confirmed-rules), `docs/PLATFORM.md` и раздел шпаргалки «Подтверждено через MCP Loom Developer».

Нашли что-то новое — присылайте issue или PR с минимальным примером и тем, что ответил Loom. Никогда не коммитьте настоящие данные чатов, имена и peer id.

## Қазақша

macOS-қа арналған Telegram-ның плагин тілі — Telegram Loom бойынша бейресми анықтамалық. Ресми жария құжаттама әзірге жоқ, сондықтан мұнда Loom Developer-дегі ресми демолар, қысқаша анықтамалық [`docs/CHEATSHEET.md`](docs/CHEATSHEET.md), функциялар анықтамалығы [`docs/API-SIGNATURES.md`](docs/API-SIGNATURES.md) және жұмыс істейтін плагиндер [`examples/`](examples) жиналған.

Неден бастау керек:

1. Loom Developer-ді ашыңыз: Telegram → Баптаулар → Жалпы → **Loom Developer**.
2. [`docs/PLATFORM.md`](docs/PLATFORM.md) құжатын оқыңыз: плагин пайда бола алатын 24 орын, барлық рұқсаттар, Telegram-ға жазу (`telegram.write.*`: хабар жіберу, жауап беру, реакция қою, бекіту — әр әрекетті пайдаланушы өзі растайды), желі, хабарландырулар, шектеулер.
3. `sh tools/extract_official_docs.sh` скриптін іске қосыңыз: Loom-ның толық ресми құжаттамасы Telegram.app ішінде жатыр, скрипт оны Mac-тағы `docs/official/` қалтасына көшіреді.
4. Дайын плагиннен бастаңыз: [`examples/chat-wrapped/`](examples/chat-wrapped) («Жыл қорытындысы») тірі чатта тексерілген.

Ең құндысы — нағыз компиляторда және тірі Telegram-да тексерілген ережелер: [жоғарыдағы кесте](#confirmed-rules), `docs/PLATFORM.md` және қысқаша анықтамалықтағы «Подтверждено через MCP Loom Developer» бөлімі. Құжаттардың негізгі бөлігі әзірге ағылшын және орыс тілдерінде.

Жаңа нәрсе тапсаңыз, шағын мысалмен және Loom не жауап бергенін көрсетіп, issue немесе PR жіберіңіз. Нақты чат деректерін, адам аттарын және peer id-лерді ешқашан коммиттемеңіз.
