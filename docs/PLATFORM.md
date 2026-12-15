# The Loom add-on platform: where add-ons appear, what they may do, limits

Telegram 13.5.0 for macOS, checked on 2026-12-15.

This page gathers what Telegram itself says about add-ons and what its compiler accepts. Telegram's own AI assistant (Dictator) builds add-ons from an internal guide, *Building interface add-ons in Telegram*. That guide ships inside the app binary but is not served by `loom_docs`. Below it is cited in our own words and checked with `loom_diagnostics`.

Marks used on this page:
- ✅ **compiler**: `loom_diagnostics` accepted it, and rejects a made-up name in the same place. This proves the name exists, not that it works at run time.
- 📖 **guide**: stated in Telegram's built-in guide, not run by us yet.
- 🟢 **live**: ran in a real Telegram account.

## Official docs on your own Mac

The complete language documentation ships inside Telegram.app: 31 topics, recipes, modules, Telegram's components and design rules. Copy it next to this repo:

```sh
sh tools/extract_official_docs.sh      # → docs/official/ (git-ignored)
```

Start with `docs/official/language/start.md`. The same pages are served by the MCP tool `loom_docs <topic>`. Topics: `start`, `state`, `language`, `layout`, `lists`, `overlays`, `input`, `accessibility`, `controls`, `views`, `text`, `theme`, `surface`, `animation`, `testing`, `troubleshooting`, `stdlib`, `recipes`, `screens`, `agents`, `metrics`, `effect-metrics`, `hosting`, `hosting-surfaces`, `specialised`, `shaders`, `physics`, `scene3d`, `glyphs3d`, `game`, `audio`, plus `prelude` and `design` for Telegram.

## Where an add-on can appear (`extensions[].point`)

Every entry in `plugin.json` has the form `{"point", "id", "document", "title"}`. All 24 points below are ✅ compiler. A misspelled point fails with `Cannot initialize LoomPluginPoint from invalid String value …`.

### Foreground points

| point | where it appears | context fields | extra keys |
|---|---|---|---|
| `floatingPanel` 🟢 | A floating window the user can pin, resize, snap or dock. Opened from the chat menu or with `plugin.openPanel(entry)` | `peerId` when opened from a chat | |
| `chatMenu` 🟢 | An item in the chat (or chat list) context menu | `peerId` | |
| `sidePanel` | A panel docked on the right, beside the selected chat | `peerId` | |
| `messageMenu` | An item in a message's context menu | `peerId`, `messageId` | |
| `chatHeader` | Up to two buttons in the chat header | `peerId` | |
| `chatInputAccessory` | A compact strip above the message composer (max 44 pt, ≤ 64 live elements) | `peerId`, `inputPrefix` | |
| `chatListBadge` | A short label on chat-list rows (title ≤ 24 characters), with an action in the chat menu | `peerId` when opened | |
| `chatListMenu` | An item in the chat-list context menu | | |
| `emptyChat` | Shown in an empty chat | | |
| `widget` | A card in the app's widget carousel (compact or medium) | `peerId` if supplied, `widgetSize` | |
| `page` | A full page that replaces the chat area, with Back and an orange Plugin badge. Opened from the chat menu or `plugin.openPage(entry, payload)`. Needs `ui.page` | `peerId`, `payload` | |
| `modal` | One plugin window centred over Telegram. `plugin.openModal(entry, payload)`. Needs `ui.modal` | `payload` | |
| `settings` | A page for the add-on under Settings → Loom Plugins | | |
| `command` | `/trigger arguments` typed in a chat with a person or group | `name`, `arguments`, `peerId` | `"trigger"`: lowercase ASCII |
| `link` | Opened by `tg://plugin?id=<id>&route=<trigger>&payload=…` after the user confirms | `payload` | `"trigger"` |
| `overlay` | Effects drawn over a Telegram area (snow, confetti, glow); transparent, clicks pass through. Needs `ui.overlay` | `target`, `screen`, `peerId`, `payload` | `"target"`: `window`, `leftColumn`, `rightColumn`, `chatList`, `chat`, `profile` or `screen:<screen id>` |

### Background points

These have no view. A background document must implement `on invoke(input)` and finish within 3 s.

| point | runs on | needs |
|---|---|---|
| `timer` | a schedule | `"interval"`: 60 to 86 400 seconds |
| `newMessage` | incoming notification messages; context `peerId`, `messageId`, `event` | `messages.read` |
| `messageEdit` | edited messages | `messages.read` |
| `messageDelete` | deletions in a known chat | `messages.read` |
| `reaction` | reaction notifications | `messages.read` |
| `call` | incoming calls | `calls.read` |
| `readState`, `typing`, `chatListChange`, `storyPosted` | read counters, typing, chat-list changes, new stories | |

