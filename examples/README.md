# Наши плагины

| Плагин | Папка | Статус |
|---|---|---|
| Chat Stats | `chat-stats/v3/` | v1 ✅ работает · v3 ⚠️ не запускалась |
| Что я пропустил | `catch-up/` | ⚠️ не запускался |
| Досье чата | `chat-dossier/` | ⚠️ не запускался |
| Итоги года | `chat-wrapped/` | ✅ работает в живом чате (2026-12-15) |
| Быстрый ответ | `quick-reply/` | ✅ отправка через `telegram.write.reply` работает в живом чате; ❌ `undo` отвечает `undone`, но не удаляет (2026-12-15) |
| Виджет «Непрочитанное» | `unread-widget/` | ⚠️ не запускался · ставится в проект из шаблона **Widget** |

Каждый проект устроен как в Loom Developer:

```
plugin.json
documents/main.loom
tests/main.mock.json
tests/main.test.loom
```

## Как установить

`chat-wrapped/` и `quick-reply/` используют настоящий формат `plugin.json`, полученный из Loom Developer. Его можно открыть через **Open Existing…** или скопировать файлы в новый проект **Create New Project… → Plugin**.

У `chat-stats`, `catch-up`, `chat-dossier` и `unread-widget` `plugin.json` в старом, реконструированном формате (`entries`/`kind`). Пока его не обновили, надёжнее так:

1. Loom Developer → **Create New Project…** → шаблон **Chart** (для виджета — **Widget**) → имя → **Create**.
2. Заменить `documents/main.loom`, `tests/main.mock.json`, `tests/main.test.loom` файлами из папки плагина.
3. В `plugin.json` (вкладка Form) поменять Name.

## Проверки перед отправкой кода

```
python3 tools/check_brackets.py examples/<плагин>/documents/main.loom
python3 tools/check_api.py examples/<плагин>/documents/main.loom
```
