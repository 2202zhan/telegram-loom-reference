# Add-on API signatures (generated)

Telegram 13.5.0 for macOS. **Generated** by `tools/gen_signatures.py` from `tools/data/*.txt`. Do not edit by hand.

Every line below is what the real Loom compiler (`loom_diagnostics`) reported for a plugin document at `user` trust: the name exists for add-ons, its parameter names, and which are optional (`?`). Collected with `tools/scan_api.py`, one candidate per document. Return shapes are not known from this; see `PLATFORM.md` and `TELEGRAM-API.md` for the ones seen live.

> Argument **labels are not checked** by the compiler: `f(peerId: x)` compiles even when `f` has no `peerId`. Whether labels or positions decide at run time is not verified, so use the names **and** the order shown here.

## `telegram.*` reads: 216 live sources

All of them are sources: `state x = nil from telegram.chats.list("root", 30, nil)`. They need the matching read permission (`messages.read`, `chats.read`, `contacts.read`, `profile.read`, `calls.read`, `stickers.read`, `stories.read`, `gifts.read`, `localization.read`).

### `telegram.analytics` (1)

```
telegram.analytics.messageStats(peerId, from?, to?, maxMessages?, topWordsLimit?)
```

### `telegram.bots` (8)

```
telegram.bots.attachMenu()
telegram.bots.canSendMessages(botId)
telegram.bots.commands(id)
telegram.bots.recentApps()
telegram.bots.recentInline()
telegram.bots.recommended(peerId)
telegram.bots.recommendedAppIds()
telegram.bots.usernameAvailability(username)
```

### `telegram.calls` (4)

```
telegram.calls.cachedDisplayPeers(peerId)
telegram.calls.current(peerId)
telegram.calls.history(scope?, count?, cursor?)
telegram.calls.serverTime()
```

### `telegram.chats` (41)

```
telegram.chats.administeredPublicChannels()
telegram.chats.boostStatus(peerId)
telegram.chats.boostsAndPremium(peerId)
telegram.chats.canCreatePublicChannel(location?)
telegram.chats.communities()
telegram.chats.communitiesState()
telegram.chats.discussionGroups()
telegram.chats.filtered(filter?, folderId?, count?, cursor?)
telegram.chats.folderChats(folderId, count?, cursor?)
telegram.chats.folderStatus()
telegram.chats.folderUpdates(folderId)
telegram.chats.folders()
telegram.chats.foldersSynced()
telegram.chats.inactiveChannels()
telegram.chats.isInCollapsedCommunity(peerId)
telegram.chats.lastMessages(peerId, count?)
telegram.chats.leaveFolderSuggestions(folderId)
telegram.chats.list(folder?, count?, cursor?)
telegram.chats.localChannelIds(count)
telegram.chats.members(peerId, filter?, query?, offset?, count?, cursor?)
telegram.chats.nextOwner(peerId)
telegram.chats.onlineCount(peerId)
telegram.chats.peerUnread(peerId)
telegram.chats.peers(folder?, count?)
telegram.chats.pinnedIds(folder?)
telegram.chats.pinnedTopics(id)
telegram.chats.recentPeers()
telegram.chats.recentSearches()
telegram.chats.recommendedChannelIds(peerId)
telegram.chats.recommendedChannels(peerId?)
telegram.chats.requiresPremium(id)
telegram.chats.searchForumTopics(peerId, query, iconEmojiId?)
telegram.chats.searchLocalPeers(query)
telegram.chats.searchMembers(peerId, query)
telegram.chats.sendAsPeers(peerId)
telegram.chats.suggestions(peerId)
telegram.chats.threads(peerId, isMonoforum?)
telegram.chats.unreadPeerIds(folder?)
telegram.chats.unreadSummary()
telegram.chats.usernameAssignment(peerId?)
telegram.chats.watchFolders()
```

### `telegram.contacts` (6)

```
telegram.contacts.closeFriends()
telegram.contacts.list()
telegram.contacts.page(count?, cursor?, withPresence?)
telegram.contacts.search(query)
telegram.contacts.topIds()
telegram.contacts.withPresence()
```

### `telegram.events` (9)

```
telegram.events.onCall(scope?)
telegram.events.onChatListChange(folder?)
telegram.events.onDelete(peerId?)
telegram.events.onEdit(peerId?)
telegram.events.onNewMessage(filter?, peerId?, incomingOnly?, hasMedia?, query?, minLength?)
telegram.events.onReaction(peerId?, messageId?)
telegram.events.onReadState(peerId?)
telegram.events.onStoryPosted(peerId?)
telegram.events.onTyping(peerId?)
```

### `telegram.feed` (2)

```
telegram.feed.interests()
telegram.feed.search(query, limit)
```

### `telegram.gifts` (6)