📖 The guide adds three rules for background documents:
- They cannot open panels, use `network.get`, request permissions or call `telegram.write.*`.
- They cannot use timers inside.
- To show something, a background document calls `plugin.notify(text)`, or `plugin.overlay(name, payload)`, which an overlay of the same add-on receives as `on overlay(name, payload)`.

## Permissions (`permissions[].id`)

Each entry is `{"id", "required", "reason"}`:
- `reason` is required, non-empty, at most 400 bytes, and the consent sheet shows it.
- Required permissions start on, and the user must keep them on to install. Optional ones start off.
- An unknown id fails with `Unknown permission or invalid destination: <id>`.

All ids in this table are ✅ compiler.

| id | allows |
|---|---|
| `messages.read` 🟢 | Reading messages. Needed for `context.messageId` and for the background message points |
| `messages.write` | `telegram.write.*` message proposals (send, reply, edit, delete, react, pin, …) |
| `chats.read` | Reading chats. Without it or `messages.read`, `context.peerId` is not passed |
| `chats.write` | Chat-level proposals (archive, pin a chat, mute, folders, title, description) |
| `drafts.write` | `telegram.write.saveDraft` |
| `contacts.read`, `contacts.write` | Contacts, `telegram.write.addContact` |
| `profile.read` | Profiles |
| `calls.read` 🟢 | Call history and the `call` point |
| `stickers.read`, `stories.read`, `gifts.read`, `localization.read` | The matching `telegram.*` reads |
| `store` 🟢 | The add-on's private key-value storage |
| `notifications` | `plugin.notify(text)`, at most once every 30 s |
| `network:<host>` | HTTPS GET to that exact lowercase host (`network:api.github.com`). `network:*` is rejected |
| `links:<destination>` | Opening links (`links:telegram` is accepted) |
| `ui.page`, `ui.modal`, `ui.overlay` | The `page`, `modal` and `overlay` points |

Rejected ids (do not exist): `folders.read`, `folders.write`, `profile.write`, `scene3d`, `network:*`.

📖 An add-on can ask for a declined optional permission from a foreground action with `let ok = await plugin.request("chats.read")`. Hidden chats and Secret Chats are never visible to add-ons. Payments, wallets, phone numbers and secret chats are unavailable to add-ons.

## Writing to Telegram: `telegram.write.*` (confirmed writes)

An add-on can **propose** changes. Telegram shows its own write sheet with the target and the content, and the user approves each proposal. Install consent does not count as approval, and neither does the user's request in chat. Because the sheet is drawn by the app, a plugin can never confirm a write itself.

The rules:
- Call them with `await` from a **foreground** action the user triggered (a button), inside `try { } catch err { }`.
- Background points cannot write; the compiler rejects it.
- The result has `status` (for example `"executed"`), `ok` and sometimes `undoToken`. `await telegram.write.undo(token)` proposes the undo, which also needs approval.
- `forward` exists, but the app currently declines it because it cannot verify the exact preview.

🟢 **Live, `telegram.write.reply` (2026-12-15).** Telegram showed its own sheet:
- the title «Send Reply» with the add-on name and the permission (`messages.write`);
- *Action preview* with the text;
- the rows Plugin (name and id), Permission, Chat, Reply to (message id) and Delivery: Normal;
- the line *«This action is recorded in the journal and can be undone within 5 minutes»*;
- the buttons **Approve & Run** and ✕.

After approval the reply was sent, and `await` returned:

```json
{
  "confirmed": true, "ok": true, "status": "executed", "errorCode": null,
  "operation": "telegram.write.reply", "journalId": "wj:5",
  "result": {"messageIds": ["message:0:123456789:1:2"], "peerId": "peer:0:123456789",
             "replyToMessageId": "message:0:123456789:0:7"},
  "undoable": true, "undoToken": "undo:5:0A1B2C3D"
}
```

So:
- read `res.status`, `res.ok` and `res.undoToken`;
- the new message ids are in `res.result.messageIds`;
- undo is possible for 5 minutes.

`await telegram.write.undo(res.undoToken)` returned:

```json
{
  "confirmed": true, "ok": true, "status": "undone", "errorCode": null,
  "operation": "telegram.write.undo", "journalId": "wj:7",
  "result": {"reverted": "telegram.write.reply"},
  "undoable": false, "undoToken": null
}
```

