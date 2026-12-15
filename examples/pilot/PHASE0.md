# Фаза 0: результаты разведки (Telegram 13.5.0, 2026-12-15)

Пробное дополнение: [`probe/`](probe). Статусы: ✅ работает в живом аккаунте, ❌ не работает, ⏳ ещё не проверено.

| # | Вопрос | Результат |
|---|---|---|
| — | `sidePanel` | ✅ Панель встаёт справа, кнопки Undock и «Закрыть». `context = {peerId, point: "sidePanel"}` |
| — | `page` через `plugin.openPage("pg", payload)` | ✅ Страница вместо чата: «Back», оранжевая метка дополнения. `context = {payload, peerId, point: "page"}`. При установке (▶) Telegram сам открыл `page` с `context = {point: "page"}` |
| — | `time.now(1000)` | ✅ Дробные секунды Unix (`1797322029.0014`). Для `telegram.write.*` округлять через `round()`, иначе `ERR_INVALID_ARGUMENTS` |
| — | `chats.unreadSummary()` | ✅ `{totalUnreadChats, totalUnreadMessages, unreadChats, unreadMessages}` |
| — | `store.set` из панели | ✅ Записано. Окно проверки изменений не появлялось (или не упомянуто) |
| 7 | `telegram.write.saveDraft` | ✅ Окно «Save Draft · drafts.write», строка Draft: Update, «recorded in the journal and **cannot be undone**» |
| 7 | `telegram.write.mute(peerId, 3600)` | ✅ Окно «Mute Chat · chats.write», Duration 3600 seconds, «cannot be undone». `status: executed`, в списке чатов появилась иконка без звука |
| 7 | `telegram.write.scheduleMessage` с дробным временем | ❌ `{"code": "ERR_INVALID_ARGUMENTS", "message": "One or more arguments failed type, range, identifier, or length validation.", "ok": false, "operation": "telegram.write.scheduleMessage", "retryable": false}`. Исправлено через `round()`, перепроверить ⏳ |
| 8 | Модуль `import util from "./lib/util.loom"` | ✅ Компилируется и работает в панели |
| 1 | Общее ли `store` у всех документов | ⏳ Фоновые части пока ничего не записали |
| 2 | `timer` без открытой панели | ⏳ |
| 3 | `newMessage`, `call` | ⏳ |
| 4 | `chatListBadge` | Метку ставит `plugin.setBadge(peerId, label)` (компилятор ✅), в живом аккаунте ⏳ |
| 5 | `chatInputAccessory` | ⏳ |
| 6 | `command` | ⏳ |
| 9 | `events.onNewMessage` | ⏳ `null`, пока в чате нет новых сообщений |

Формат ошибки `telegram.write.*`: `{code, message, ok: false, operation, retryable}`.

Отмена есть только у отправки сообщений (5 минут). У черновика и mute её нет: окна прямо пишут «cannot be undone».

## Полный список API

Сканирование компилятором: каждый кандидат в отдельном документе, так что компилятор сообщает об ошибке для каждого (см. `tools/scan_api.py`). Результат: [`docs/API-SIGNATURES.md`](../../docs/API-SIGNATURES.md):
- 216 функций чтения `telegram.*`, все — источники;
- 31 функция записи;
- библиотеки `plugin`, `network`, `socket`, `bot`.

Дополнениям доступны 13 библиотек. `ui`, `navigate`, `events`, `scroll` им недоступны.