```
telegram.gifts.cachedCollectible(slug)
telegram.gifts.catalog()
telegram.gifts.collectible(slug)
telegram.gifts.peer(peerId, filter?, sort?, count?)
telegram.gifts.peerCount(peerId)
telegram.gifts.upgradeAttributes(giftId)
```

### `telegram.localization` (4)

```
telegram.localization.countries(langCode?, forceUpdate?)
telegram.localization.deepLinkInfo(path)
telegram.localization.preview(identifier)
telegram.localization.suggestion(languageCode, extractKeys)
```

### `telegram.messages` (53)

```
telegram.messages.activeLiveLocations()
telegram.messages.around(peerId, messageId, count?)
telegram.messages.author(id)
telegram.messages.byLink(link)
telegram.messages.context(peerId, messageId, before?, after?)
telegram.messages.download(messageId)
telegram.messages.failedGroup(id)
telegram.messages.findAtTime(peerId, threadId, timestamp)
telegram.messages.forDay(peerId, date, tzOffset?, count?, cursor?)
telegram.messages.get(id)
telegram.messages.group(messageId)
telegram.messages.hasSavedPeers()
telegram.messages.history(peerId, count?, cursor?)
telegram.messages.inRange(peerId, from, to, count?, cursor?)
telegram.messages.link(peerId, messageId, isThread?)
telegram.messages.linkPreviews(peerId, messageId?, count?, cursor?)
telegram.messages.load(messageIds)
telegram.messages.locallyDeleted(ids)
telegram.messages.lookupCorrelationId(correlationId)
telegram.messages.media(peerId, filter?, count?, cursor?)
telegram.messages.mediaCounts(peerId)
telegram.messages.peerLiveLocations(peerId)
telegram.messages.pinned(peerId, count?, cursor?)
telegram.messages.quickReplies(onlyRemote?)
telegram.messages.reactors(messageId, reaction?, count?, cursor?)
telegram.messages.readReceipts(messageId)
telegram.messages.readStats(id)
telegram.messages.recent(count?)
telegram.messages.recentHashtags()
telegram.messages.remotelyDeleted(ids)
telegram.messages.resolveLink(slug)
telegram.messages.savedPeerHead()
telegram.messages.savedPeersCount()
telegram.messages.search(peerId, query, limit?)
telegram.messages.searchCount(peerId, query)
telegram.messages.searchHashtag(hashtag, limit?)
telegram.messages.styleExample(slug, num)
telegram.messages.summarize(messageId, toLang?)
telegram.messages.summary(messageId)
telegram.messages.thread(peerId, threadId, count?, cursor?)
telegram.messages.threadInfo(peerId, threadId)
telegram.messages.threadTree(peerId, rootMessageId, maxDepth?, maxNodes?)
telegram.messages.top(peerId)
telegram.messages.transcriptionLanguages(peerId?)
telegram.messages.translate(messageId, toLang, tone?)
telegram.messages.translationAvailability(peerId?)
telegram.messages.unread(count?, cursor?, folder?, folderId?, includeMuted?)
telegram.messages.unseenCounters(peerId)
telegram.messages.unseenMentions(peerId, count?, cursor?)
telegram.messages.unseenReactions(peerId, count?, cursor?)
telegram.messages.unseenReplies(peerId, count?, cursor?)
telegram.messages.watch(id)
telegram.messages.window(peerId, anchorId?, count?, cursor?, direction?)
```

### `telegram.profile` (19)

```
telegram.profile.collectibleUsername(username)
telegram.profile.commonChats(peerId, count?)
telegram.profile.dismissedSuggestions()
telegram.profile.findChannel(channelId)
telegram.profile.info(peerId)
telegram.profile.notificationSounds()
telegram.profile.peer(id)
telegram.profile.photos(peerId)
telegram.profile.presence(peerId)
telegram.profile.resolveUsername(name, ageLimit?)
telegram.profile.savedMusicIds()
telegram.profile.searchRemotePeers(query)
telegram.profile.self()
telegram.profile.similarity(peerId, count?)
telegram.profile.supportId()
telegram.profile.timeZones()
telegram.profile.usernameAvailability(name)
telegram.profile.usernames(peerId)
telegram.profile.validateUsername(name)
```

### `telegram.reactions` (3)

```
telegram.reactions.available()
telegram.reactions.messageEffects()
telegram.reactions.sendAsChannels(useLocalCache)
```

### `telegram.savedMessages` (3)

```
telegram.savedMessages.messages(tag?, count?, cursor?)
telegram.savedMessages.tagCounts()
telegram.savedMessages.tags()
```

### `telegram.search` (6)