Every write gets a new id in a journal (`wj:<n>`), including the undo itself.

The undo has its own sheet:
- the title «Undo Send Reply»;
- the rows Original action, Target and *Messages to delete* (the message id);
- the line *«Reverting a previous action cannot itself be undone»*;
- the button **Confirm**.

⚠️ **The undo did not delete the reply (Telegram 13.5.0, tried 3 times).** The sheet was approved and `status` came back `"undone"`, yet the message stayed in the chat. Our guess at the cause:
- `reply` returns ids like `message:0:<peer>:1:2`. The third number is the message namespace; `1` is a local, not-yet-sent message in Telegram's database. Messages from the server look like `…:0:7`.
- Once the server confirms the message, it gets a cloud id, and the local id no longer points to anything.
- The undo deletes the stale local id, which does nothing.

Until this is fixed, do not promise users that undo works. To delete a sent message, look up its cloud id (for example with `telegram.chats.lastMessages`), then propose `telegram.write.deleteMessages(peerId, [id])`.

A message with no text (a sticker) has an empty `message.text` (`""`, not `nil`).

All 28 calls below are ✅ compiler, in the form Telegram's own examples use:

```loom
await telegram.write.sendText(peerId, "Shipped v3!")
await telegram.write.reply(peerId, messageId, "Looks great!")
await telegram.write.editMessage(messageId, "Fixed typo")
await telegram.write.deleteMessages(peerId, [messageId])
await telegram.write.forward(peerId, [messageId], toPeerId)     // declined by the app for now
await telegram.write.react(messageId, "👍")
await telegram.write.markRead(peerId, messageId)
await telegram.write.saveDraft(peerId, "Working on notes")
await telegram.write.scheduleMessage(peerId, "Standup reminder", 1796000000)   // unix time
await telegram.write.createPoll(peerId, "Release today?", ["Yes", "Tomorrow"])
await telegram.write.closePoll(messageId)
await telegram.write.pin(peerId, messageId, true)
await telegram.write.unpin(peerId, messageId)
await telegram.write.unpinAllMessages(peerId)
await telegram.write.mute(peerId, 3600)                          // seconds
await telegram.write.unmute(peerId)
await telegram.write.archiveChat(peerId)
await telegram.write.unarchiveChat(peerId)
await telegram.write.pinChat(peerId)
await telegram.write.unpinChat(peerId)
await telegram.write.markChatUnread(peerId)
await telegram.write.addToFolder(2, peerId)                      // folder id
await telegram.write.removeFromFolder(2, peerId)
await telegram.write.setChatTitle(peerId, "Release crew")
await telegram.write.setChatDescription(peerId, "Weekly release notes")
await telegram.write.createTopic(peerId, "Release 3.0")
await telegram.write.closeTopic(peerId, "7")                     // thread id
await telegram.write.reopenTopic(peerId, "7")
await telegram.write.markTopicRead(peerId, "7")
await telegram.write.addContact(peerId, "Alex")
await telegram.write.undo(previous.undoToken)
```

Peer ids look like `peer:2:42`, message ids like `message:2:42:0:7`. Pass them back unchanged.

## More reads than the demos show

These compile ✅ but are missing from [`TELEGRAM-API.md`](TELEGRAM-API.md), which is generated from the demos:

```loom
state h  = nil from telegram.messages.history(peerId: context.peerId, count: 20, cursor: nil)
state u  = nil from telegram.messages.unread(count: 20)          // no peerId: unread(count?, cursor?, folder?, folderId?, includeMuted?)
state rc = nil from telegram.messages.recent(count: 20)
state qr = nil from telegram.messages.quickReplies()
state cp = nil from telegram.contacts.page(count: 20, cursor: nil)
state br = nil from telegram.bots.recommended(peerId: context.peerId)   // exactly 1 argument
state ch = nil from telegram.chats.recommendedChannels()
```

The compiler checks the number of arguments (a wrong count reports `takes N arguments`) but **not the labels**: `unread(peerId: …)` compiled although `unread` has no `peerId`. Exact signatures of every function: [`API-SIGNATURES.md`](API-SIGNATURES.md).

📖 Unread messages come from `telegram.messages.unread`, not from filtering recent ones. Starters in the guide also use these:
- `telegram.chats.lastMessages(peerId:, count:)`;
- `telegram.chats.unreadPeerIds(folder: "root")`;
- `telegram.messages.get(id:)`;
- `telegram.profile.peer(id:)`.

## Other add-on libraries