```
telegram.search.chats(query, scope?)
telegram.search.count(query, filter?, peerId?, fromPeerId?, minDate?, maxDate?, scope?, folderId?)
telegram.search.gifs(query, cursor?)
telegram.search.hashtag(hashtag, peerId?, count?, cursor?)
telegram.search.messages(query, filter?, peerId?, count?, cursor?, fromPeerId?, minDate?, maxDate?, scope?, folderId?)
telegram.search.ranked(query, peerIds?, filter?, minDate?, maxDate?, count?, cursor?)
```

### `telegram.stars` (2)

```
telegram.stars.balance()
telegram.stars.transactions(direction?, cursor?, count?)
```

### `telegram.stats` (4)

```
telegram.stats.canView(peerId)
telegram.stats.channel(peerId)
telegram.stats.group(peerId)
telegram.stats.message(messageId)
```

### `telegram.stickers` (27)

```
telegram.stickers.archivedPacks(namespace?)
telegram.stickers.cachedPack(reference, forceRemote)
telegram.stickers.emojiCategories(kind?)
telegram.stickers.featuredPacks()
telegram.stickers.greeting()
telegram.stickers.inlineFiles(fileIds)
telegram.stickers.installedItems(namespace)
telegram.stickers.isGifSaved(id)
telegram.stickers.isSaved(id)
telegram.stickers.loadPack(reference, forceActualized, ignoreCache?)
telegram.stickers.localInlineFiles(fileIds)
telegram.stickers.myPacks()
telegram.stickers.packs(namespace?)
telegram.stickers.peerEmojiPack(peerId)
telegram.stickers.peerPack(peerId)
telegram.stickers.recent()
telegram.stickers.saved()
telegram.stickers.savedGifs()
telegram.stickers.search(query, emoticon, inputLanguageCode?, scope?)
telegram.stickers.searchEmoji(query, emoticon, inputLanguageCode?)
telegram.stickers.searchEmojiKeywords(inputLanguageCode, query, completeMatch)
telegram.stickers.searchEmojiPacks(query)
telegram.stickers.searchPacks(query)
telegram.stickers.searchRemoteEmojiPacks(query)
telegram.stickers.searchRemotePacks(query)
telegram.stickers.suggestPackName(title)
telegram.stickers.validatePackName(shortName)
```

### `telegram.stories` (15)

```
telegram.stories.allUploadProgress()
telegram.stories.get(peerId, id)
telegram.stories.link(peerId, id)
telegram.stories.peerActive(peerId)
telegram.stories.peerArchive(peerId)
telegram.stories.peerPinned(peerId)
telegram.stories.peerReady(id, minId)
telegram.stories.peerStats(peerId)
telegram.stories.pendingId(peerId, stableId)
telegram.stories.pendingUploads()
telegram.stories.sendAsChannels()
telegram.stories.sendAsPeers(peerId)
telegram.stories.subscriptions(isHidden, tempKeepNewlyArchived?)
telegram.stories.uploadEvents()
telegram.stories.uploadProgress(stableId)
```

### `telegram.themes` (3)

```
telegram.themes.chatThemes(forceUpdate?, onlyCached?)
telegram.themes.list(forceUpdate?)
telegram.themes.wallpapers(forceUpdate?)
```

## `telegram.write.*`: 31 confirmed writes

All are `async`: `let r = await telegram.write.sendText(peerId, text)` from a foreground action. Telegram asks the user to approve each one. See `PLATFORM.md` for the approval sheet and the result format.

```
telegram.write.addContact(peerId, firstName, lastName?)
telegram.write.addToFolder(folderId, peerId)
telegram.write.archiveChat(peerId)
telegram.write.closePoll(messageId)
telegram.write.closeTopic(peerId, threadId)
telegram.write.createPoll(peerId, question, options, anonymous?, multipleAnswers?, quizCorrectOption?, threadId?)
telegram.write.createTopic(peerId, title)
telegram.write.deleteMessages(peerId, messageIds)
telegram.write.editMessage(messageId, text)
telegram.write.forward(fromPeerId, messageIds, toPeerId, hideAuthor?, silent?)
telegram.write.markChatUnread(peerId)
telegram.write.markRead(peerId, maxMessageId?)
telegram.write.markTopicRead(peerId, threadId)
telegram.write.mute(peerId, durationSeconds?)
telegram.write.pin(peerId, messageId, silent?, bothSides?)
telegram.write.pinChat(peerId)
telegram.write.react(messageId, reaction, remove?)
telegram.write.removeFromFolder(folderId, peerId)
telegram.write.reopenTopic(peerId, threadId)
telegram.write.reply(peerId, replyToMessageId, text, threadId?, silent?)
telegram.write.saveDraft(peerId, text, replyToMessageId?, threadId?)
telegram.write.scheduleMessage(peerId, text, scheduleAt, replyToMessageId?, threadId?, silent?)
telegram.write.sendText(peerId, text, replyToMessageId?, threadId?, silent?)
telegram.write.setChatDescription(peerId, description)
telegram.write.setChatTitle(peerId, title)
telegram.write.unarchiveChat(peerId)
telegram.write.undo(undoToken)
telegram.write.unmute(peerId)
telegram.write.unpin(peerId, messageId)
telegram.write.unpinAllMessages(peerId, threadId?)
telegram.write.unpinChat(peerId)
```

## Other add-on libraries

Libraries an add-on can import: `telegram`, `plugin`, `store`, `network`, `socket`, `bot`, `audio`, `motion`, `format`, `text`, `time`, `p2d`, `g3d`. Not available to add-ons (`unknown library`): `ui`, `navigate`, `events`, `scroll`, `inbox`, `finder`, `journal`, `l10n`; these belong to Telegram's own screens or the demo gallery.

| kind | call | what it does (from Telegram's own description) |
|---|---|---|
| source | `plugin.currentChat()` | {peerId, screen: "chat" or "profile"} of what is open in the main area; nil when nothing or hidden. Needs chats.read or messages.read |
| source | `plugin.grants()` | Live list of permission grants currently allowed |
| source | `plugin.scheduledNotifications()` | Live list of this add-on's scheduled local notifications |
| source | `plugin.recall(key, fallback)` | Value kept with plugin.remember |
| source | `plugin.chromeInsets()` | Insets to keep clear of Telegram's floating controls (entries with "header": "plugin") |
| action | `plugin.notify(text)` | Short notice attributed to the add-on (needs notifications) |
| action | `plugin.setBadge(peerId, label)` | Proposes setting or clearing ("") the chatListBadge label of a chat |
| action | `plugin.cancelNotification(id)` | Proposes cancelling a scheduled notification |
| action | `plugin.openPanel(entry, payload?)` | Opens a declared floating or side panel |
| action | `plugin.openPage(entry, payload?)` | Pushes a declared page in place of the chat (direct click or key) |
| action | `plugin.openModal(entry, payload?)` | Presents a declared plugin window (direct click or key) |
| action | `plugin.overlay(name, payload?)` | Signals this add-on's overlays (also from background), max 4/s, payload ≤ 4 KiB |
| action | `plugin.remember(key, value)` | Keeps a small value without asking: 8 keys × 512 bytes |
| action | `plugin.copyText(text)` | Copies up to 16 KiB on a direct click or key |
| action | `plugin.composeTo(peerId, focus?)` | Points Telegram's composer at a visible chat ("" hides it); Telegram sends only what the user types |
| action | `plugin.passKey()` | Inside on key / on fieldKey: leave this key press to the field or the app |
| action | `plugin.snapshot()` | Renders this add-on's view into an image handle for plugin.share (async; exact arguments not checked) |
| async | `plugin.scheduleNotification(id, at, title, body?)` | Proposes a local reminder for confirmation, up to 32 per add-on |
| async | `plugin.authorizeMuteSchedule(peerIds, startMinute, endMinute)` | Saves a quiet-hours policy for visible chats |
| async | `plugin.confirm(title, message, button?, destructive?)` | Asks the user to confirm an attributed action |
| async | `plugin.request(permission)` | Asks for a declared permission (foreground only) |
| async | `plugin.openChat(peerId, messageId?)` | Navigates to a visible chat and message |
| async | `plugin.openURL(url)` | Confirms opening a public http(s) URL or a Telegram link |
| async | `plugin.share(content)` | Opens Telegram's share sheet with {image (snapshot handle), text, url, peer} within 5 s of a click |
| async | `plugin.pay(link)` | Opens Telegram's Stars payment sheet for an invoice of the manifest's bot |
| async | `network.get(url)` | HTTPS GET to a declared network:<host>, bounded UTF-8 response |
| source | `socket.connect(name, url, format?)` | Keeps a wss:// WebSocket open while the view is open (needs socket:<host>); live {state, reason, code, attempt, retryIn, messages (newest 32), last, received} |
| action | `socket.send(name, value)` | Sends a text frame or JSON, ≤ 16 KiB, 30 messages and 128 KiB per second |
| action | `socket.close(name)` | Closes the socket for good (code 1000) |
| async | `bot.call(name, input?)` | Calls an endpoint of the add-on's own Telegram Serverless bot declared in the manifest; Telegram signs the request for the user |
| source | `time.now(intervalMs)` | Current Unix time in fractional seconds, re-emitted every intervalMs (needs `import time`). Round it before passing to telegram.write.* |

`store`: `get(key)`, `keys(prefix)`, `usage()` (pure); `set(key, value)`, `remove(key)`, `clear()` (actions); `flush()` (async); `watch(key, default)` (source).