| call | what it does | needs |
|---|---|---|
| `await network.get(url)` | Returns the text of an HTTPS GET, up to 128 KB, exact hosts only | `network:<host>` |
| `plugin.notify(text)` | Shows a short notice attributed to the add-on, at most once every 30 s | `notifications` |
| `plugin.openPanel(entry)` / `openPage(entry, payload)` / `openModal(entry, payload)` | Opens another entry of the same add-on | `ui.page` / `ui.modal` for the last two |
| `await plugin.openChat(peerId, messageId)` | Opens a chat at a message (async) | |
| `plugin.request(id)` | Asks the user for a declared permission (foreground only) | |
| `plugin.overlay(name, payload)` | Signals this add-on's overlays, also from background | |
| `plugin.remember(key, value)` / `plugin.recall(key, fallback)` | Keeps a tiny value without a store prompt (for example a dragged position) | |
| `store.get/keys/usage/set/remove/clear/flush/watch` | Private storage. `on storeError(reason, key)` runs when a write is refused | `store` |

All of these are ✅ compiler, written exactly as below:

```loom
import plugin
import network
state pos = nil from plugin.recall("pos", 0)
on libs() {
    let text = await network.get("https://api.github.com/zen")
    plugin.notify("Done")
    plugin.openPanel("side")
    plugin.openPage("pg", "payload")
    plugin.openModal("win", "payload")
    await plugin.openChat(context.peerId, context.messageId)   // async: needs await
    plugin.overlay("ping", ["n": 1])
    plugin.remember("pos", 120)
    let ok = await plugin.request("chats.read")
}
```

Of Telegram's own 376 screen libraries (2771 functions, listed in `docs/official/telegram/TelegramLibraries.json`), add-ons may call only those with `user` or `public` access, about 170 functions:
- `ui` (`ui.confirm`, `ui.menu`, `ui.toast`, `ui.pickDate`, …);
- `navigate` (`navigate.link`, `navigate.premium`, …);
- small formatters.

The rest have `app` access and are refused.

## Limits

📖 From the guide. Some numbers are filled in by the app at run time and were not in the text.

- **Package:** 128 files, 64 KB per source file, `plugin.json` up to 64 KiB.
- **Foreground:** a long main-thread run stops the add-on and disables it with a notice.
- **Background:** 3 s per run, 50 ms per turn, one run at a time.
- **Reads:** **4 at a time per view.** This explains what we saw: about 6 quick requests worked, then `nil`, and with ~16 sources some never started. A read result above the size limit is skipped with a notice.
- **Paging:** every paged read returns `items` and `nextCursor` (`nil` on the last page). The guide's pattern, written out and ✅ compiler:

  ```loom
  state cursor = nil
  state rows = []
  state page = nil from telegram.chats.list(folder: "root", count: 30, cursor: cursor)
  on change(name) { if name == "page" { rows = rows + (page.items ?? []) } }
  // on the ScrollView:
  .loadMore(id: "rows", hasMore: page.nextCursor != nil, token: count(rows))
  on loadMore(id) { cursor = page.nextCursor }
  ```

- **Network:** HTTPS GET only, 128 KB, exact hosts.
- **Views:** a `for` over data needs `slice(…)`. Long lists go in a `List` inside a `ScrollView`.

## Changing Telegram itself (screens)

Telegram's own interface is written in Loom too. `loom_list_screens` lists about 500 screens and modules: `main.tabbar`, `chatlist.list`, `chat.input`, `settings.root`, `stories.viewer` and more.

There are two kinds of change:
- **Add-ons** cannot change built-in screens. They only add panels, buttons, badges, widgets and overlays.
- **The user can override a screen** through Loom Developer, or through MCP: `loom_read_screen` → `loom_edit_screen`, with `loom_undo` / `loom_redo` / `loom_history` / `loom_revert_screen`.

From `docs/official/language/screens.md`, an override:
- must keep every `state` slot of the original, or it is rejected and the original is shown;
- reloads in place;
- runs at `user` trust;
- if it does not compile, the current screen stays.

Sign-in, passcode, privacy, security, payments and wallet screens are locked. Shared spacing (`pageInset`, `rowInset`, `sectionGap`, `listRowHeight`, `cardCornerRadius`, …) can be redefined for the whole app with `loom_write_components`.

## Access levels in Loom Developer

📖 A Loom Developer project runs at one of three access levels:
- **`user`**: an ordinary add-on with the consent sheet.
- **`full`**: every declared permission is granted without the consent sheet.
- **`app`**: local only. Telegram's `app` library functions become callable, sensitive ones (sign-in, passcode, sessions, payments) are still refused, and the project cannot be exported or shared.
