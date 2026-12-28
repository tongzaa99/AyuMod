#!/usr/bin/env python3
"""Apply the AyuGram Desktop background media preload feature patch."""

from __future__ import annotations

import pathlib
import sys


def apply_edits(root: pathlib.Path, rel_path: str, edits: list[tuple[str, str]]) -> None:
    file_path = root / rel_path
    if not file_path.is_file():
        raise FileNotFoundError(f"Missing target file: {file_path}")

    raw = file_path.read_bytes()
    newline = "\r\n" if b"\r\n" in raw else "\n"
    text = raw.decode("utf-8").replace("\r\n", "\n")

    changed = False
    for index, (target, replacement) in enumerate(edits, start=1):
        if replacement in text:
            print(f"[SKIP] {rel_path} (edit #{index} already applied)")
            continue
        if target not in text:
            raise RuntimeError(
                f"Target snippet #{index} not found in {rel_path}:\n{target}"
            )
        count = text.count(target)
        if count != 1:
            raise RuntimeError(
                f"Target snippet #{index} matched {count} times in {rel_path}"
            )
        text = text.replace(target, replacement, 1)
        changed = True
        print(f"[OK]   {rel_path} (edit #{index})")

    if changed:
        out = text.replace("\n", newline).encode("utf-8")
        file_path.write_bytes(out)


def main() -> int:
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <path-to-AyuGramDesktop-root>")
        return 2

    root = pathlib.Path(sys.argv[1]).resolve()
    if not (root / "Telegram" / "SourceFiles").is_dir():
        raise RuntimeError(f"Not a valid AyuGramDesktop root: {root}")

    apply_edits(
        root,
        "Telegram/Resources/langs/lang.strings",
        [
            (
                '"ayu_SaveDeletedMessages" = "Save Deleted Messages";\n'
                '"ayu_SaveMessagesHistory" = "Save Edits History";',
                '"ayu_SaveDeletedMessages" = "Save Deleted Messages";\n'
                '"ayu_SaveMessagesHistory" = "Save Edits History";\n'
                '"ayu_PreloadMedia" = "Preload Media in Background";\n'
                '"ayu_PreloadMediaChats" = "Preload in Chats";\n'
                '"ayu_PreloadMediaPrivate" = "Private Chats";\n'
                '"ayu_PreloadMediaGroups" = "Groups";\n'
                '"ayu_PreloadMediaChannels" = "Channels";\n'
                '"ayu_PreloadMediaMaxSize" = "Max Video/File Preload Size";\n'
                '"ayu_PreloadMediaMaxFolderSize" = "Max Preload Folder Size";\n'
                '"ayu_PreloadMediaPhotosOnly" = "Photos only (0 MB)";\n'
                '"ayu_PreloadMediaUnlimited" = "Unlimited";\n'
                '"ayu_PreloadRecentMedia" = "Preload Recent Media";\n'
                '"ayu_PreloadRecentMediaQueued" = "Preloading media for {item} recent messages...";\n'
                '"ayu_PreloadRecentMediaNone" = "No recent media to preload in this chat.";\n'
                '"ayu_PreloadMediaOnlySelected" = "Only Selected Chats";\n'
                '"ayu_PreloadMediaEnableForChat" = "Enable Auto Preload";\n'
                '"ayu_PreloadMediaDisableForChat" = "Disable Auto Preload";\n'
                '"ayu_PreloadMediaEnabledForChatToast" = "Auto preload enabled for this chat.";\n'
                '"ayu_PreloadMediaDisabledForChatToast" = "Auto preload disabled for this chat.";\n'
                '"ayu_PreloadMediaClearSelected" = "Clear Selected Chats";\n'
                '"ayu_PreloadMediaClearSelectedDone" = "Cleared selected preload chats.";\n'
                '"ayu_PreloadMediaClearCache" = "Clear Preload Cache";\n'
                '"ayu_PreloadMediaClearCacheDone" = "Cleared {item} preloaded files.";\n'
                '"ayu_PreloadMediaClearCacheEmpty" = "Preload cache is already empty.";\n'
                '"ayu_RepostStory" = "Repost Story";\n'
                '"ayu_RepostStoryDone" = "Story reposted.";\n'
                '"ayu_RepostStoryLoading" = "Downloading & reposting story...";\n'
                '"ayu_PreloadMediaDescription" = "Automatically preloads photos and videos from incoming messages in the background so they remain viewable even after Telegram\'s file reference expires (~2 hours) or messages are deleted.";',
            ),
        ],
    )

    apply_edits(
        root,
        "Telegram/SourceFiles/ayu/ayu_settings.h",
        [
            (
                "\t[[nodiscard]] bool saveDeletedMessages() const { return _saveDeletedMessages.current(); }\n"
                "\t[[nodiscard]] bool saveMessagesHistory() const { return _saveMessagesHistory.current(); }\n"
                "\t[[nodiscard]] bool saveForBots() const { return _saveForBots.current(); }",
                "\t[[nodiscard]] bool saveDeletedMessages() const { return _saveDeletedMessages.current(); }\n"
                "\t[[nodiscard]] bool saveMessagesHistory() const { return _saveMessagesHistory.current(); }\n"
                "\t[[nodiscard]] bool saveForBots() const { return _saveForBots.current(); }\n"
                "\t[[nodiscard]] bool preloadMedia() const { return _preloadMedia.current(); }\n"
                "\t[[nodiscard]] int preloadMediaMaxSizeMb() const { return _preloadMediaMaxSizeMb.current(); }\n"
                "\t[[nodiscard]] int preloadMediaMaxFolderSizeMb() const { return _preloadMediaMaxFolderSizeMb.current(); }\n"
                "\t[[nodiscard]] bool preloadMediaPrivate() const { return _preloadMediaPrivate.current(); }\n"
                "\t[[nodiscard]] bool preloadMediaGroups() const { return _preloadMediaGroups.current(); }\n"
                "\t[[nodiscard]] bool preloadMediaChannels() const { return _preloadMediaChannels.current(); }\n"
                "\t[[nodiscard]] bool preloadMediaOnlySelected() const { return _preloadMediaOnlySelected.current(); }\n"
                "\t[[nodiscard]] bool isPreloadMediaWhitelisted(const int64 id) const { return _preloadMediaWhitelistIds.contains(id); }\n"
                "\t[[nodiscard]] const std::unordered_set<int64> &preloadMediaWhitelistIds() const { return _preloadMediaWhitelistIds; }\n"
                "\t[[nodiscard]] int preloadMediaWhitelistCount() const { return _preloadMediaWhitelistCount.current(); }",
            ),
            (
                "\tvoid setSaveDeletedMessages(bool val);\n"
                "\tvoid setSaveMessagesHistory(bool val);\n"
                "\tvoid setSaveForBots(bool val);",
                "\tvoid setSaveDeletedMessages(bool val);\n"
                "\tvoid setSaveMessagesHistory(bool val);\n"
                "\tvoid setSaveForBots(bool val);\n"
                "\tvoid setPreloadMedia(bool val);\n"
                "\tvoid setPreloadMediaMaxSizeMb(int val);\n"
                "\tvoid setPreloadMediaMaxFolderSizeMb(int val);\n"
                "\tvoid setPreloadMediaPrivate(bool val);\n"
                "\tvoid setPreloadMediaGroups(bool val);\n"
                "\tvoid setPreloadMediaChannels(bool val);\n"
                "\tvoid setPreloadMediaOnlySelected(bool val);\n"
                "\tvoid addPreloadMediaWhitelist(int64 id);\n"
                "\tvoid removePreloadMediaWhitelist(int64 id);\n"
                "\tvoid clearPreloadMediaWhitelist();",
            ),
            (
                "\t[[nodiscard]] rpl::producer<bool> saveForBotsValue() const { return _saveForBots.value(); }\n"
                "\t[[nodiscard]] rpl::producer<bool> saveForBotsChanges() const { return _saveForBots.changes(); }",
                "\t[[nodiscard]] rpl::producer<bool> saveForBotsValue() const { return _saveForBots.value(); }\n"
                "\t[[nodiscard]] rpl::producer<bool> saveForBotsChanges() const { return _saveForBots.changes(); }\n"
                "\t[[nodiscard]] rpl::producer<bool> preloadMediaValue() const { return _preloadMedia.value(); }\n"
                "\t[[nodiscard]] rpl::producer<bool> preloadMediaChanges() const { return _preloadMedia.changes(); }\n"
                "\t[[nodiscard]] rpl::producer<int> preloadMediaMaxSizeMbValue() const { return _preloadMediaMaxSizeMb.value(); }\n"
                "\t[[nodiscard]] rpl::producer<int> preloadMediaMaxSizeMbChanges() const { return _preloadMediaMaxSizeMb.changes(); }\n"
                "\t[[nodiscard]] rpl::producer<int> preloadMediaMaxFolderSizeMbValue() const { return _preloadMediaMaxFolderSizeMb.value(); }\n"
                "\t[[nodiscard]] rpl::producer<int> preloadMediaMaxFolderSizeMbChanges() const { return _preloadMediaMaxFolderSizeMb.changes(); }\n"
                "\t[[nodiscard]] rpl::producer<bool> preloadMediaPrivateValue() const { return _preloadMediaPrivate.value(); }\n"
                "\t[[nodiscard]] rpl::producer<bool> preloadMediaPrivateChanges() const { return _preloadMediaPrivate.changes(); }\n"
                "\t[[nodiscard]] rpl::producer<bool> preloadMediaGroupsValue() const { return _preloadMediaGroups.value(); }\n"
                "\t[[nodiscard]] rpl::producer<bool> preloadMediaGroupsChanges() const { return _preloadMediaGroups.changes(); }\n"
                "\t[[nodiscard]] rpl::producer<bool> preloadMediaChannelsValue() const { return _preloadMediaChannels.value(); }\n"
                "\t[[nodiscard]] rpl::producer<bool> preloadMediaChannelsChanges() const { return _preloadMediaChannels.changes(); }\n"
                "\t[[nodiscard]] rpl::producer<bool> preloadMediaOnlySelectedValue() const { return _preloadMediaOnlySelected.value(); }\n"
                "\t[[nodiscard]] rpl::producer<bool> preloadMediaOnlySelectedChanges() const { return _preloadMediaOnlySelected.changes(); }\n"
                "\t[[nodiscard]] rpl::producer<int> preloadMediaWhitelistCountValue() const { return _preloadMediaWhitelistCount.value(); }",
            ),
            (
                "\trpl::variable<bool> _saveDeletedMessages = true;\n"
                "\trpl::variable<bool> _saveMessagesHistory = true;\n"
                "\trpl::variable<bool> _saveForBots = false;",
                "\trpl::variable<bool> _saveDeletedMessages = true;\n"
                "\trpl::variable<bool> _saveMessagesHistory = true;\n"
                "\trpl::variable<bool> _saveForBots = false;\n"
                "\trpl::variable<bool> _preloadMedia = true;\n"
                "\trpl::variable<int> _preloadMediaMaxSizeMb = 50;\n"
                "\trpl::variable<int> _preloadMediaMaxFolderSizeMb = 2048;\n"
                "\trpl::variable<bool> _preloadMediaPrivate = true;\n"
                "\trpl::variable<bool> _preloadMediaGroups = true;\n"
                "\trpl::variable<bool> _preloadMediaChannels = true;\n"
                "\trpl::variable<bool> _preloadMediaOnlySelected = false;\n"
                "\tstd::unordered_set<int64> _preloadMediaWhitelistIds;\n"
                "\trpl::variable<int> _preloadMediaWhitelistCount = 0;",
            ),
        ],
    )

    apply_edits(
        root,
        "Telegram/SourceFiles/ayu/ayu_settings.cpp",
        [
            (
                "\tvalidateRange(_messageBubbleRadius, 0, 16, defaults._messageBubbleRadius);\n"
                "\tvalidateRange(_wideMultiplier, 0.5, 4.0, defaults._wideMultiplier);\n"
                "\tvalidateRange(_avatarCorners, 0, AyuUiSettings::kMaxAvatarCorners, defaults._avatarCorners);",
                "\tvalidateRange(_messageBubbleRadius, 0, 16, defaults._messageBubbleRadius);\n"
                "\tvalidateRange(_wideMultiplier, 0.5, 4.0, defaults._wideMultiplier);\n"
                "\tvalidateRange(_avatarCorners, 0, AyuUiSettings::kMaxAvatarCorners, defaults._avatarCorners);\n"
                "\tvalidateRange(_preloadMediaMaxSizeMb, -1, 4096, defaults._preloadMediaMaxSizeMb);\n"
                "\tvalidateRange(_preloadMediaMaxFolderSizeMb, -1, 102400, defaults._preloadMediaMaxFolderSizeMb);",
            ),
            (
                "void AyuSettings::setSaveForBots(bool val) {\n"
                "\tif (_saveForBots.current() == val) return;\n"
                "\t_saveForBots = val;\n"
                "\tsave();\n"
                "}",
                "void AyuSettings::setSaveForBots(bool val) {\n"
                "\tif (_saveForBots.current() == val) return;\n"
                "\t_saveForBots = val;\n"
                "\tsave();\n"
                "}\n\n"
                "void AyuSettings::setPreloadMedia(bool val) {\n"
                "\tif (_preloadMedia.current() == val) return;\n"
                "\t_preloadMedia = val;\n"
                "\tsave();\n"
                "}\n\n"
                "void AyuSettings::setPreloadMediaMaxSizeMb(int val) {\n"
                "\tif (val < -1) val = -1;\n"
                "\tif (val > 4096) val = 4096;\n"
                "\tif (_preloadMediaMaxSizeMb.current() == val) return;\n"
                "\t_preloadMediaMaxSizeMb = val;\n"
                "\tsave();\n"
                "}\n\n"
                "void AyuSettings::setPreloadMediaMaxFolderSizeMb(int val) {\n"
                "\tif (val < -1) val = -1;\n"
                "\tif (val > 102400) val = 102400;\n"
                "\tif (_preloadMediaMaxFolderSizeMb.current() == val) return;\n"
                "\t_preloadMediaMaxFolderSizeMb = val;\n"
                "\tsave();\n"
                "}\n\n"
                "void AyuSettings::setPreloadMediaPrivate(bool val) {\n"
                "\tif (_preloadMediaPrivate.current() == val) return;\n"
                "\t_preloadMediaPrivate = val;\n"
                "\tsave();\n"
                "}\n\n"
                "void AyuSettings::setPreloadMediaGroups(bool val) {\n"
                "\tif (_preloadMediaGroups.current() == val) return;\n"
                "\t_preloadMediaGroups = val;\n"
                "\tsave();\n"
                "}\n\n"
                "void AyuSettings::setPreloadMediaChannels(bool val) {\n"
                "\tif (_preloadMediaChannels.current() == val) return;\n"
                "\t_preloadMediaChannels = val;\n"
                "\tsave();\n"
                "}\n\n"
                "void AyuSettings::setPreloadMediaOnlySelected(bool val) {\n"
                "\tif (_preloadMediaOnlySelected.current() == val) return;\n"
                "\t_preloadMediaOnlySelected = val;\n"
                "\tsave();\n"
                "}\n\n"
                "void AyuSettings::addPreloadMediaWhitelist(int64 id) {\n"
                "\tif (_preloadMediaWhitelistIds.insert(id).second) {\n"
                "\t\t_preloadMediaWhitelistCount = int(_preloadMediaWhitelistIds.size());\n"
                "\t\tsave();\n"
                "\t}\n"
                "}\n\n"
                "void AyuSettings::removePreloadMediaWhitelist(int64 id) {\n"
                "\tif (_preloadMediaWhitelistIds.erase(id) > 0) {\n"
                "\t\t_preloadMediaWhitelistCount = int(_preloadMediaWhitelistIds.size());\n"
                "\t\tsave();\n"
                "\t}\n"
                "}\n\n"
                "void AyuSettings::clearPreloadMediaWhitelist() {\n"
                "\tif (!_preloadMediaWhitelistIds.empty()) {\n"
                "\t\t_preloadMediaWhitelistIds.clear();\n"
                "\t\t_preloadMediaWhitelistCount = 0;\n"
                "\t\tsave();\n"
                "\t}\n"
                "}",
            ),
            (
                '\t\t{"saveDeletedMessages", s._saveDeletedMessages.current()},\n'
                '\t\t{"saveMessagesHistory", s._saveMessagesHistory.current()},\n'
                '\t\t{"saveForBots", s._saveForBots.current()},',
                '\t\t{"saveDeletedMessages", s._saveDeletedMessages.current()},\n'
                '\t\t{"saveMessagesHistory", s._saveMessagesHistory.current()},\n'
                '\t\t{"saveForBots", s._saveForBots.current()},\n'
                '\t\t{"preloadMedia", s._preloadMedia.current()},\n'
                '\t\t{"preloadMediaMaxSizeMb", s._preloadMediaMaxSizeMb.current()},\n'
                '\t\t{"preloadMediaMaxFolderSizeMb", s._preloadMediaMaxFolderSizeMb.current()},\n'
                '\t\t{"preloadMediaPrivate", s._preloadMediaPrivate.current()},\n'
                '\t\t{"preloadMediaGroups", s._preloadMediaGroups.current()},\n'
                '\t\t{"preloadMediaChannels", s._preloadMediaChannels.current()},\n'
                '\t\t{"preloadMediaOnlySelected", s._preloadMediaOnlySelected.current()},\n'
                '\t\t{"preloadMediaWhitelistIds", s._preloadMediaWhitelistIds},',
            ),
            (
                '\ts._saveDeletedMessages = j.value("saveDeletedMessages", defaults._saveDeletedMessages.current());\n'
                '\ts._saveMessagesHistory = j.value("saveMessagesHistory", defaults._saveMessagesHistory.current());\n'
                '\ts._saveForBots = j.value("saveForBots", defaults._saveForBots.current());',
                '\ts._saveDeletedMessages = j.value("saveDeletedMessages", defaults._saveDeletedMessages.current());\n'
                '\ts._saveMessagesHistory = j.value("saveMessagesHistory", defaults._saveMessagesHistory.current());\n'
                '\ts._saveForBots = j.value("saveForBots", defaults._saveForBots.current());\n'
                '\ts._preloadMedia = j.value("preloadMedia", defaults._preloadMedia.current());\n'
                '\ts._preloadMediaMaxSizeMb = j.value("preloadMediaMaxSizeMb", defaults._preloadMediaMaxSizeMb.current());\n'
                '\ts._preloadMediaMaxFolderSizeMb = j.value("preloadMediaMaxFolderSizeMb", defaults._preloadMediaMaxFolderSizeMb.current());\n'
                '\ts._preloadMediaPrivate = j.value("preloadMediaPrivate", defaults._preloadMediaPrivate.current());\n'
                '\ts._preloadMediaGroups = j.value("preloadMediaGroups", defaults._preloadMediaGroups.current());\n'
                '\ts._preloadMediaChannels = j.value("preloadMediaChannels", defaults._preloadMediaChannels.current());\n'
                '\ts._preloadMediaOnlySelected = j.value("preloadMediaOnlySelected", defaults._preloadMediaOnlySelected.current());\n'
                '\ts._preloadMediaWhitelistIds = j.value("preloadMediaWhitelistIds", defaults._preloadMediaWhitelistIds);\n'
                '\ts._preloadMediaWhitelistCount = int(s._preloadMediaWhitelistIds.size());',
            ),
        ],
    )

    apply_edits(
        root,
        "Telegram/SourceFiles/ayu/utils/telegram_helpers.h",
        [
            (
                "bool isMessageSavable(not_null<HistoryItem *> item);\n"
                "void processMessageDelete(not_null<HistoryItem *> item);",
                "bool isMessageSavable(not_null<HistoryItem *> item);\n"
                "void processMessageDelete(not_null<HistoryItem *> item);\n"
                "void preloadMessageMedia(not_null<HistoryItem *> item, bool ignoreChatFilter = false);\n"
                "int preloadRecentChatMedia(not_null<PeerData *> peer, int limit = 100);\n"
                "int clearPreloadMediaCache(not_null<Main::Session *> session);",
            ),
        ],
    )

    apply_edits(
        root,
        "Telegram/SourceFiles/ayu/utils/telegram_helpers.cpp",
        [
            (
                '#include "data/data_channel.h"\n'
                '#include "data/data_chat.h"\n'
                '#include "data/data_document.h"\n'
                '#include "data/data_forum.h"\n'
                '#include "data/data_forum_topic.h"\n'
                '#include "data/data_histories.h"\n'
                '#include "data/data_peer_id.h"\n'
                '#include "data/data_photo.h"\n'
                '#include "data/data_poll.h"\n'
                '#include "data/data_saved_sublist.h"\n'
                '#include "data/data_session.h"\n'
                '#include "data/data_user.h"\n'
                '#include "data/stickers/data_custom_emoji.h"\n'
                '#include "data/stickers/data_stickers.h"\n'
                '#include "history/history.h"\n'
                '#include "history/history_item.h"\n'
                '#include "history/history_item_components.h"\n'
                '#include "history/history_unread_things.h"\n'
                '#include "lang/lang_keys.h"\n'
                '#include "main/main_account.h"\n'
                '#include "main/main_domain.h"\n'
                '#include "main/main_session.h"\n'
                '#include "styles/style_ayu_styles.h"\n'
                '#include "styles/style_info.h"\n'
                '#include "ui/emoji_config.h"\n'
                '#include "ui/layers/generic_box.h"\n'
                '#include "ui/text/format_values.h"\n'
                '#include "ui/text/text_entity.h"\n'
                '#include "ui/toast/toast.h"\n'
                '#include "window/window_controller.h"\n\n'
                "#include <atomic>\n"
                "#include <functional>\n"
                "#include <latch>\n"
                "#include <QTimer>\n"
                "#include <QtCore/QJsonDocument>\n"
                "#include <QtCore/QJsonObject>",
                '#include "data/data_channel.h"\n'
                '#include "data/data_chat.h"\n'
                '#include "data/data_document.h"\n'
                '#include "data/data_document_media.h"\n'
                '#include "data/data_file_origin.h"\n'
                '#include "data/data_forum.h"\n'
                '#include "data/data_forum_topic.h"\n'
                '#include "data/data_histories.h"\n'
                '#include "data/data_peer_id.h"\n'
                '#include "data/data_photo.h"\n'
                '#include "data/data_photo_media.h"\n'
                '#include "data/data_poll.h"\n'
                '#include "data/data_saved_sublist.h"\n'
                '#include "data/data_session.h"\n'
                '#include "data/data_user.h"\n'
                '#include "data/stickers/data_custom_emoji.h"\n'
                '#include "data/stickers/data_stickers.h"\n'
                '#include "history/history.h"\n'
                '#include "history/history_item.h"\n'
                '#include "history/history_item_components.h"\n'
                '#include "history/history_unread_things.h"\n'
                '#include "history/view/history_view_element.h"\n'
                '#include "lang/lang_keys.h"\n'
                '#include "main/main_account.h"\n'
                '#include "main/main_domain.h"\n'
                '#include "main/main_session.h"\n'
                '#include "storage/storage_account.h"\n'
                '#include "styles/style_ayu_styles.h"\n'
                '#include "styles/style_info.h"\n'
                '#include "ui/emoji_config.h"\n'
                '#include "ui/layers/generic_box.h"\n'
                '#include "ui/text/format_values.h"\n'
                '#include "ui/text/text_entity.h"\n'
                '#include "ui/toast/toast.h"\n'
                '#include "window/window_controller.h"\n\n'
                "#include <algorithm>\n"
                "#include <atomic>\n"
                "#include <deque>\n"
                "#include <functional>\n"
                "#include <latch>\n"
                "#include <QDateTime>\n"
                "#include <QDir>\n"
                "#include <QFile>\n"
                "#include <QFileInfo>\n"
                "#include <QTimer>\n"
                "#include <QtCore/QJsonDocument>\n"
                "#include <QtCore/QJsonObject>",
            ),
            (
                "void processMessageDelete(not_null<HistoryItem*> item) {\n"
                "\tif (!isMessageSavable(item)) {\n"
                "\t\titem->destroy();\n"
                "\t} else {\n"
                "\t\tif (item->ttlDestroyAt() > 0) {\n"
                "\t\t\titem->applyTTL(0);\n"
                "\t\t}\n"
                "\t\titem->setDeleted();\n"
                "\t\tAyuMessages::addDeletedMessage(item);\n"
                "\t}\n"
                "}",
                "void processMessageDelete(not_null<HistoryItem*> item) {\n"
                "\tif (!isMessageSavable(item)) {\n"
                "\t\titem->destroy();\n"
                "\t} else {\n"
                "\t\tpreloadMessageMedia(item);\n"
                "\t\tif (item->ttlDestroyAt() > 0) {\n"
                "\t\t\titem->applyTTL(0);\n"
                "\t\t}\n"
                "\t\titem->setDeleted();\n"
                "\t\tAyuMessages::addDeletedMessage(item);\n"
                "\t}\n"
                "}\n\n"
                "namespace {\n\n"
                "struct PendingPreloadEntry {\n"
                "\tbase::weak_ptr<Main::Session> session;\n"
                "\tFullMsgId itemId;\n"
                "\tbool ignoreChatFilter = false;\n"
                "};\n\n"
                "struct ActivePreloadEntry {\n"
                "\tbase::weak_ptr<Main::Session> session;\n"
                "\tFullMsgId itemId;\n"
                "};\n\n"
                "constexpr auto kMaxConcurrentPreloads = 3;\n"
                "constexpr auto kMaxPendingPreloads = 200;\n\n"
                "std::deque<PendingPreloadEntry> gPendingPreloads;\n"
                "std::vector<ActivePreloadEntry> gActivePreloads;\n"
                "bool gPreloadTimerScheduled = false;\n"
                "crl::time gLastPreloadPruneAt = 0;\n\n"
                "bool shouldPreloadForPeer(not_null<PeerData*> peer) {\n"
                "\tconst auto &settings = AyuSettings::getInstance();\n"
                "\tconst auto dialogId = int64(getDialogIdFromPeer(peer));\n"
                "\tif (settings.preloadMediaOnlySelected()) {\n"
                "\t\treturn settings.isPreloadMediaWhitelisted(dialogId);\n"
                "\t}\n"
                "\tif (settings.isPreloadMediaWhitelisted(dialogId)) {\n"
                "\t\treturn true;\n"
                "\t}\n"
                "\tif (peer->isUser()) {\n"
                "\t\treturn settings.preloadMediaPrivate();\n"
                "\t} else if (peer->isBroadcast()) {\n"
                "\t\treturn settings.preloadMediaChannels();\n"
                "\t}\n"
                "\treturn settings.preloadMediaGroups();\n"
                "}\n\n"
                "void prunePreloadFolderIfNeeded(const QString &dirPath) {\n"
                "\tconst auto maxFolderMb = AyuSettings::getInstance().preloadMediaMaxFolderSizeMb();\n"
                "\tif (maxFolderMb <= 0) {\n"
                "\t\treturn;\n"
                "\t}\n"
                "\tconst auto now = crl::now();\n"
                "\tconstexpr auto kPruneIntervalMs = crl::time(5 * 60 * 1000);\n"
                "\tif (gLastPreloadPruneAt > 0 && (now - gLastPreloadPruneAt) < kPruneIntervalMs) {\n"
                "\t\treturn;\n"
                "\t}\n"
                "\tgLastPreloadPruneAt = now;\n\n"
                "\tauto files = QDir(dirPath).entryInfoList(QDir::Files | QDir::NoDotAndDotDot);\n"
                "\tint64 totalBytes = 0;\n"
                "\tfor (const auto &fi : files) {\n"
                "\t\ttotalBytes += fi.size();\n"
                "\t}\n"
                "\tconst auto maxBytes = int64(maxFolderMb) * 1024 * 1024;\n"
                "\tif (totalBytes <= maxBytes) {\n"
                "\t\treturn;\n"
                "\t}\n"
                "\tstd::sort(files.begin(), files.end(), [](const QFileInfo &a, const QFileInfo &b) {\n"
                "\t\treturn a.lastModified() < b.lastModified();\n"
                "\t});\n"
                "\tconst auto targetBytes = (maxBytes * 9) / 10;\n"
                "\tfor (const auto &fi : files) {\n"
                "\t\tif (totalBytes <= targetBytes) {\n"
                "\t\t\tbreak;\n"
                "\t\t}\n"
                "\t\tconst auto size = fi.size();\n"
                "\t\tif (QFile::remove(fi.absoluteFilePath())) {\n"
                "\t\t\ttotalBytes -= size;\n"
                "\t\t}\n"
                "\t}\n"
                "}\n\n"
                "bool isPreloadItemStillLoading(const ActivePreloadEntry &entry) {\n"
                "\tconst auto session = entry.session.get();\n"
                "\tif (!session) {\n"
                "\t\treturn false;\n"
                "\t}\n"
                "\tconst auto item = session->data().message(entry.itemId);\n"
                "\tif (!item) {\n"
                "\t\treturn false;\n"
                "\t}\n"
                "\tconst auto media = item->media();\n"
                "\tif (!media) {\n"
                "\t\treturn false;\n"
                "\t}\n"
                "\tif (const auto photo = media->photo()) {\n"
                "\t\treturn photo->loading() || photo->videoLoading(Data::PhotoSize::Large);\n"
                "\t}\n"
                "\tif (const auto document = media->document()) {\n"
                "\t\treturn document->loading();\n"
                "\t}\n"
                "\treturn false;\n"
                "}\n\n"
                "bool startPreloadMessageMediaNow(not_null<HistoryItem*> item, bool ignoreChatFilter) {\n"
                "\tif (!item->isRegular()) {\n"
                "\t\treturn false;\n"
                "\t}\n"
                "\tif (!ignoreChatFilter) {\n"
                "\t\tif (!AyuSettings::getInstance().preloadMedia()\n"
                "\t\t\t|| !shouldPreloadForPeer(item->history()->peer)) {\n"
                "\t\t\treturn false;\n"
                "\t\t}\n"
                "\t}\n"
                "\tconst auto media = item->media();\n"
                "\tif (!media) {\n"
                "\t\treturn false;\n"
                "\t}\n"
                "\tconst auto origin = item->fullId();\n"
                "\tif (const auto photo = media->photo()) {\n"
                "\t\tif (photo->isNull() || photo->uploading() || photo->cancelled()) {\n"
                "\t\t\treturn false;\n"
                "\t\t}\n"
                "\t\tauto started = false;\n"
                "\t\tconst auto active = photo->activeMediaView();\n"
                "\t\tif ((!active || !active->loaded())\n"
                "\t\t\t&& !photo->loading()\n"
                "\t\t\t&& !photo->failed(Data::PhotoSize::Large)) {\n"
                "\t\t\tphoto->load(origin, LoadFromCloudOrLocal, true);\n"
                "\t\t\tstarted = true;\n"
                "\t\t}\n"
                "\t\tif (photo->hasVideo()\n"
                "\t\t\t&& !photo->videoLoading(Data::PhotoSize::Large)\n"
                "\t\t\t&& !photo->videoFailed(Data::PhotoSize::Large)) {\n"
                "\t\t\tphoto->loadVideo(Data::PhotoSize::Large, origin);\n"
                "\t\t\tstarted = true;\n"
                "\t\t}\n"
                "\t\treturn started;\n"
                "\t}\n"
                "\tif (const auto document = media->document()) {\n"
                "\t\tif (document->isNull()\n"
                "\t\t\t|| document->status != FileReady\n"
                "\t\t\t|| document->uploading()\n"
                "\t\t\t|| document->cancelled()) {\n"
                "\t\t\treturn false;\n"
                "\t\t}\n"
                "\t\tif (document->hasThumbnail()\n"
                "\t\t\t&& !document->thumbnailLoading()\n"
                "\t\t\t&& !document->thumbnailFailed()) {\n"
                "\t\t\tdocument->loadThumbnail(origin);\n"
                "\t\t}\n"
                "\t\tif (const auto active = document->activeMediaView();\n"
                "\t\t\t\tactive && active->loaded()) {\n"
                "\t\t\treturn false;\n"
                "\t\t}\n"
                "\t\tif (!document->filepath(true).isEmpty() || document->loading()) {\n"
                "\t\t\treturn false;\n"
                "\t\t}\n"
                "\t\tif (document->saveToCache()) {\n"
                "\t\t\tif (document->isAnimation()\n"
                "\t\t\t\t|| document->isVideoMessage()\n"
                "\t\t\t\t|| document->isVoiceMessage()) {\n"
                "\t\t\t\tdocument->save(origin, QString(), LoadFromCloudOrLocal, true);\n"
                "\t\t\t\treturn true;\n"
                "\t\t\t}\n"
                "\t\t\treturn false;\n"
                "\t\t}\n"
                "\t\tconst auto maxSizeMb = AyuSettings::getInstance().preloadMediaMaxSizeMb();\n"
                "\t\tif (maxSizeMb == 0) {\n"
                "\t\t\treturn false;\n"
                "\t\t}\n"
                "\t\tconst auto isPreloadableFile = document->isVideoFile()\n"
                "\t\t\t|| document->isVideoMessage()\n"
                "\t\t\t|| (document->isImage() && !document->sticker());\n"
                "\t\tif (!isPreloadableFile\n"
                "\t\t\t|| document->size <= 0\n"
                "\t\t\t|| (maxSizeMb > 0 && document->size > int64(maxSizeMb) * 1024 * 1024)) {\n"
                "\t\t\treturn false;\n"
                "\t\t}\n"
                "\t\tauto &session = item->history()->session();\n"
                "\t\tconst auto baseDir = session.local().tempDirectory();\n"
                "\t\tif (baseDir.isEmpty()) {\n"
                "\t\t\treturn false;\n"
                "\t\t}\n"
                '\t\tconst auto dirPath = QDir(baseDir).filePath(u"preload"_q);\n'
                "\t\tif (!QDir().mkpath(dirPath)) {\n"
                "\t\t\treturn false;\n"
                "\t\t}\n"
                "\t\tprunePreloadFolderIfNeeded(dirPath);\n"
                "\t\tauto extension = QFileInfo(document->filename()).suffix();\n"
                "\t\tif (extension.isEmpty()) {\n"
                "\t\t\tconst auto mime = Core::MimeTypeForName(document->mimeString());\n"
                "\t\t\tconst auto patterns = mime.globPatterns();\n"
                "\t\t\tif (!patterns.isEmpty()) {\n"
                "\t\t\t\textension = QFileInfo(patterns.front()).suffix();\n"
                "\t\t\t}\n"
                "\t\t}\n"
                "\t\tfor (const auto ch : extension) {\n"
                "\t\t\tif (!ch.isLetterOrNumber()) {\n"
                "\t\t\t\textension.clear();\n"
                "\t\t\t\tbreak;\n"
                "\t\t\t}\n"
                "\t\t}\n"
                "\t\tif (extension.isEmpty()) {\n"
                '\t\t\textension = document->isImage() ? u"jpg"_q : u"mp4"_q;\n'
                "\t\t}\n"
                '\t\tconst auto fileName = u"preload_%1_%2.%3"_q\n'
                "\t\t\t.arg(document->getDC())\n"
                "\t\t\t.arg(document->id)\n"
                "\t\t\t.arg(extension);\n"
                "\t\tconst auto path = QDir(dirPath).filePath(fileName);\n"
                "\t\tconst auto info = QFileInfo(path);\n"
                "\t\tif (info.isFile() && info.size() == document->size) {\n"
                "\t\t\tconst auto loc = Core::FileLocation(path);\n"
                "\t\t\tdocument->setLocation(loc);\n"
                "\t\t\tsession.local().writeFileLocation(document->mediaKey(), loc);\n"
                "\t\t\treturn false;\n"
                "\t\t}\n"
                "\t\tdocument->save(origin, path, LoadFromCloudOrLocal, true);\n"
                "\t\treturn true;\n"
                "\t}\n"
                "\treturn false;\n"
                "}\n\n"
                "void drainPreloadQueue() {\n"
                "\tgActivePreloads.erase(\n"
                "\t\tstd::remove_if(\n"
                "\t\t\tgActivePreloads.begin(),\n"
                "\t\t\tgActivePreloads.end(),\n"
                "\t\t\t[](const ActivePreloadEntry &entry) {\n"
                "\t\t\t\treturn !isPreloadItemStillLoading(entry);\n"
                "\t\t\t}),\n"
                "\t\tgActivePreloads.end());\n\n"
                "\twhile (int(gActivePreloads.size()) < kMaxConcurrentPreloads\n"
                "\t\t\t&& !gPendingPreloads.empty()) {\n"
                "\t\tauto entry = std::move(gPendingPreloads.front());\n"
                "\t\tgPendingPreloads.pop_front();\n"
                "\t\tconst auto session = entry.session.get();\n"
                "\t\tif (!session) {\n"
                "\t\t\tcontinue;\n"
                "\t\t}\n"
                "\t\tconst auto item = session->data().message(entry.itemId);\n"
                "\t\tif (!item) {\n"
                "\t\t\tcontinue;\n"
                "\t\t}\n"
                "\t\tif (startPreloadMessageMediaNow(item, entry.ignoreChatFilter)) {\n"
                "\t\t\tgActivePreloads.push_back({ entry.session, entry.itemId });\n"
                "\t\t}\n"
                "\t}\n\n"
                "\tif (!gPendingPreloads.empty() && !gPreloadTimerScheduled) {\n"
                "\t\tgPreloadTimerScheduled = true;\n"
                "\t\tQTimer::singleShot(800, [] {\n"
                "\t\t\tgPreloadTimerScheduled = false;\n"
                "\t\t\tdrainPreloadQueue();\n"
                "\t\t});\n"
                "\t}\n"
                "}\n\n"
                "} // namespace\n\n"
                "void preloadMessageMedia(not_null<HistoryItem*> item, bool ignoreChatFilter) {\n"
                "\tif (!item->isRegular() || !item->media()) {\n"
                "\t\treturn;\n"
                "\t}\n"
                "\tif (!ignoreChatFilter) {\n"
                "\t\tif (!AyuSettings::getInstance().preloadMedia()\n"
                "\t\t\t|| !shouldPreloadForPeer(item->history()->peer)) {\n"
                "\t\t\treturn;\n"
                "\t\t}\n"
                "\t}\n"
                "\tconst auto fullId = item->fullId();\n"
                "\tfor (const auto &active : gActivePreloads) {\n"
                "\t\tif (active.itemId == fullId) {\n"
                "\t\t\treturn;\n"
                "\t\t}\n"
                "\t}\n"
                "\tfor (const auto &pending : gPendingPreloads) {\n"
                "\t\tif (pending.itemId == fullId) {\n"
                "\t\t\treturn;\n"
                "\t\t}\n"
                "\t}\n"
                "\tif (int(gPendingPreloads.size()) >= kMaxPendingPreloads) {\n"
                "\t\tgPendingPreloads.pop_front();\n"
                "\t}\n"
                "\tgPendingPreloads.push_back({\n"
                "\t\tbase::make_weak(&item->history()->session()),\n"
                "\t\tfullId,\n"
                "\t\tignoreChatFilter,\n"
                "\t});\n"
                "\tdrainPreloadQueue();\n"
                "}\n\n"
                "int preloadRecentChatMedia(not_null<PeerData*> peer, int limit) {\n"
                "\tconst auto history = peer->owner().historyLoaded(peer);\n"
                "\tif (!history || limit <= 0) {\n"
                "\t\treturn 0;\n"
                "\t}\n"
                "\tauto queued = 0;\n"
                "\tfor (auto bIt = history->blocks.rbegin();\n"
                "\t\t\tbIt != history->blocks.rend() && queued < limit;\n"
                "\t\t\t++bIt) {\n"
                "\t\tconst auto &block = *bIt;\n"
                "\t\tfor (auto mIt = block->messages.rbegin();\n"
                "\t\t\t\tmIt != block->messages.rend() && queued < limit;\n"
                "\t\t\t\t++mIt) {\n"
                "\t\t\tconst auto item = (*mIt)->data();\n"
                "\t\t\tif (!item->isRegular()) {\n"
                "\t\t\t\tcontinue;\n"
                "\t\t\t}\n"
                "\t\t\tconst auto media = item->media();\n"
                "\t\t\tif (!media || (!media->photo() && !media->document())) {\n"
                "\t\t\t\tcontinue;\n"
                "\t\t\t}\n"
                "\t\t\tpreloadMessageMedia(item, true);\n"
                "\t\t\t++queued;\n"
                "\t\t}\n"
                "\t}\n"
                "\treturn queued;\n"
                "}\n\n"
                "int clearPreloadMediaCache(not_null<Main::Session*> session) {\n"
                "\tgPendingPreloads.clear();\n"
                "\tconst auto baseDir = session->local().tempDirectory();\n"
                "\tif (baseDir.isEmpty()) {\n"
                "\t\treturn 0;\n"
                "\t}\n"
                "\tconst auto dirPath = QDir(baseDir).filePath(u\"preload\"_q);\n"
                "\tconst auto dir = QDir(dirPath);\n"
                "\tif (!dir.exists()) {\n"
                "\t\treturn 0;\n"
                "\t}\n"
                "\tauto removed = 0;\n"
                "\tconst auto files = dir.entryInfoList(QDir::Files | QDir::NoDotAndDotDot);\n"
                "\tfor (const auto &fi : files) {\n"
                "\t\tif (QFile::remove(fi.absoluteFilePath())) {\n"
                "\t\t\t++removed;\n"
                "\t\t}\n"
                "\t}\n"
                "\tgLastPreloadPruneAt = 0;\n"
                "\treturn removed;\n"
                "}",
            ),
        ],
    )

    apply_edits(
        root,
        "Telegram/SourceFiles/data/data_session.cpp",
        [
            (
                "\t\t\t\tif (const auto adopted = streamed->adoptIncoming(\n"
                "\t\t\t\t\t\tdata.c_message())) {\n"
                "\t\t\t\t\tCheckForSwitchInlineButton(adopted);\n"
                "\t\t\t\t\treturn adopted;\n"
                "\t\t\t\t}\n"
                "\t\t\t}\n"
                "\t\t}\n"
                "\t}\n\n"
                "\tconst auto result = history(peerId)->addNewMessage(\n"
                "\t\tid,\n"
                "\t\tdata,\n"
                "\t\tlocalFlags,\n"
                "\t\ttype);\n"
                "\tif (type == NewMessageType::Unread) {\n"
                "\t\tCheckForSwitchInlineButton(result);\n"
                "\t}\n"
                "\treturn result;",
                "\t\t\t\tif (const auto adopted = streamed->adoptIncoming(\n"
                "\t\t\t\t\t\tdata.c_message())) {\n"
                "\t\t\t\t\tCheckForSwitchInlineButton(adopted);\n"
                "\t\t\t\t\tpreloadMessageMedia(adopted);\n"
                "\t\t\t\t\treturn adopted;\n"
                "\t\t\t\t}\n"
                "\t\t\t}\n"
                "\t\t}\n"
                "\t}\n\n"
                "\tconst auto result = history(peerId)->addNewMessage(\n"
                "\t\tid,\n"
                "\t\tdata,\n"
                "\t\tlocalFlags,\n"
                "\t\ttype);\n"
                "\tif (type == NewMessageType::Unread) {\n"
                "\t\tCheckForSwitchInlineButton(result);\n"
                "\t\tpreloadMessageMedia(result);\n"
                "\t}\n"
                "\treturn result;",
            ),
        ],
    )

    apply_edits(
        root,
        "Telegram/SourceFiles/data/data_document.cpp",
        [
            (
                "\t\tif (error.started && _loader) {",
                "\t\tif (error.started && _loader && !_loader->autoLoading()) {",
            ),
        ],
    )

    apply_edits(
        root,
        "Telegram/SourceFiles/ayu/ui/settings/settings_ayu.cpp",
        [
            (
                '#include "ayu/ui/settings/settings_main.h"',
                '#include "ayu/ui/settings/settings_main.h"\n'
                '#include "ayu/utils/telegram_helpers.h"',
            ),
            (
                "\tayu.addSettingToggle({\n"
                '\t\t.id = u"ayu/saveForBots"_q,\n'
                "\t\t.title = tr::ayu_MessageSavingSaveForBots(),\n"
                "\t\t.getter = &AyuSettings::saveForBots,\n"
                "\t\t.setter = &AyuSettings::setSaveForBots,\n"
                "\t});\n"
                "}",
                "\tayu.addSettingToggle({\n"
                '\t\t.id = u"ayu/saveForBots"_q,\n'
                "\t\t.title = tr::ayu_MessageSavingSaveForBots(),\n"
                "\t\t.getter = &AyuSettings::saveForBots,\n"
                "\t\t.setter = &AyuSettings::setSaveForBots,\n"
                "\t});\n"
                "\tayu.addSettingToggle({\n"
                '\t\t.id = u"ayu/preloadMedia"_q,\n'
                "\t\t.title = tr::ayu_PreloadMedia(),\n"
                "\t\t.getter = &AyuSettings::preloadMedia,\n"
                "\t\t.setter = &AyuSettings::setPreloadMedia,\n"
                "\t});\n"
                "\tbuilder.scope([&] {\n"
                "\t\tayu.addSettingToggle({\n"
                '\t\t\t.id = u"ayu/preloadMediaOnlySelected"_q,\n'
                "\t\t\t.title = tr::ayu_PreloadMediaOnlySelected(),\n"
                "\t\t\t.getter = &AyuSettings::preloadMediaOnlySelected,\n"
                "\t\t\t.setter = &AyuSettings::setPreloadMediaOnlySelected,\n"
                "\t\t});\n"
                "\t\tbuilder.scope([&] {\n"
                "\t\t\tayu.addCollapsibleToggle({\n"
                '\t\t\t\t.id = u"ayu/preloadMediaChats"_q,\n'
                "\t\t\t\t.title = tr::ayu_PreloadMediaChats(),\n"
                "\t\t\t\t.checkboxes = {\n"
                "\t\t\t\t\tNestedEntry{\n"
                "\t\t\t\t\t\ttr::ayu_PreloadMediaPrivate(tr::now),\n"
                "\t\t\t\t\t\t[] { return AyuSettings::getInstance().preloadMediaPrivate(); },\n"
                "\t\t\t\t\t\t[](bool v) { AyuSettings::getInstance().setPreloadMediaPrivate(v); },\n"
                "\t\t\t\t\t},\n"
                "\t\t\t\t\tNestedEntry{\n"
                "\t\t\t\t\t\ttr::ayu_PreloadMediaGroups(tr::now),\n"
                "\t\t\t\t\t\t[] { return AyuSettings::getInstance().preloadMediaGroups(); },\n"
                "\t\t\t\t\t\t[](bool v) { AyuSettings::getInstance().setPreloadMediaGroups(v); },\n"
                "\t\t\t\t\t},\n"
                "\t\t\t\t\tNestedEntry{\n"
                "\t\t\t\t\t\ttr::ayu_PreloadMediaChannels(tr::now),\n"
                "\t\t\t\t\t\t[] { return AyuSettings::getInstance().preloadMediaChannels(); },\n"
                "\t\t\t\t\t\t[](bool v) { AyuSettings::getInstance().setPreloadMediaChannels(v); },\n"
                "\t\t\t\t\t},\n"
                "\t\t\t\t},\n"
                "\t\t\t\t.toggledWhenAll = false,\n"
                "\t\t\t});\n"
                "\t\t}, AyuSettings::getInstance().preloadMediaOnlySelectedValue()\n"
                "\t\t\t| rpl::map([](bool only) { return !only; }));\n"
                "\t\tconst auto presets = std::vector<int>{\n"
                "\t\t\t0, 10, 25, 50, 100, 250, 500, 1024, 2048, -1,\n"
                "\t\t};\n"
                "\t\tconst auto currentMb = AyuSettings::getInstance().preloadMediaMaxSizeMb();\n"
                "\t\tauto initialIndex = 3;\n"
                "\t\tfor (auto i = 0; i < int(presets.size()); ++i) {\n"
                "\t\t\tif (presets[i] == currentMb) {\n"
                "\t\t\t\tinitialIndex = i;\n"
                "\t\t\t\tbreak;\n"
                "\t\t\t}\n"
                "\t\t}\n"
                "\t\tif (currentMb > 0 && presets[initialIndex] != currentMb) {\n"
                "\t\t\tinitialIndex = int(presets.size()) - 2;\n"
                "\t\t\tfor (auto i = 1; i < int(presets.size()) - 1; ++i) {\n"
                "\t\t\t\tif (presets[i] >= currentMb) {\n"
                "\t\t\t\t\tinitialIndex = i;\n"
                "\t\t\t\t\tbreak;\n"
                "\t\t\t\t}\n"
                "\t\t\t}\n"
                "\t\t} else if (currentMb < 0) {\n"
                "\t\t\tinitialIndex = int(presets.size()) - 1;\n"
                "\t\t}\n"
                "\t\tayu.addChooseButton({\n"
                '\t\t\t.id = u"ayu/preloadMediaMaxSizeMb"_q,\n'
                "\t\t\t.title = tr::ayu_PreloadMediaMaxSize(),\n"
                "\t\t\t.boxTitle = tr::ayu_PreloadMediaMaxSize(),\n"
                "\t\t\t.initialSelection = initialIndex,\n"
                "\t\t\t.options = {\n"
                "\t\t\t\ttr::ayu_PreloadMediaPhotosOnly(tr::now),\n"
                '\t\t\t\tu"10 MB"_q,\n'
                '\t\t\t\tu"25 MB"_q,\n'
                '\t\t\t\tu"50 MB"_q,\n'
                '\t\t\t\tu"100 MB"_q,\n'
                '\t\t\t\tu"250 MB"_q,\n'
                '\t\t\t\tu"500 MB"_q,\n'
                '\t\t\t\tu"1 GB"_q,\n'
                '\t\t\t\tu"2 GB"_q,\n'
                "\t\t\t\ttr::ayu_PreloadMediaUnlimited(tr::now),\n"
                "\t\t\t},\n"
                "\t\t\t.setter = [presets](int index) {\n"
                "\t\t\t\tif (index >= 0 && index < int(presets.size())) {\n"
                "\t\t\t\t\tAyuSettings::getInstance().setPreloadMediaMaxSizeMb(\n"
                "\t\t\t\t\t\tpresets[index]);\n"
                "\t\t\t\t}\n"
                "\t\t\t},\n"
                "\t\t});\n"
                "\t\tconst auto folderPresets = std::vector<int>{\n"
                "\t\t\t500, 1024, 2048, 5120, 10240, -1,\n"
                "\t\t};\n"
                "\t\tconst auto currentFolderMb = AyuSettings::getInstance().preloadMediaMaxFolderSizeMb();\n"
                "\t\tauto folderInitialIndex = 2;\n"
                "\t\tfor (auto i = 0; i < int(folderPresets.size()); ++i) {\n"
                "\t\t\tif (folderPresets[i] == currentFolderMb) {\n"
                "\t\t\t\tfolderInitialIndex = i;\n"
                "\t\t\t\tbreak;\n"
                "\t\t\t}\n"
                "\t\t}\n"
                "\t\tif (currentFolderMb > 0 && folderPresets[folderInitialIndex] != currentFolderMb) {\n"
                "\t\t\tfolderInitialIndex = int(folderPresets.size()) - 2;\n"
                "\t\t\tfor (auto i = 0; i < int(folderPresets.size()) - 1; ++i) {\n"
                "\t\t\t\tif (folderPresets[i] >= currentFolderMb) {\n"
                "\t\t\t\t\tfolderInitialIndex = i;\n"
                "\t\t\t\t\tbreak;\n"
                "\t\t\t\t}\n"
                "\t\t\t}\n"
                "\t\t} else if (currentFolderMb <= 0) {\n"
                "\t\t\tfolderInitialIndex = int(folderPresets.size()) - 1;\n"
                "\t\t}\n"
                "\t\tayu.addChooseButton({\n"
                '\t\t\t.id = u"ayu/preloadMediaMaxFolderSizeMb"_q,\n'
                "\t\t\t.title = tr::ayu_PreloadMediaMaxFolderSize(),\n"
                "\t\t\t.boxTitle = tr::ayu_PreloadMediaMaxFolderSize(),\n"
                "\t\t\t.initialSelection = folderInitialIndex,\n"
                "\t\t\t.options = {\n"
                '\t\t\t\tu"500 MB"_q,\n'
                '\t\t\t\tu"1 GB"_q,\n'
                '\t\t\t\tu"2 GB"_q,\n'
                '\t\t\t\tu"5 GB"_q,\n'
                '\t\t\t\tu"10 GB"_q,\n'
                "\t\t\t\ttr::ayu_PreloadMediaUnlimited(tr::now),\n"
                "\t\t\t},\n"
                "\t\t\t.setter = [folderPresets](int index) {\n"
                "\t\t\t\tif (index >= 0 && index < int(folderPresets.size())) {\n"
                "\t\t\t\t\tAyuSettings::getInstance().setPreloadMediaMaxFolderSizeMb(\n"
                "\t\t\t\t\t\tfolderPresets[index]);\n"
                "\t\t\t\t}\n"
                "\t\t\t},\n"
                "\t\t});\n"
                "\t\tconst auto controller = builder.controller();\n"
                "\t\tbuilder.addButton({\n"
                '\t\t\t.id = u"ayu/preloadMediaClearSelected"_q,\n'
                "\t\t\t.title = tr::ayu_PreloadMediaClearSelected(),\n"
                "\t\t\t.st = &st::settingsButtonNoIcon,\n"
                "\t\t\t.label = AyuSettings::getInstance().preloadMediaWhitelistCountValue()\n"
                "\t\t\t\t| rpl::map([](int count) { return QString::number(count); }),\n"
                "\t\t\t.onClick = [=] {\n"
                "\t\t\t\tAyuSettings::getInstance().clearPreloadMediaWhitelist();\n"
                "\t\t\t\tif (controller) {\n"
                "\t\t\t\t\tcontroller->showToast(\n"
                "\t\t\t\t\t\ttr::ayu_PreloadMediaClearSelectedDone(tr::now));\n"
                "\t\t\t\t}\n"
                "\t\t\t},\n"
                "\t\t});\n"
                "\t\tbuilder.addButton({\n"
                '\t\t\t.id = u"ayu/preloadMediaClearCache"_q,\n'
                "\t\t\t.title = tr::ayu_PreloadMediaClearCache(),\n"
                "\t\t\t.st = &st::settingsButtonNoIcon,\n"
                "\t\t\t.onClick = [=] {\n"
                "\t\t\t\tif (controller) {\n"
                "\t\t\t\t\tconst auto removed = clearPreloadMediaCache(&controller->session());\n"
                "\t\t\t\t\tcontroller->showToast(removed > 0\n"
                "\t\t\t\t\t\t? tr::ayu_PreloadMediaClearCacheDone(\n"
                "\t\t\t\t\t\t\ttr::now,\n"
                "\t\t\t\t\t\t\tlt_item,\n"
                "\t\t\t\t\t\t\tQString::number(removed))\n"
                "\t\t\t\t\t\t: tr::ayu_PreloadMediaClearCacheEmpty(tr::now));\n"
                "\t\t\t\t}\n"
                "\t\t\t},\n"
                "\t\t});\n"
                "\t}, AyuSettings::getInstance().preloadMediaValue());\n"
                "\tbuilder.addSkip();\n"
                "\tbuilder.addDividerText(tr::ayu_PreloadMediaDescription());\n"
                "\tbuilder.addSkip();\n"
                "}",
            ),
            (
                "\tbuilder.addSkip();\n"
                "\tBuildSpyEssentials(builder, ayu);\n\n"
                "\tayu.addSectionDivider();\n"
                "\tBuildOther(builder, ayu);\n"
                "\tbuilder.addSkip();",
                "\tbuilder.addSkip();\n"
                "\tBuildSpyEssentials(builder, ayu);\n\n"
                "\tBuildOther(builder, ayu);\n"
                "\tbuilder.addSkip();",
            ),
        ],
    )

    apply_edits(
        root,
        "Telegram/SourceFiles/ayu/ui/context_menu/context_menu.cpp",
        [
            (
                "\tconst auto &settings = AyuSettings::getInstance();\n"
                "\tconst auto user = peerData->asUser();\n"
                "\tconst auto showFilters = settings.filtersEnabled()\n"
                "\t\t&& (!user || user->isBot());\n"
                "\tconst auto saveDeletedMessages = settings.saveDeletedMessages();\n"
                "\tif (!showFilters && !saveDeletedMessages) {\n"
                "\t\treturn;\n"
                "\t}\n\n"
                "\tconst auto topic = peerData->isForum() && thread ? thread->asTopic() : nullptr;\n"
                "\tconst auto topicId = topic ? topic->rootId().bare : 0;\n\n"
                "\taddCallback(Window::PeerMenuCallback::Args{\n"
                '\t\t.text = u"AyuGram"_q,\n'
                "\t\t.handler = nullptr,\n"
                "\t\t.icon = &st::menuIconGroupReactions,\n"
                "\t\t.fillSubmenu = [=](not_null<Ui::PopupMenu*> menu) {\n"
                "\t\t\tconst auto addAction = Ui::Menu::CreateAddActionCallback(menu);\n"
                "\t\t\tif (showFilters) {",
                "\tconst auto &settings = AyuSettings::getInstance();\n"
                "\tconst auto user = peerData->asUser();\n"
                "\tconst auto showFilters = settings.filtersEnabled()\n"
                "\t\t&& (!user || user->isBot());\n"
                "\tconst auto saveDeletedMessages = settings.saveDeletedMessages();\n\n"
                "\tconst auto topic = peerData->isForum() && thread ? thread->asTopic() : nullptr;\n"
                "\tconst auto topicId = topic ? topic->rootId().bare : 0;\n\n"
                "\taddCallback(Window::PeerMenuCallback::Args{\n"
                '\t\t.text = u"AyuGram"_q,\n'
                "\t\t.handler = nullptr,\n"
                "\t\t.icon = &st::menuIconGroupReactions,\n"
                "\t\t.fillSubmenu = [=](not_null<Ui::PopupMenu*> menu) {\n"
                "\t\t\tconst auto addAction = Ui::Menu::CreateAddActionCallback(menu);\n"
                "\t\t\tconst auto dialogId = int64(getDialogIdFromPeer(peerData));\n"
                "\t\t\tconst auto isPreloadWhitelisted = AyuSettings::getInstance().isPreloadMediaWhitelisted(dialogId);\n"
                "\t\t\taddAction(\n"
                "\t\t\t\tisPreloadWhitelisted\n"
                "\t\t\t\t\t? tr::ayu_PreloadMediaDisableForChat(tr::now)\n"
                "\t\t\t\t\t: tr::ayu_PreloadMediaEnableForChat(tr::now),\n"
                "\t\t\t\t[=]\n"
                "\t\t\t\t{\n"
                "\t\t\t\t\tauto &s = AyuSettings::getInstance();\n"
                "\t\t\t\t\tif (s.isPreloadMediaWhitelisted(dialogId)) {\n"
                "\t\t\t\t\t\ts.removePreloadMediaWhitelist(dialogId);\n"
                "\t\t\t\t\t\tsessionController->showToast(\n"
                "\t\t\t\t\t\t\ttr::ayu_PreloadMediaDisabledForChatToast(tr::now));\n"
                "\t\t\t\t\t} else {\n"
                "\t\t\t\t\t\ts.addPreloadMediaWhitelist(dialogId);\n"
                "\t\t\t\t\t\tsessionController->showToast(\n"
                "\t\t\t\t\t\t\ttr::ayu_PreloadMediaEnabledForChatToast(tr::now));\n"
                "\t\t\t\t\t}\n"
                "\t\t\t\t},\n"
                "\t\t\t\tisPreloadWhitelisted\n"
                "\t\t\t\t\t? &st::menuIconClear\n"
                "\t\t\t\t\t: &st::menuIconAddToFolder);\n"
                "\t\t\taddAction(\n"
                "\t\t\t\ttr::ayu_PreloadRecentMedia(tr::now),\n"
                "\t\t\t\t[=]\n"
                "\t\t\t\t{\n"
                "\t\t\t\t\tconst auto count = preloadRecentChatMedia(peerData, 100);\n"
                "\t\t\t\t\tsessionController->showToast(count > 0\n"
                "\t\t\t\t\t\t? tr::ayu_PreloadRecentMediaQueued(\n"
                "\t\t\t\t\t\t\ttr::now,\n"
                "\t\t\t\t\t\t\tlt_item,\n"
                "\t\t\t\t\t\t\tQString::number(count))\n"
                "\t\t\t\t\t\t: tr::ayu_PreloadRecentMediaNone(tr::now));\n"
                "\t\t\t\t},\n"
                "\t\t\t\t&st::menuIconDownload);\n"
                "\t\t\tif (showFilters) {",
            ),
        ],
    )

    apply_edits(
        root,
        "Telegram/SourceFiles/media/stories/media_stories_share.h",
        [
            (
                "[[nodiscard]] object_ptr<Ui::BoxContent> PrepareShareBox(\n"
                "\tstd::shared_ptr<ChatHelpers::Show> show,\n"
                "\tFullStoryId id,\n"
                "\tbool viewerStyle = false);",
                "[[nodiscard]] object_ptr<Ui::BoxContent> PrepareShareBox(\n"
                "\tstd::shared_ptr<ChatHelpers::Show> show,\n"
                "\tFullStoryId id,\n"
                "\tbool viewerStyle = false);\n\n"
                "[[nodiscard]] object_ptr<Ui::BoxContent> PrepareShareBox(\n"
                "\tstd::shared_ptr<ChatHelpers::Show> show,\n"
                "\tstd::vector<FullStoryId> ids,\n"
                "\tbool viewerStyle = false,\n"
                "\tFn<void()> sentCallback = nullptr);\n\n"
                "void RepostStory(\n"
                "\tstd::shared_ptr<ChatHelpers::Show> show,\n"
                "\tFullStoryId id);",
            ),
        ],
    )

    apply_edits(
        root,
        "Telegram/SourceFiles/media/stories/media_stories_share.cpp",
        [
            (
                '#include "api/api_common.h"\n'
                '#include "apiwrap.h"\n'
                '#include "base/random.h"\n'
                '#include "boxes/share_box.h"\n'
                '#include "chat_helpers/compose/compose_show.h"\n'
                '#include "data/business/data_shortcut_messages.h"\n'
                '#include "data/data_channel.h"\n'
                '#include "data/data_chat_participant_status.h"\n'
                '#include "data/data_forum_topic.h"\n'
                '#include "data/data_histories.h"\n'
                '#include "data/data_peer.h"\n'
                '#include "data/data_session.h"\n'
                '#include "data/data_stories.h"\n'
                '#include "data/data_thread.h"\n'
                '#include "data/data_user.h"\n'
                '#include "history/history.h"\n'
                '#include "history/history_item_helpers.h" // GetErrorForSending.\n'
                '#include "history/view/history_view_context_menu.h" // CopyStoryLink.\n'
                '#include "lang/lang_keys.h"\n'
                '#include "main/main_session.h"\n'
                '#include "settings/settings_credits_graphics.h"\n'
                '#include "ui/boxes/confirm_box.h"\n'
                '#include "ui/text/text_utilities.h"',
                '#include "api/api_common.h"\n'
                '#include "apiwrap.h"\n'
                '#include "lang_auto.h"\n'
                '#include "ayu/features/forward/ayu_sync.h"\n'
                '#include "base/random.h"\n'
                '#include "boxes/share_box.h"\n'
                '#include "chat_helpers/compose/compose_show.h"\n'
                '#include "data/business/data_shortcut_messages.h"\n'
                '#include "data/data_channel.h"\n'
                '#include "data/data_chat_participant_status.h"\n'
                '#include "data/data_document.h"\n'
                '#include "data/data_file_origin.h"\n'
                '#include "data/data_forum_topic.h"\n'
                '#include "data/data_histories.h"\n'
                '#include "data/data_peer.h"\n'
                '#include "data/data_photo.h"\n'
                '#include "data/data_session.h"\n'
                '#include "data/data_stories.h"\n'
                '#include "data/data_thread.h"\n'
                '#include "data/data_user.h"\n'
                '#include "history/history.h"\n'
                '#include "history/history_item_helpers.h" // GetErrorForSending.\n'
                '#include "history/view/history_view_context_menu.h" // CopyStoryLink.\n'
                '#include "lang/lang_keys.h"\n'
                '#include "main/main_session.h"\n'
                '#include "settings/settings_credits_graphics.h"\n'
                '#include "storage/localimageloader.h"\n'
                '#include "storage/storage_media_prepare.h"\n'
                '#include "styles/style_boxes.h"\n'
                '#include "ui/boxes/confirm_box.h"\n'
                '#include "ui/chat/attach/attach_prepare.h"\n'
                '#include "ui/text/text_utilities.h"',
            ),
            (
                "[[nodiscard]] object_ptr<Ui::BoxContent> PrepareShareBox(\n"
                "\t\tstd::shared_ptr<ChatHelpers::Show> show,\n"
                "\t\tFullStoryId id,\n"
                "\t\tbool viewerStyle) {\n"
                "\tconst auto session = &show->session();\n"
                "\tconst auto resolve = [=] {\n"
                "\t\tconst auto maybeStory = session->data().stories().lookup(id);\n"
                "\t\treturn maybeStory ? maybeStory->get() : nullptr;\n"
                "\t};\n"
                "\tconst auto story = resolve();\n"
                "\tif (!story) {\n"
                "\t\treturn { nullptr };\n"
                "\t}\n"
                "\tconst auto canCopyLink = story->hasDirectLink();\n"
                "\tconst auto shareJustLink = (story->call() != nullptr);\n"
                "\tif (!canCopyLink && shareJustLink) {\n"
                "\t\treturn { nullptr };\n"
                "\t}\n\n"
                "\tauto copyCallback = [=] {\n"
                "\t\tconst auto story = resolve();\n"
                "\t\tif (!story) {\n"
                "\t\t\treturn;\n"
                "\t\t}\n"
                "\t\tif (story->hasDirectLink()) {\n"
                "\t\t\tusing namespace HistoryView;\n"
                "\t\t\tCopyStoryLink(show, story->fullId());\n"
                "\t\t}\n"
                "\t};\n\n"
                "\tstruct State {\n"
                "\t\tint requests = 0;\n"
                "\t};\n"
                "\tconst auto state = std::make_shared<State>();\n"
                "\tauto filterCallback = [=](not_null<Data::Thread*> thread) {\n"
                "\t\tif (const auto user = thread->peer()->asUser()) {\n"
                "\t\t\tif (user->canSendIgnoreMoneyRestrictions()) {\n"
                "\t\t\t\treturn true;\n"
                "\t\t\t}\n"
                "\t\t}\n"
                "\t\tif (shareJustLink) {\n"
                "\t\t\treturn ::Data::CanSend(thread, ChatRestriction::SendOther);\n"
                "\t\t}\n"
                "\t\treturn Data::CanSend(thread, ChatRestriction::SendPhotos)\n"
                "\t\t\t&& Data::CanSend(thread, ChatRestriction::SendVideos);\n"
                "\t};\n"
                "\tauto copyLinkCallback = canCopyLink\n"
                "\t\t? Fn<void()>(std::move(copyCallback))\n"
                "\t\t: Fn<void()>();\n"
                "\tauto countMessagesCallback = [=](const TextWithTags &comment) {\n"
                "\t\treturn (shareJustLink || comment.text.isEmpty()) ? 1 : 2;\n"
                "\t};\n"
                "\tauto submitCallback = [=](\n"
                "\t\t\tstd::vector<not_null<Data::Thread*>> &&result,\n"
                "\t\t\tFn<bool()> checkPaid,\n"
                "\t\t\tTextWithTags &&comment,\n"
                "\t\t\tApi::SendOptions options,\n"
                "\t\t\tData::ForwardOptions forwardOptions) {\n"
                "\t\tif (state->requests) {\n"
                "\t\t\treturn; // Share clicked already.\n"
                "\t\t}\n"
                "\t\tconst auto story = resolve();\n"
                "\t\tif (!story) {\n"
                "\t\t\treturn;\n"
                "\t\t}\n"
                "\t\tconst auto peer = story->peer();\n"
                "\t\tconst auto error = GetErrorForSending(\n"
                "\t\t\tresult,\n"
                "\t\t\t{ .story = shareJustLink ? nullptr : story, .text = &comment });\n"
                "\t\tif (error.error) {\n"
                "\t\t\tshow->showBox(MakeSendErrorBox(error, result.size() > 1));\n"
                "\t\t\treturn;\n"
                "\t\t} else if (!checkPaid()) {\n"
                "\t\t\treturn;\n"
                "\t\t} else if (shareJustLink) {\n"
                "\t\t\tconst auto url = session->api().exportDirectStoryLink(story);\n"
                "\t\t\tif (!comment.text.isEmpty()) {\n"
                '\t\t\t\tcomment.text = url + "\\n" + comment.text;\n'
                "\t\t\t\tconst auto add = url.size() + 1;\n"
                "\t\t\t\tfor (auto &tag : comment.tags) {\n"
                "\t\t\t\t\ttag.offset += add;\n"
                "\t\t\t\t}\n"
                "\t\t\t} else {\n"
                "\t\t\t\tcomment.text = url;\n"
                "\t\t\t}\n"
                "\t\t\tauto &api = show->session().api();\n"
                "\t\t\tfor (const auto &thread : result) {\n"
                "\t\t\t\tauto message = Api::MessageToSend(\n"
                "\t\t\t\t\tApi::SendAction(thread, options));\n"
                "\t\t\t\tmessage.textWithTags = comment;\n"
                "\t\t\t\tmessage.action.clearDraft = false;\n"
                "\t\t\t\tapi.sendMessage(std::move(message));\n"
                "\t\t\t}\n"
                "\t\t\tshow->showToast(tr::lng_share_done(tr::now));\n"
                "\t\t\tshow->hideLayer();\n"
                "\t\t\treturn;\n"
                "\t\t}\n\n"
                "\t\tconst auto api = &story->session().api();\n"
                "\t\tauto &histories = story->owner().histories();\n"
                "\t\tfor (const auto &thread : result) {\n"
                "\t\t\tconst auto action = Api::SendAction(thread, options);\n"
                "\t\t\tif (!comment.text.isEmpty()) {\n"
                "\t\t\t\tauto message = Api::MessageToSend(action);\n"
                "\t\t\t\tmessage.textWithTags = comment;\n"
                "\t\t\t\tmessage.action.clearDraft = false;\n"
                "\t\t\t\tapi->sendMessage(std::move(message));\n"
                "\t\t\t}\n"
                "\t\t\tconst auto session = &thread->session();\n"
                "\t\t\tconst auto threadPeer = thread->peer();\n"
                "\t\t\tconst auto threadHistory = thread->owningHistory();\n"
                "\t\t\tconst auto randomId = base::RandomValue<uint64>();\n"
                "\t\t\tusing SendFlag = MTPmessages_SendMedia::Flag;\n"
                "\t\t\tauto sendFlags = SendFlag(0) | SendFlag(0);\n"
                "\t\t\tif (action.replyTo) {\n"
                "\t\t\t\tsendFlags |= SendFlag::f_reply_to;\n"
                "\t\t\t}\n"
                "\t\t\tconst auto silentPost = ShouldSendSilent(threadPeer, options);\n"
                "\t\t\tif (silentPost) {\n"
                "\t\t\t\tsendFlags |= SendFlag::f_silent;\n"
                "\t\t\t}\n"
                "\t\t\tif (options.scheduled) {\n"
                "\t\t\t\tsendFlags |= SendFlag::f_schedule_date;\n"
                "\t\t\t\tif (options.scheduleRepeatPeriod) {\n"
                "\t\t\t\t\tsendFlags |= SendFlag::f_schedule_repeat_period;\n"
                "\t\t\t\t}\n"
                "\t\t\t}\n"
                "\t\t\tif (options.shortcutId) {\n"
                "\t\t\t\tsendFlags |= SendFlag::f_quick_reply_shortcut;\n"
                "\t\t\t}\n"
                "\t\t\tif (options.effectId) {\n"
                "\t\t\t\tsendFlags |= SendFlag::f_effect;\n"
                "\t\t\t}\n"
                "\t\t\tif (options.suggest) {\n"
                "\t\t\t\tsendFlags |= SendFlag::f_suggested_post;\n"
                "\t\t\t}\n"
                "\t\t\tif (options.invertCaption) {\n"
                "\t\t\t\tsendFlags |= SendFlag::f_invert_media;\n"
                "\t\t\t}\n"
                "\t\t\tconst auto starsPaid = std::min(\n"
                "\t\t\t\tthreadHistory->peer->starsPerMessageChecked(),\n"
                "\t\t\t\toptions.starsApproved);\n"
                "\t\t\tif (starsPaid) {\n"
                "\t\t\t\toptions.starsApproved -= starsPaid;\n"
                "\t\t\t\tsendFlags |= SendFlag::f_allow_paid_stars;\n"
                "\t\t\t}\n"
                "\t\t\tconst auto done = [=] {\n"
                "\t\t\t\tif (!--state->requests) {\n"
                "\t\t\t\t\tif (show->valid()) {\n"
                "\t\t\t\t\t\tshow->showToast(tr::lng_share_done(tr::now));\n"
                "\t\t\t\t\t\tshow->hideLayer();\n"
                "\t\t\t\t\t}\n"
                "\t\t\t\t}\n"
                "\t\t\t};\n"
                "\t\t\thistories.sendPreparedMessage(\n"
                "\t\t\t\tthreadHistory,\n"
                "\t\t\t\taction.replyTo,\n"
                "\t\t\t\trandomId,\n"
                "\t\t\t\tData::Histories::PrepareMessage<MTPmessages_SendMedia>(\n"
                "\t\t\t\t\tMTP_flags(sendFlags),\n"
                "\t\t\t\t\tthreadPeer->input(),\n"
                "\t\t\t\t\tData::Histories::ReplyToPlaceholder(),\n"
                "\t\t\t\t\tMTP_inputMediaStory(peer->input(), MTP_int(id.story)),\n"
                "\t\t\t\t\tMTPstring(),\n"
                "\t\t\t\t\tMTP_long(randomId),\n"
                "\t\t\t\t\tMTPReplyMarkup(),\n"
                "\t\t\t\t\tMTPVector<MTPMessageEntity>(),\n"
                "\t\t\t\t\tMTP_int(options.scheduled),\n"
                "\t\t\t\t\tMTP_int(options.scheduleRepeatPeriod),\n"
                "\t\t\t\t\tMTP_inputPeerEmpty(),\n"
                "\t\t\t\t\tData::ShortcutIdToMTP(session, options.shortcutId),\n"
                "\t\t\t\t\tMTP_long(options.effectId),\n"
                "\t\t\t\t\tMTP_long(starsPaid),\n"
                "\t\t\t\t\tApi::SuggestToMTP(options.suggest)\n"
                "\t\t\t\t), [=](\n"
                "\t\t\t\t\t\tconst MTPUpdates &result,\n"
                "\t\t\t\t\t\tconst MTP::Response &response) {\n"
                "\t\t\t\t\tdone();\n"
                "\t\t\t\t}, [=](\n"
                "\t\t\t\t\t\tconst MTP::Error &error,\n"
                "\t\t\t\t\t\tconst MTP::Response &response) {\n"
                "\t\t\t\t\tapi->sendMessageFail(error, threadPeer, randomId);\n"
                "\t\t\t\t\tdone();\n"
                "\t\t\t\t});\n"
                "\t\t\t++state->requests;\n"
                "\t\t}\n"
                "\t};\n"
                "\tconst auto st = viewerStyle\n"
                "\t\t? ::Settings::DarkCreditsEntryBoxStyle()\n"
                "\t\t: ::Settings::CreditsEntryBoxStyleOverrides();\n"
                "\treturn Box<ShareBox>(ShareBox::Descriptor{\n"
                "\t\t.session = session,\n"
                "\t\t.copyCallback = std::move(copyLinkCallback),\n"
                "\t\t.countMessagesCallback = std::move(countMessagesCallback),\n"
                "\t\t.submitCallback = std::move(submitCallback),\n"
                "\t\t.filterCallback = std::move(filterCallback),\n"
                "\t\t.st = st.shareBox ? *st.shareBox : ShareBoxStyleOverrides(),\n"
                "\t\t.moneyRestrictionError = ShareMessageMoneyRestrictionError(),\n"
                "\t});\n"
                "}",
                "[[nodiscard]] object_ptr<Ui::BoxContent> PrepareShareBox(\n"
                "\t\tstd::shared_ptr<ChatHelpers::Show> show,\n"
                "\t\tFullStoryId id,\n"
                "\t\tbool viewerStyle) {\n"
                "\treturn PrepareShareBox(\n"
                "\t\tstd::move(show),\n"
                "\t\tstd::vector<FullStoryId>{ id },\n"
                "\t\tviewerStyle,\n"
                "\t\tnullptr);\n"
                "}\n\n"
                "[[nodiscard]] object_ptr<Ui::BoxContent> PrepareShareBox(\n"
                "\t\tstd::shared_ptr<ChatHelpers::Show> show,\n"
                "\t\tstd::vector<FullStoryId> ids,\n"
                "\t\tbool viewerStyle,\n"
                "\t\tFn<void()> sentCallback) {\n"
                "\tif (ids.empty()) {\n"
                "\t\treturn { nullptr };\n"
                "\t}\n"
                "\tconst auto session = &show->session();\n"
                "\tconst auto resolveList = [=] {\n"
                "\t\tauto stories = std::vector<not_null<Data::Story*>>();\n"
                "\t\tstories.reserve(ids.size());\n"
                "\t\tfor (const auto &id : ids) {\n"
                "\t\t\tconst auto maybeStory = session->data().stories().lookup(id);\n"
                "\t\t\tif (maybeStory) {\n"
                "\t\t\t\tstories.push_back(*maybeStory);\n"
                "\t\t\t}\n"
                "\t\t}\n"
                "\t\treturn stories;\n"
                "\t};\n"
                "\tconst auto initialStories = resolveList();\n"
                "\tif (initialStories.empty()) {\n"
                "\t\treturn { nullptr };\n"
                "\t}\n"
                "\tconst auto singleStory = (initialStories.size() == 1)\n"
                "\t\t? initialStories.front().get()\n"
                "\t\t: nullptr;\n"
                "\tconst auto canCopyLink = singleStory && singleStory->hasDirectLink();\n"
                "\tconst auto shareJustLink = singleStory && (singleStory->call() != nullptr);\n"
                "\tif (!canCopyLink && shareJustLink) {\n"
                "\t\treturn { nullptr };\n"
                "\t}\n\n"
                "\tauto copyCallback = [=] {\n"
                "\t\tconst auto stories = resolveList();\n"
                "\t\tif (stories.size() != 1) {\n"
                "\t\t\treturn;\n"
                "\t\t}\n"
                "\t\tconst auto story = stories.front();\n"
                "\t\tif (story->hasDirectLink()) {\n"
                "\t\t\tusing namespace HistoryView;\n"
                "\t\t\tCopyStoryLink(show, story->fullId());\n"
                "\t\t}\n"
                "\t};\n\n"
                "\tstruct State {\n"
                "\t\tint requests = 0;\n"
                "\t};\n"
                "\tconst auto state = std::make_shared<State>();\n"
                "\tauto filterCallback = [=](not_null<Data::Thread*> thread) {\n"
                "\t\tif (const auto user = thread->peer()->asUser()) {\n"
                "\t\t\tif (user->canSendIgnoreMoneyRestrictions()) {\n"
                "\t\t\t\treturn true;\n"
                "\t\t\t}\n"
                "\t\t}\n"
                "\t\tif (shareJustLink) {\n"
                "\t\t\treturn ::Data::CanSend(thread, ChatRestriction::SendOther);\n"
                "\t\t}\n"
                "\t\treturn Data::CanSend(thread, ChatRestriction::SendPhotos)\n"
                "\t\t\t&& Data::CanSend(thread, ChatRestriction::SendVideos);\n"
                "\t};\n"
                "\tauto copyLinkCallback = canCopyLink\n"
                "\t\t? Fn<void()>(std::move(copyCallback))\n"
                "\t\t: Fn<void()>();\n"
                "\tconst auto storiesCount = int(ids.size());\n"
                "\tauto countMessagesCallback = [=](const TextWithTags &comment) {\n"
                "\t\tif (shareJustLink) {\n"
                "\t\t\treturn 1;\n"
                "\t\t}\n"
                "\t\treturn storiesCount + (comment.text.isEmpty() ? 0 : 1);\n"
                "\t};\n"
                "\tauto submitCallback = [=](\n"
                "\t\t\tstd::vector<not_null<Data::Thread*>> &&result,\n"
                "\t\t\tFn<bool()> checkPaid,\n"
                "\t\t\tTextWithTags &&comment,\n"
                "\t\t\tApi::SendOptions options,\n"
                "\t\t\tData::ForwardOptions forwardOptions) {\n"
                "\t\tif (state->requests) {\n"
                "\t\t\treturn; // Share clicked already.\n"
                "\t\t}\n"
                "\t\tconst auto stories = resolveList();\n"
                "\t\tif (stories.empty()) {\n"
                "\t\t\treturn;\n"
                "\t\t}\n"
                "\t\tfor (auto i = 0; i < int(stories.size()); ++i) {\n"
                "\t\t\tconst auto story = stories[i];\n"
                "\t\t\tconst auto error = GetErrorForSending(\n"
                "\t\t\t\tresult,\n"
                "\t\t\t\t{\n"
                "\t\t\t\t\t.story = shareJustLink ? nullptr : story.get(),\n"
                "\t\t\t\t\t.text = (i == 0) ? &comment : nullptr,\n"
                "\t\t\t\t});\n"
                "\t\t\tif (error.error) {\n"
                "\t\t\t\tshow->showBox(MakeSendErrorBox(error, result.size() > 1));\n"
                "\t\t\t\treturn;\n"
                "\t\t\t}\n"
                "\t\t}\n"
                "\t\tif (!checkPaid()) {\n"
                "\t\t\treturn;\n"
                "\t\t} else if (shareJustLink) {\n"
                "\t\t\tconst auto story = stories.front();\n"
                "\t\t\tconst auto url = session->api().exportDirectStoryLink(story);\n"
                "\t\t\tif (!comment.text.isEmpty()) {\n"
                '\t\t\t\tcomment.text = url + "\\n" + comment.text;\n'
                "\t\t\t\tconst auto add = url.size() + 1;\n"
                "\t\t\t\tfor (auto &tag : comment.tags) {\n"
                "\t\t\t\t\ttag.offset += add;\n"
                "\t\t\t\t}\n"
                "\t\t\t} else {\n"
                "\t\t\t\tcomment.text = url;\n"
                "\t\t\t}\n"
                "\t\t\tauto &api = show->session().api();\n"
                "\t\t\tfor (const auto &thread : result) {\n"
                "\t\t\t\tauto message = Api::MessageToSend(\n"
                "\t\t\t\t\tApi::SendAction(thread, options));\n"
                "\t\t\t\tmessage.textWithTags = comment;\n"
                "\t\t\t\tmessage.action.clearDraft = false;\n"
                "\t\t\t\tapi.sendMessage(std::move(message));\n"
                "\t\t\t}\n"
                "\t\t\tshow->showToast(tr::lng_share_done(tr::now));\n"
                "\t\t\tshow->hideLayer();\n"
                "\t\t\tif (sentCallback) {\n"
                "\t\t\t\tsentCallback();\n"
                "\t\t\t}\n"
                "\t\t\treturn;\n"
                "\t\t}\n\n"
                "\t\tconst auto api = &session->api();\n"
                "\t\tauto &histories = session->data().histories();\n"
                "\t\tauto restrictedStories = std::vector<not_null<Data::Story*>>();\n"
                "\t\tfor (const auto &thread : result) {\n"
                "\t\t\tconst auto action = Api::SendAction(thread, options);\n"
                "\t\t\tif (!comment.text.isEmpty()) {\n"
                "\t\t\t\tauto message = Api::MessageToSend(action);\n"
                "\t\t\t\tmessage.textWithTags = comment;\n"
                "\t\t\t\tmessage.action.clearDraft = false;\n"
                "\t\t\t\tapi->sendMessage(std::move(message));\n"
                "\t\t\t}\n"
                "\t\t\tconst auto threadSession = &thread->session();\n"
                "\t\t\tconst auto threadPeer = thread->peer();\n"
                "\t\t\tconst auto threadHistory = thread->owningHistory();\n"
                "\t\t\tfor (const auto &story : stories) {\n"
                "\t\t\t\tif (story->call()) {\n"
                "\t\t\t\t\tcontinue;\n"
                "\t\t\t\t}\n"
                "\t\t\t\tif (!story->canShare()) {\n"
                "\t\t\t\t\tif (thread == result.front()\n"
                "\t\t\t\t\t\t&& (story->photo() || story->document())) {\n"
                "\t\t\t\t\t\trestrictedStories.push_back(story);\n"
                "\t\t\t\t\t}\n"
                "\t\t\t\t\tcontinue;\n"
                "\t\t\t\t}\n"
                "\t\t\t\tconst auto peer = story->peer();\n"
                "\t\t\t\tconst auto storyId = story->id();\n"
                "\t\t\t\tconst auto randomId = base::RandomValue<uint64>();\n"
                "\t\t\t\tusing SendFlag = MTPmessages_SendMedia::Flag;\n"
                "\t\t\t\tauto sendFlags = SendFlag(0) | SendFlag(0);\n"
                "\t\t\t\tif (action.replyTo) {\n"
                "\t\t\t\t\tsendFlags |= SendFlag::f_reply_to;\n"
                "\t\t\t\t}\n"
                "\t\t\t\tconst auto silentPost = ShouldSendSilent(threadPeer, options);\n"
                "\t\t\t\tif (silentPost) {\n"
                "\t\t\t\t\tsendFlags |= SendFlag::f_silent;\n"
                "\t\t\t\t}\n"
                "\t\t\t\tif (options.scheduled) {\n"
                "\t\t\t\t\tsendFlags |= SendFlag::f_schedule_date;\n"
                "\t\t\t\t\tif (options.scheduleRepeatPeriod) {\n"
                "\t\t\t\t\t\tsendFlags |= SendFlag::f_schedule_repeat_period;\n"
                "\t\t\t\t\t}\n"
                "\t\t\t\t}\n"
                "\t\t\t\tif (options.shortcutId) {\n"
                "\t\t\t\t\tsendFlags |= SendFlag::f_quick_reply_shortcut;\n"
                "\t\t\t\t}\n"
                "\t\t\t\tif (options.effectId) {\n"
                "\t\t\t\t\tsendFlags |= SendFlag::f_effect;\n"
                "\t\t\t\t}\n"
                "\t\t\t\tif (options.suggest) {\n"
                "\t\t\t\t\tsendFlags |= SendFlag::f_suggested_post;\n"
                "\t\t\t\t}\n"
                "\t\t\t\tif (options.invertCaption) {\n"
                "\t\t\t\t\tsendFlags |= SendFlag::f_invert_media;\n"
                "\t\t\t\t}\n"
                "\t\t\t\tconst auto starsPaid = std::min(\n"
                "\t\t\t\t\tthreadHistory->peer->starsPerMessageChecked(),\n"
                "\t\t\t\t\toptions.starsApproved);\n"
                "\t\t\t\tif (starsPaid) {\n"
                "\t\t\t\t\toptions.starsApproved -= starsPaid;\n"
                "\t\t\t\t\tsendFlags |= SendFlag::f_allow_paid_stars;\n"
                "\t\t\t\t}\n"
                "\t\t\t\tconst auto done = [=] {\n"
                "\t\t\t\t\tif (!--state->requests) {\n"
                "\t\t\t\t\t\tif (show->valid()) {\n"
                "\t\t\t\t\t\t\tshow->showToast(tr::lng_share_done(tr::now));\n"
                "\t\t\t\t\t\t\tshow->hideLayer();\n"
                "\t\t\t\t\t\t}\n"
                "\t\t\t\t\t\tif (sentCallback) {\n"
                "\t\t\t\t\t\t\tsentCallback();\n"
                "\t\t\t\t\t\t}\n"
                "\t\t\t\t\t}\n"
                "\t\t\t\t};\n"
                "\t\t\t\thistories.sendPreparedMessage(\n"
                "\t\t\t\t\tthreadHistory,\n"
                "\t\t\t\t\taction.replyTo,\n"
                "\t\t\t\t\trandomId,\n"
                "\t\t\t\t\tData::Histories::PrepareMessage<MTPmessages_SendMedia>(\n"
                "\t\t\t\t\t\tMTP_flags(sendFlags),\n"
                "\t\t\t\t\t\tthreadPeer->input(),\n"
                "\t\t\t\t\t\tData::Histories::ReplyToPlaceholder(),\n"
                "\t\t\t\t\t\tMTP_inputMediaStory(peer->input(), MTP_int(storyId)),\n"
                "\t\t\t\t\t\tMTPstring(),\n"
                "\t\t\t\t\t\tMTP_long(randomId),\n"
                "\t\t\t\t\t\tMTPReplyMarkup(),\n"
                "\t\t\t\t\t\tMTPVector<MTPMessageEntity>(),\n"
                "\t\t\t\t\t\tMTP_int(options.scheduled),\n"
                "\t\t\t\t\t\tMTP_int(options.scheduleRepeatPeriod),\n"
                "\t\t\t\t\t\tMTP_inputPeerEmpty(),\n"
                "\t\t\t\t\t\tData::ShortcutIdToMTP(threadSession, options.shortcutId),\n"
                "\t\t\t\t\t\tMTP_long(options.effectId),\n"
                "\t\t\t\t\t\tMTP_long(starsPaid),\n"
                "\t\t\t\t\t\tApi::SuggestToMTP(options.suggest)\n"
                "\t\t\t\t\t), [=](\n"
                "\t\t\t\t\t\t\tconst MTPUpdates &result,\n"
                "\t\t\t\t\t\t\tconst MTP::Response &response) {\n"
                "\t\t\t\t\t\tdone();\n"
                "\t\t\t\t\t}, [=](\n"
                "\t\t\t\t\t\t\tconst MTP::Error &error,\n"
                "\t\t\t\t\t\t\tconst MTP::Response &response) {\n"
                "\t\t\t\t\t\tapi->sendMessageFail(error, threadPeer, randomId);\n"
                "\t\t\t\t\t\tdone();\n"
                "\t\t\t\t\t});\n"
                "\t\t\t\t++state->requests;\n"
                "\t\t\t}\n"
                "\t\t}\n"
                "\t\tif (!restrictedStories.empty()) {\n"
                "\t\t\tstruct RestrictedStoryItem {\n"
                "\t\t\t\tFullStoryId id;\n"
                "\t\t\t\tPhotoData *photo = nullptr;\n"
                "\t\t\t\tDocumentData *document = nullptr;\n"
                "\t\t\t\tTextWithTags caption;\n"
                "\t\t\t};\n"
                "\t\t\tauto itemsToUpload = std::vector<RestrictedStoryItem>();\n"
                "\t\t\titemsToUpload.reserve(restrictedStories.size());\n"
                "\t\t\tfor (const auto &story : restrictedStories) {\n"
                "\t\t\t\titemsToUpload.push_back({\n"
                "\t\t\t\t\t.id = story->fullId(),\n"
                "\t\t\t\t\t.photo = story->photo(),\n"
                "\t\t\t\t\t.document = story->document(),\n"
                "\t\t\t\t\t.caption = TextWithTags{ story->caption().text },\n"
                "\t\t\t\t});\n"
                "\t\t\t}\n"
                "\t\t\tauto actions = std::vector<Api::SendAction>();\n"
                "\t\t\tactions.reserve(result.size());\n"
                "\t\t\tfor (const auto &thread : result) {\n"
                "\t\t\t\tactions.push_back(Api::SendAction(thread, options));\n"
                "\t\t\t}\n"
                "\t\t\tconst auto weakSession = base::make_weak(session);\n"
                "\t\t\tcrl::async([=, itemsToUpload = std::move(itemsToUpload), actions = std::move(actions)]() mutable {\n"
                "\t\t\t\tconst auto strongSession = weakSession.get();\n"
                "\t\t\t\tif (!strongSession) {\n"
                "\t\t\t\t\treturn;\n"
                "\t\t\t\t}\n"
                "\t\t\t\tfor (auto &entry : itemsToUpload) {\n"
                "\t\t\t\t\tauto path = QString();\n"
                "\t\t\t\t\tauto mediaType = SendMediaType::Photo;\n"
                "\t\t\t\t\tif (entry.document) {\n"
                "\t\t\t\t\t\tpath = AyuSync::loadDocumentSync(\n"
                "\t\t\t\t\t\t\tstrongSession,\n"
                "\t\t\t\t\t\t\tentry.document,\n"
                "\t\t\t\t\t\t\tentry.id,\n"
                "\t\t\t\t\t\t\tnullptr);\n"
                "\t\t\t\t\t\tmediaType = (entry.document->isVideoFile() || entry.document->isGifv())\n"
                "\t\t\t\t\t\t\t? SendMediaType::Photo\n"
                "\t\t\t\t\t\t\t: SendMediaType::File;\n"
                "\t\t\t\t\t} else if (entry.photo) {\n"
                "\t\t\t\t\t\tAyuSync::loadPhotoSync(\n"
                "\t\t\t\t\t\t\tstrongSession,\n"
                "\t\t\t\t\t\t\tentry.photo,\n"
                "\t\t\t\t\t\t\tentry.id,\n"
                "\t\t\t\t\t\t\tnullptr);\n"
                "\t\t\t\t\t\tpath = AyuSync::filePath(strongSession, entry.photo);\n"
                "\t\t\t\t\t\tmediaType = SendMediaType::Photo;\n"
                "\t\t\t\t\t}\n"
                "\t\t\t\t\tif (path.isEmpty()) {\n"
                "\t\t\t\t\t\tcontinue;\n"
                "\t\t\t\t\t}\n"
                "\t\t\t\t\tauto prepared = Ui::PreparedFile(path);\n"
                "\t\t\t\t\tif (entry.document) {\n"
                "\t\t\t\t\t\tprepared.displayName = AyuSync::documentFileName(entry.document);\n"
                "\t\t\t\t\t}\n"
                "\t\t\t\t\tStorage::PrepareDetails(prepared, st::sendMediaPreviewSize, PhotoSideLimit());\n"
                "\t\t\t\t\tauto group = Ui::PreparedGroup();\n"
                "\t\t\t\t\tgroup.list.files.push_back(std::move(prepared));\n"
                "\t\t\t\t\tfor (const auto &action : actions) {\n"
                "\t\t\t\t\t\tauto captionCopy = entry.caption;\n"
                "\t\t\t\t\t\tAyuSync::sendDocumentSync(\n"
                "\t\t\t\t\t\t\tstrongSession,\n"
                "\t\t\t\t\t\t\tgroup,\n"
                "\t\t\t\t\t\t\tmediaType,\n"
                "\t\t\t\t\t\t\tstd::move(captionCopy),\n"
                "\t\t\t\t\t\t\taction);\n"
                "\t\t\t\t\t}\n"
                "\t\t\t\t}\n"
                "\t\t\t});\n"
                "\t\t\tif (!state->requests) {\n"
                "\t\t\t\tif (show->valid()) {\n"
                "\t\t\t\t\tshow->showToast(tr::lng_share_done(tr::now));\n"
                "\t\t\t\t\tshow->hideLayer();\n"
                "\t\t\t\t}\n"
                "\t\t\t\tif (sentCallback) {\n"
                "\t\t\t\t\tsentCallback();\n"
                "\t\t\t\t}\n"
                "\t\t\t}\n"
                "\t\t\treturn;\n"
                "\t\t}\n"
                "\t\tif (!state->requests) {\n"
                "\t\t\tif (show->valid()) {\n"
                "\t\t\t\tshow->hideLayer();\n"
                "\t\t\t}\n"
                "\t\t\tif (sentCallback) {\n"
                "\t\t\t\tsentCallback();\n"
                "\t\t\t}\n"
                "\t\t}\n"
                "\t};\n"
                "\tconst auto st = viewerStyle\n"
                "\t\t? ::Settings::DarkCreditsEntryBoxStyle()\n"
                "\t\t: ::Settings::CreditsEntryBoxStyleOverrides();\n"
                "\treturn Box<ShareBox>(ShareBox::Descriptor{\n"
                "\t\t.session = session,\n"
                "\t\t.copyCallback = std::move(copyLinkCallback),\n"
                "\t\t.countMessagesCallback = std::move(countMessagesCallback),\n"
                "\t\t.submitCallback = std::move(submitCallback),\n"
                "\t\t.filterCallback = std::move(filterCallback),\n"
                "\t\t.st = st.shareBox ? *st.shareBox : ShareBoxStyleOverrides(),\n"
                "\t\t.moneyRestrictionError = ShareMessageMoneyRestrictionError(),\n"
                "\t});\n"
                "}\n\n"
                "void RepostStory(\n"
                "\t\tstd::shared_ptr<ChatHelpers::Show> show,\n"
                "\t\tFullStoryId id) {\n"
                "\tif (!show || !show->valid() || !id) {\n"
                "\t\treturn;\n"
                "\t}\n"
                "\tconst auto session = &show->session();\n"
                "\tconst auto stories = &session->data().stories();\n"
                "\tconst auto run = [=] {\n"
                "\t\tif (!show->valid()) {\n"
                "\t\t\treturn;\n"
                "\t\t}\n"
                "\t\tconst auto maybeStory = stories->lookup(id);\n"
                "\t\tif (!maybeStory) {\n"
                "\t\t\treturn;\n"
                "\t\t}\n"
                "\t\tconst auto story = *maybeStory;\n"
                "\t\tif (story->call()) {\n"
                "\t\t\treturn;\n"
                "\t\t}\n"
                "\t\tconst auto api = &session->api();\n"
                "\t\tif (story->canShare()) {\n"
                "\t\t\tusing Flag = MTPstories_SendStory::Flag;\n"
                "\t\t\tconst auto flags = Flag::f_fwd_from_id;\n"
                "\t\t\tapi->request(MTPstories_SendStory(\n"
                "\t\t\t\tMTP_flags(flags),\n"
                "\t\t\t\tsession->user()->input(),\n"
                "\t\t\t\tMTP_inputMediaStory(story->peer()->input(), MTP_int(story->id())),\n"
                "\t\t\t\tMTPVector<MTPMediaArea>(),\n"
                "\t\t\t\tMTPstring(),\n"
                "\t\t\t\tMTPVector<MTPMessageEntity>(),\n"
                "\t\t\t\tMTP_vector<MTPInputPrivacyRule>(1, MTP_inputPrivacyValueAllowAll()),\n"
                "\t\t\t\tMTP_long(base::RandomValue<uint64>()),\n"
                "\t\t\t\tMTPint(),\n"
                "\t\t\t\tstory->peer()->input(),\n"
                "\t\t\t\tMTP_int(story->id()),\n"
                "\t\t\t\tMTPVector<MTPint>(),\n"
                "\t\t\t\tMTPInputDocument()\n"
                "\t\t\t)).done([=](const MTPUpdates &result) {\n"
                "\t\t\t\tapi->applyUpdates(result);\n"
                "\t\t\t\tif (show->valid()) {\n"
                "\t\t\t\t\tshow->showToast(tr::ayu_RepostStoryDone(tr::now));\n"
                "\t\t\t\t}\n"
                "\t\t\t}).fail([=](const MTP::Error &error) {\n"
                "\t\t\t\tif (show->valid()) {\n"
                "\t\t\t\t\tshow->showToast(error.type());\n"
                "\t\t\t\t}\n"
                "\t\t\t}).send();\n"
                "\t\t\treturn;\n"
                "\t\t}\n"
                "\t\tconst auto photo = story->photo();\n"
                "\t\tconst auto document = story->document();\n"
                "\t\tif (!photo && !document) {\n"
                "\t\t\treturn;\n"
                "\t\t}\n"
                "\t\tshow->showToast(tr::ayu_RepostStoryLoading(tr::now));\n"
                "\t\tconst auto captionText = story->caption().text;\n"
                "\t\tconst auto weakSession = base::make_weak(session);\n"
                "\t\tcrl::async([=] {\n"
                "\t\t\tconst auto strongSession = weakSession.get();\n"
                "\t\t\tif (!strongSession) {\n"
                "\t\t\t\treturn;\n"
                "\t\t\t}\n"
                "\t\t\tauto path = QString();\n"
                "\t\t\tauto mediaType = SendMediaType::Photo;\n"
                "\t\t\tauto displayName = QString();\n"
                "\t\t\tif (document) {\n"
                "\t\t\t\tpath = AyuSync::loadDocumentSync(strongSession, document, id, nullptr);\n"
                "\t\t\t\tmediaType = (document->isVideoFile() || document->isGifv())\n"
                "\t\t\t\t\t? SendMediaType::Photo\n"
                "\t\t\t\t\t: SendMediaType::File;\n"
                "\t\t\t\tdisplayName = AyuSync::documentFileName(document);\n"
                "\t\t\t} else if (photo) {\n"
                "\t\t\t\tAyuSync::loadPhotoSync(strongSession, photo, id, nullptr);\n"
                "\t\t\t\tpath = AyuSync::filePath(strongSession, photo);\n"
                "\t\t\t\tmediaType = SendMediaType::Photo;\n"
                "\t\t\t}\n"
                "\t\t\tif (path.isEmpty()) {\n"
                "\t\t\t\treturn;\n"
                "\t\t\t}\n"
                "\t\t\tconst auto uploaded = AyuSync::uploadFileSync(\n"
                "\t\t\t\tstrongSession,\n"
                "\t\t\t\tstrongSession->user(),\n"
                "\t\t\t\tpath,\n"
                "\t\t\t\tmediaType,\n"
                "\t\t\t\tfalse,\n"
                "\t\t\t\tdisplayName);\n"
                "\t\t\tif (!uploaded.photo && !uploaded.document) {\n"
                "\t\t\t\treturn;\n"
                "\t\t\t}\n"
                "\t\t\tcrl::on_main([=] {\n"
                "\t\t\t\tif (!show->valid()) {\n"
                "\t\t\t\t\treturn;\n"
                "\t\t\t\t}\n"
                "\t\t\t\tconst auto media = uploaded.photo\n"
                "\t\t\t\t\t? MTP_inputMediaPhoto(\n"
                "\t\t\t\t\t\tMTP_flags(0),\n"
                "\t\t\t\t\t\tuploaded.photo->mtpInput(),\n"
                "\t\t\t\t\t\tMTPint(),\n"
                "\t\t\t\t\t\tMTPInputDocument())\n"
                "\t\t\t\t\t: MTP_inputMediaDocument(\n"
                "\t\t\t\t\t\tMTP_flags(0),\n"
                "\t\t\t\t\t\tuploaded.document->mtpInput(),\n"
                "\t\t\t\t\t\tMTPInputPhoto(),\n"
                "\t\t\t\t\t\tMTPint(),\n"
                "\t\t\t\t\t\tMTPint(),\n"
                "\t\t\t\t\t\tMTPstring());\n"
                "\t\t\t\tusing Flag = MTPstories_SendStory::Flag;\n"
                "\t\t\t\tconst auto flags = captionText.isEmpty()\n"
                "\t\t\t\t\t? MTPstories_SendStory::Flags(0)\n"
                "\t\t\t\t\t: MTPstories_SendStory::Flags(Flag::f_caption);\n"
                "\t\t\t\tstrongSession->api().request(MTPstories_SendStory(\n"
                "\t\t\t\t\tMTP_flags(flags),\n"
                "\t\t\t\t\tstrongSession->user()->input(),\n"
                "\t\t\t\t\tmedia,\n"
                "\t\t\t\t\tMTPVector<MTPMediaArea>(),\n"
                "\t\t\t\t\tMTP_string(captionText),\n"
                "\t\t\t\t\tMTPVector<MTPMessageEntity>(),\n"
                "\t\t\t\t\tMTP_vector<MTPInputPrivacyRule>(1, MTP_inputPrivacyValueAllowAll()),\n"
                "\t\t\t\t\tMTP_long(base::RandomValue<uint64>()),\n"
                "\t\t\t\t\tMTPint(),\n"
                "\t\t\t\t\tMTPInputPeer(),\n"
                "\t\t\t\t\tMTPint(),\n"
                "\t\t\t\t\tMTPVector<MTPint>(),\n"
                "\t\t\t\t\tMTPInputDocument()\n"
                "\t\t\t\t)).done([=](const MTPUpdates &result) {\n"
                "\t\t\t\t\tstrongSession->api().applyUpdates(result);\n"
                "\t\t\t\t\tif (show->valid()) {\n"
                "\t\t\t\t\t\tshow->showToast(tr::ayu_RepostStoryDone(tr::now));\n"
                "\t\t\t\t\t}\n"
                "\t\t\t\t}).fail([=](const MTP::Error &error) {\n"
                "\t\t\t\t\tif (show->valid()) {\n"
                "\t\t\t\t\t\tshow->showToast(error.type());\n"
                "\t\t\t\t\t}\n"
                "\t\t\t\t}).send();\n"
                "\t\t\t});\n"
                "\t\t});\n"
                "\t};\n"
                "\tif (stories->lookup(id)) {\n"
                "\t\trun();\n"
                "\t} else {\n"
                "\t\tstories->resolve(id, run);\n"
                "\t}\n"
                "}",
            ),
        ],
    )

    apply_edits(
        root,
        "Telegram/SourceFiles/media/stories/media_stories_controller.h",
        [
            (
                "\tvoid shareRequested();",
                "\tvoid shareRequested();\n"
                "\tvoid repostRequested();",
            ),
        ],
    )

    apply_edits(
        root,
        "Telegram/SourceFiles/media/stories/media_stories_controller.cpp",
        [
            (
                "void Controller::shareRequested() {\n"
                "\tconst auto show = _delegate->storiesShow();\n"
                "\tif (auto box = PrepareShareBox(show, _shown, true)) {\n"
                "\t\tshow->show(std::move(box));\n"
                "\t}\n"
                "}",
                "void Controller::shareRequested() {\n"
                "\tconst auto show = _delegate->storiesShow();\n"
                "\tif (auto box = PrepareShareBox(show, _shown, true)) {\n"
                "\t\tshow->show(std::move(box));\n"
                "\t}\n"
                "}\n\n"
                "void Controller::repostRequested() {\n"
                "\tRepostStory(_delegate->storiesShow(), _shown);\n"
                "}",
            ),
        ],
    )

    apply_edits(
        root,
        "Telegram/SourceFiles/media/stories/media_stories_view.h",
        [
            (
                "\tvoid shareRequested();",
                "\tvoid shareRequested();\n"
                "\tvoid repostRequested();",
            ),
        ],
    )

    apply_edits(
        root,
        "Telegram/SourceFiles/media/stories/media_stories_view.cpp",
        [
            (
                "void View::shareRequested() {\n"
                "\t_controller->shareRequested();\n"
                "}",
                "void View::shareRequested() {\n"
                "\t_controller->shareRequested();\n"
                "}\n\n"
                "void View::repostRequested() {\n"
                "\t_controller->repostRequested();\n"
                "}",
            ),
        ],
    )

    apply_edits(
        root,
        "Telegram/SourceFiles/media/view/media_view_overlay_widget.cpp",
        [
            (
                "\tif (story && story->canShare()) {\n"
                "\t\taddAction(tr::lng_mediaview_forward(tr::now), [=] {\n"
                "\t\t\t_stories->shareRequested();\n"
                "\t\t}, &st::mediaMenuIconForward);\n"
                "\t}",
                "\tif (story && !story->call() && (story->canShare() || story->photo() || story->document())) {\n"
                "\t\taddAction(tr::lng_mediaview_forward(tr::now), [=] {\n"
                "\t\t\t_stories->shareRequested();\n"
                "\t\t}, &st::mediaMenuIconForward);\n"
                "\t\taddAction(tr::ayu_RepostStory(tr::now), [=] {\n"
                "\t\t\t_stories->repostRequested();\n"
                "\t\t}, &st::mediaMenuIconSaveStory);\n"
                "\t}",
            ),
        ],
    )

    apply_edits(
        root,
        "Telegram/SourceFiles/info/stories/info_stories_provider.cpp",
        [
            (
                "bool Provider::hasSelectRestriction() {\n"
                "\tif (_peer->session().frozen()) {\n"
                "\t\treturn true;\n"
                "\t} else if (const auto channel = _peer->asChannel()) {\n"
                "\t\treturn !channel->canEditStories() && !channel->canDeleteStories();\n"
                "\t}\n"
                "\treturn !_peer->isSelf();\n"
                "}",
                "bool Provider::hasSelectRestriction() {\n"
                "\treturn bool(_peer->session().frozen());\n"
                "}",
            ),
            (
                "\tif (maybeStory) {\n"
                "\t\tconst auto story = *maybeStory;\n"
                "\t\tresult.canForward = peer->isSelf() && story->canShare();\n"
                "\t\tresult.canDelete = story->canDelete();",
                "\tif (maybeStory) {\n"
                "\t\tconst auto story = *maybeStory;\n"
                "\t\tresult.canForward = !story->call()\n"
                "\t\t\t&& (story->canShare() || story->photo() || story->document());\n"
                "\t\tresult.canDelete = story->canDelete();",
            ),
        ],
    )

    apply_edits(
        root,
        "Telegram/SourceFiles/info/media/info_media_list_widget.cpp",
        [
            (
                "\t\tstd::transform(\n"
                "\t\t\t_selected.begin(),\n"
                "\t\t\t_selected.end(),\n"
                "\t\t\tstd::back_inserter(items.list),\n"
                "\t\t\ttransformation);\n"
                "\t}\n"
                "\tif (_controller->storiesPeer() && items.list.size() > 1) {\n"
                "\t\t// Don't allow forwarding more than one story.\n"
                "\t\tfor (auto &entry : items.list) {\n"
                "\t\t\tentry.canForward = false;\n"
                "\t\t}\n"
                "\t}\n"
                "\treturn items;\n"
                "}",
                "\t\tstd::transform(\n"
                "\t\t\t_selected.begin(),\n"
                "\t\t\t_selected.end(),\n"
                "\t\t\tstd::back_inserter(items.list),\n"
                "\t\t\ttransformation);\n"
                "\t}\n"
                "\treturn items;\n"
                "}",
            ),
            (
                "\tconst auto canForwardAll = [&] {\n"
                "\t\treturn ranges::none_of(_selected, [](auto &&item) {\n"
                "\t\t\treturn !item.second.canForward;\n"
                "\t\t}) && (!_controller->key().storiesPeer() || _selected.size() == 1);\n"
                "\t};",
                "\tconst auto canForwardAll = [&] {\n"
                "\t\treturn ranges::none_of(_selected, [](auto &&item) {\n"
                "\t\t\treturn !item.second.canForward;\n"
                "\t\t});\n"
                "\t};",
            ),
            (
                "void ListWidget::forwardItem(GlobalMsgId globalId) {\n"
                "\tconst auto session = &_controller->session();\n"
                "\tif (globalId.sessionUniqueId == session->uniqueId()) {\n"
                "\t\tif (const auto item = session->data().message(globalId.itemId)) {\n"
                "\t\t\tforwardItems({ 1, item->fullId() });\n"
                "\t\t}\n"
                "\t}\n"
                "}\n\n"
                "void ListWidget::forwardItems(MessageIdsList &&items) {\n"
                "\tif (_controller->storiesPeer()) {\n"
                "\t\tif (items.size() == 1 && IsStoryMsgId(items.front().msg)) {\n"
                "\t\t\tconst auto id = items.front();\n"
                "\t\t\t_controller->parentController()->show(\n"
                "\t\t\t\t::Media::Stories::PrepareShareBox(\n"
                "\t\t\t\t\t_controller->parentController()->uiShow(),\n"
                "\t\t\t\t\t{ id.peer, StoryIdFromMsgId(id.msg) }));\n"
                "\t\t}\n"
                "\t} else {\n"
                "\t\tconst auto callback = [weak = base::make_weak(this)] {\n"
                "\t\t\tif (const auto strong = weak.get()) {\n"
                "\t\t\t\tstrong->clearSelected();\n"
                "\t\t\t}\n"
                "\t\t};\n"
                "\t\tsetActionBoxWeak(Window::ShowForwardMessagesBox(\n"
                "\t\t\t_controller,\n"
                "\t\t\tstd::move(items),\n"
                "\t\t\tstd::move(callback)));\n"
                "\t}\n"
                "}",
                "void ListWidget::forwardItem(GlobalMsgId globalId) {\n"
                "\tconst auto session = &_controller->session();\n"
                "\tif (globalId.sessionUniqueId == session->uniqueId()) {\n"
                "\t\tif (_controller->storiesPeer() && IsStoryMsgId(globalId.itemId.msg)) {\n"
                "\t\t\tforwardItems({ 1, globalId.itemId });\n"
                "\t\t} else if (const auto item = session->data().message(globalId.itemId)) {\n"
                "\t\t\tforwardItems({ 1, item->fullId() });\n"
                "\t\t}\n"
                "\t}\n"
                "}\n\n"
                "void ListWidget::forwardItems(MessageIdsList &&items) {\n"
                "\tconst auto callback = [weak = base::make_weak(this)] {\n"
                "\t\tif (const auto strong = weak.get()) {\n"
                "\t\t\tstrong->clearSelected();\n"
                "\t\t}\n"
                "\t};\n"
                "\tif (_controller->storiesPeer()) {\n"
                "\t\tauto storyIds = std::vector<FullStoryId>();\n"
                "\t\tstoryIds.reserve(items.size());\n"
                "\t\tfor (const auto &id : items) {\n"
                "\t\t\tif (IsStoryMsgId(id.msg)) {\n"
                "\t\t\t\tstoryIds.push_back({ id.peer, StoryIdFromMsgId(id.msg) });\n"
                "\t\t\t}\n"
                "\t\t}\n"
                "\t\tif (!storyIds.empty()) {\n"
                "\t\t\tif (auto box = ::Media::Stories::PrepareShareBox(\n"
                "\t\t\t\t\t_controller->parentController()->uiShow(),\n"
                "\t\t\t\t\tstd::move(storyIds),\n"
                "\t\t\t\t\tfalse,\n"
                "\t\t\t\t\tcallback)) {\n"
                "\t\t\t\t_controller->parentController()->show(std::move(box));\n"
                "\t\t\t}\n"
                "\t\t}\n"
                "\t} else {\n"
                "\t\tsetActionBoxWeak(Window::ShowForwardMessagesBox(\n"
                "\t\t\t_controller,\n"
                "\t\t\tstd::move(items),\n"
                "\t\t\tstd::move(callback)));\n"
                "\t}\n"
                "}",
            ),
            (
                "\t\tif (const auto peer = _controller->key().storiesPeer()) {\n"
                "\t\t\tif (!peer->isSelf() && IsStoryMsgId(globalId.itemId.msg)) {",
                "\t\tif (const auto peer = _controller->key().storiesPeer()) {\n"
                "\t\t\tif (IsStoryMsgId(globalId.itemId.msg)) {\n"
                "\t\t\t\tconst auto storyId = FullStoryId{\n"
                "\t\t\t\t\tglobalId.itemId.peer,\n"
                "\t\t\t\t\tStoryIdFromMsgId(globalId.itemId.msg),\n"
                "\t\t\t\t};\n"
                "\t\t\t\t_contextMenu->addAction(\n"
                "\t\t\t\t\ttr::ayu_RepostStory(tr::now),\n"
                "\t\t\t\t\t[=] { ::Media::Stories::RepostStory(\n"
                "\t\t\t\t\t\t_controller->parentController()->uiShow(),\n"
                "\t\t\t\t\t\tstoryId); },\n"
                "\t\t\t\t\t&st::menuIconStoriesSave);\n"
                "\t\t\t}\n"
                "\t\t\tif (!peer->isSelf() && IsStoryMsgId(globalId.itemId.msg)) {",
            ),
        ],
    )

    apply_edits(
        root,
        "Telegram/SourceFiles/history/view/history_view_context_menu.cpp",
        [
            (
                '#include "media/audio/media_audio.h"\n'
                '#include "media/player/media_player_instance.h"',
                '#include "media/audio/media_audio.h"\n'
                '#include "media/player/media_player_instance.h"\n'
                '#include "media/stories/media_stories_share.h"',
            ),
            (
                "\tmenu->addAction(tr::lng_context_forward_selected(tr::now), [=] {\n"
                "\t\tconst auto weak = base::make_weak(list);\n"
                "\t\tconst auto callback = [=] {\n"
                "\t\t\tif (const auto strong = weak.get()) {\n"
                "\t\t\t\tstrong->cancelSelection();\n"
                "\t\t\t}\n"
                "\t\t};\n"
                "\t\tWindow::ShowForwardMessagesBox(\n"
                "\t\t\trequest.navigation,\n"
                "\t\t\tExtractIdsList(request.selectedItems),\n"
                "\t\t\tcallback);\n"
                "\t}, &st::menuIconForward);\n"
                "\treturn true;\n"
                "}\n\n"
                "bool AddForwardMessageAction(\n"
                "\t\tnot_null<Ui::PopupMenu*> menu,\n"
                "\t\tconst ContextMenuRequest &request,\n"
                "\t\tnot_null<ListWidget*> list) {\n"
                "\tconst auto item = request.item;\n"
                "\tif (!request.selectedItems.empty()) {\n"
                "\t\treturn false;\n"
                "\t} else if (!item\n"
                "\t\t|| !item->allowsForward()\n"
                "\t\t|| IsAnchoredEphemeral(item)) {\n"
                "\t\treturn false;\n"
                "\t}",
                "\tmenu->addAction(tr::lng_context_forward_selected(tr::now), [=] {\n"
                "\t\tconst auto weak = base::make_weak(list);\n"
                "\t\tconst auto callback = [=] {\n"
                "\t\t\tif (const auto strong = weak.get()) {\n"
                "\t\t\t\tstrong->cancelSelection();\n"
                "\t\t\t}\n"
                "\t\t};\n"
                "\t\tauto ids = ExtractIdsList(request.selectedItems);\n"
                "\t\tauto storyIds = std::vector<FullStoryId>();\n"
                "\t\tauto allStories = !ids.empty();\n"
                "\t\tconst auto show = request.navigation->uiShow();\n"
                "\t\tconst auto owner = &show->session().data();\n"
                "\t\tfor (const auto &id : ids) {\n"
                "\t\t\tconst auto item = owner->message(id);\n"
                "\t\t\tconst auto storyId = (item && item->media())\n"
                "\t\t\t\t? item->media()->storyId()\n"
                "\t\t\t\t: FullStoryId();\n"
                "\t\t\tif (!storyId) {\n"
                "\t\t\t\tallStories = false;\n"
                "\t\t\t\tbreak;\n"
                "\t\t\t}\n"
                "\t\t\tstoryIds.push_back(storyId);\n"
                "\t\t}\n"
                "\t\tif (allStories) {\n"
                "\t\t\tif (auto box = ::Media::Stories::PrepareShareBox(\n"
                "\t\t\t\t\tshow,\n"
                "\t\t\t\t\tstd::move(storyIds),\n"
                "\t\t\t\t\tfalse,\n"
                "\t\t\t\t\tcallback)) {\n"
                "\t\t\t\tshow->show(std::move(box));\n"
                "\t\t\t\treturn;\n"
                "\t\t\t}\n"
                "\t\t}\n"
                "\t\tWindow::ShowForwardMessagesBox(\n"
                "\t\t\trequest.navigation,\n"
                "\t\t\tstd::move(ids),\n"
                "\t\t\tcallback);\n"
                "\t}, &st::menuIconForward);\n"
                "\treturn true;\n"
                "}\n\n"
                "bool AddForwardMessageAction(\n"
                "\t\tnot_null<Ui::PopupMenu*> menu,\n"
                "\t\tconst ContextMenuRequest &request,\n"
                "\t\tnot_null<ListWidget*> list) {\n"
                "\tconst auto item = request.item;\n"
                "\tif (!request.selectedItems.empty()) {\n"
                "\t\treturn false;\n"
                "\t}\n"
                "\tif (item && item->media()) {\n"
                "\t\tif (const auto storyId = item->media()->storyId()) {\n"
                "\t\t\tconst auto show = request.navigation->uiShow();\n"
                "\t\t\tconst auto stories = &show->session().data().stories();\n"
                "\t\t\tconst auto maybeStory = stories->lookup(storyId);\n"
                "\t\t\tif (!maybeStory\n"
                "\t\t\t\t|| (!(*maybeStory)->call()\n"
                "\t\t\t\t\t&& ((*maybeStory)->canShare()\n"
                "\t\t\t\t\t\t|| (*maybeStory)->photo()\n"
                "\t\t\t\t\t\t|| (*maybeStory)->document()))) {\n"
                "\t\t\t\tmenu->addAction(tr::lng_context_forward_msg(tr::now), [=] {\n"
                "\t\t\t\t\tconst auto open = [=] {\n"
                "\t\t\t\t\t\tif (!show->valid()) {\n"
                "\t\t\t\t\t\t\treturn;\n"
                "\t\t\t\t\t\t}\n"
                "\t\t\t\t\t\tif (auto box = ::Media::Stories::PrepareShareBox(\n"
                "\t\t\t\t\t\t\t\tshow,\n"
                "\t\t\t\t\t\t\t\tstoryId)) {\n"
                "\t\t\t\t\t\t\tshow->show(std::move(box));\n"
                "\t\t\t\t\t\t}\n"
                "\t\t\t\t\t};\n"
                "\t\t\t\t\tif (stories->lookup(storyId)) {\n"
                "\t\t\t\t\t\topen();\n"
                "\t\t\t\t\t} else {\n"
                "\t\t\t\t\t\tstories->resolve(storyId, open);\n"
                "\t\t\t\t\t}\n"
                "\t\t\t\t}, &st::menuIconForward);\n"
                "\t\t\t\tmenu->addAction(tr::ayu_RepostStory(tr::now), [=] {\n"
                "\t\t\t\t\t::Media::Stories::RepostStory(show, storyId);\n"
                "\t\t\t\t}, &st::menuIconStoriesSave);\n"
                "\t\t\t\treturn true;\n"
                "\t\t\t}\n"
                "\t\t}\n"
                "\t}\n"
                "\tif (!item\n"
                "\t\t|| !item->allowsForward()\n"
                "\t\t|| IsAnchoredEphemeral(item)) {\n"
                "\t\treturn false;\n"
                "\t}",
            ),
        ],
    )

    apply_edits(
        root,
        "Telegram/SourceFiles/boxes/share_box.cpp",
        [
            (
                '#include "data/data_session.h"',
                '#include "data/data_session.h"\n'
                '#include "data/data_stories.h"\n'
                '#include "media/stories/media_stories_share.h"',
            ),
            (
                "void FastShareMessage(\n"
                "\t\tnot_null<Window::SessionController*> controller,\n"
                "\t\tnot_null<HistoryItem*> item,\n"
                "\t\tShareBoxStyleOverrides st) {\n"
                "\tFastShareMessage(controller->uiShow(), item, st);\n"
                "}",
                "void FastShareMessage(\n"
                "\t\tnot_null<Window::SessionController*> controller,\n"
                "\t\tnot_null<HistoryItem*> item,\n"
                "\t\tShareBoxStyleOverrides st) {\n"
                "\tif (const auto media = item->media()) {\n"
                "\t\tif (const auto storyId = media->storyId()) {\n"
                "\t\t\tconst auto show = controller->uiShow();\n"
                "\t\t\tconst auto stories = &show->session().data().stories();\n"
                "\t\t\tconst auto open = [=] {\n"
                "\t\t\t\tif (!show->valid()) {\n"
                "\t\t\t\t\treturn;\n"
                "\t\t\t\t}\n"
                "\t\t\t\tif (auto box = ::Media::Stories::PrepareShareBox(\n"
                "\t\t\t\t\t\tshow,\n"
                "\t\t\t\t\t\tstoryId)) {\n"
                "\t\t\t\t\tshow->show(std::move(box));\n"
                "\t\t\t\t}\n"
                "\t\t\t};\n"
                "\t\t\tif (stories->lookup(storyId)) {\n"
                "\t\t\t\topen();\n"
                "\t\t\t} else {\n"
                "\t\t\t\tstories->resolve(storyId, open);\n"
                "\t\t\t}\n"
                "\t\t\treturn;\n"
                "\t\t}\n"
                "\t}\n"
                "\tFastShareMessage(controller->uiShow(), item, st);\n"
                "}",
            ),
        ],
    )

    apply_edits(
        root,
        "Telegram/SourceFiles/window/window_saved_windows.cpp",
        [
            (
                "constexpr auto kBatchResolveFallback = 10 * crl::time(1000);",
                "constexpr auto kBatchResolveFallback = 2 * crl::time(1000);",
            ),
            (
                "\tconst auto maybeRearm = [=] {\n"
                "\t\tif (batchResolveDone(session)\n"
                "\t\t\t&& owner->chatsListLoaded(nullptr)\n"
                "\t\t\t&& !batchResolveCovered(session, peerId)) {\n"
                "\t\t\trearmBatchResolve(session);\n"
                "\t\t}\n"
                "\t};\n"
                "\tconst auto check = [=]() -> std::optional<PeerData*> {\n"
                "\t\tif (const auto peer = owner->peerLoaded(peerId)) {\n"
                "\t\t\treturn peer;\n"
                "\t\t} else if (batchResolveDone(session)\n"
                "\t\t\t&& owner->chatsListLoaded(nullptr)\n"
                "\t\t\t&& batchResolveCovered(session, peerId)) {\n"
                "\t\t\treturn static_cast<PeerData*>(nullptr);\n"
                "\t\t}\n"
                "\t\treturn std::nullopt;\n"
                "\t};",
                "\tconst auto maybeRearm = [=] {\n"
                "\t\tif (batchResolveDone(session)\n"
                "\t\t\t&& !batchResolveCovered(session, peerId)) {\n"
                "\t\t\trearmBatchResolve(session);\n"
                "\t\t}\n"
                "\t};\n"
                "\tconst auto check = [=]() -> std::optional<PeerData*> {\n"
                "\t\tif (const auto peer = owner->peerLoaded(peerId)) {\n"
                "\t\t\treturn peer;\n"
                "\t\t} else if (batchResolveDone(session)\n"
                "\t\t\t&& batchResolveCovered(session, peerId)) {\n"
                "\t\t\treturn static_cast<PeerData*>(nullptr);\n"
                "\t\t}\n"
                "\t\treturn std::nullopt;\n"
                "\t};",
            ),
            (
                "\t// raw->fallback.setCallback(crl::guard(this, [=] {\n"
                "\t// \tsendBatchResolve(session);\n"
                "\t// }));\n"
                "\t// raw->fallback.callOnce(kBatchResolveFallback);",
                "\traw->fallback.setCallback(crl::guard(this, [=] {\n"
                "\t\tsendBatchResolve(session);\n"
                "\t}));\n"
                "\traw->fallback.callOnce(kBatchResolveFallback);",
            ),
            (
                "\tif (!batch->users.isEmpty()) {\n"
                "\t\tapi->request(MTPusers_GetUsers(\n"
                "\t\t\tMTP_vector<MTPInputUser>(base::take(batch->users))\n"
                "\t\t)).done([=](const MTPVector<MTPUser> &result) {\n"
                "\t\t\tsession->data().processUsers(result);\n"
                "\t\t\tnext();\n"
                "\t\t}).fail([=] {\n"
                "\t\t\tnext();\n"
                "\t\t}).send();\n"
                "\t} else if (!batch->channels.isEmpty()) {\n"
                "\t\tapi->request(MTPchannels_GetChannels(\n"
                "\t\t\tMTP_vector<MTPInputChannel>(base::take(batch->channels))\n"
                "\t\t)).done(chatsDone).fail([=] {\n"
                "\t\t\tnext();\n"
                "\t\t}).send();\n"
                "\t} else if (!batch->chats.isEmpty()) {\n"
                "\t\tapi->request(MTPmessages_GetChats(\n"
                "\t\t\tMTP_vector<MTPlong>(base::take(batch->chats))\n"
                "\t\t)).done(chatsDone).fail([=] {\n"
                "\t\t\tnext();\n"
                "\t\t}).send();\n"
                "\t} else {",
                "\tif (!batch->users.isEmpty()) {\n"
                "\t\tconst auto items = base::take(batch->users);\n"
                "\t\tapi->request(MTPusers_GetUsers(\n"
                "\t\t\tMTP_vector<MTPInputUser>(items)\n"
                "\t\t)).done([=](const MTPVector<MTPUser> &result) {\n"
                "\t\t\tsession->data().processUsers(result);\n"
                "\t\t\tnext();\n"
                "\t\t}).fail([=] {\n"
                "\t\t\tif (items.size() <= 1) {\n"
                "\t\t\t\tnext();\n"
                "\t\t\t\treturn;\n"
                "\t\t\t}\n"
                "\t\t\tconst auto left = std::make_shared<int>(items.size());\n"
                "\t\t\tconst auto oneDone = [=] {\n"
                "\t\t\t\tif (!--(*left)) {\n"
                "\t\t\t\t\tnext();\n"
                "\t\t\t\t}\n"
                "\t\t\t};\n"
                "\t\t\tfor (const auto &item : items) {\n"
                "\t\t\t\tapi->request(MTPusers_GetUsers(\n"
                "\t\t\t\t\tMTP_vector<MTPInputUser>(1, item)\n"
                "\t\t\t\t)).done([=](const MTPVector<MTPUser> &result) {\n"
                "\t\t\t\t\tsession->data().processUsers(result);\n"
                "\t\t\t\t\toneDone();\n"
                "\t\t\t\t}).fail(oneDone).send();\n"
                "\t\t\t}\n"
                "\t\t}).send();\n"
                "\t} else if (!batch->channels.isEmpty()) {\n"
                "\t\tconst auto items = base::take(batch->channels);\n"
                "\t\tapi->request(MTPchannels_GetChannels(\n"
                "\t\t\tMTP_vector<MTPInputChannel>(items)\n"
                "\t\t)).done(chatsDone).fail([=] {\n"
                "\t\t\tif (items.size() <= 1) {\n"
                "\t\t\t\tnext();\n"
                "\t\t\t\treturn;\n"
                "\t\t\t}\n"
                "\t\t\tconst auto left = std::make_shared<int>(items.size());\n"
                "\t\t\tconst auto oneDone = [=] {\n"
                "\t\t\t\tif (!--(*left)) {\n"
                "\t\t\t\t\tnext();\n"
                "\t\t\t\t}\n"
                "\t\t\t};\n"
                "\t\t\tfor (const auto &item : items) {\n"
                "\t\t\t\tapi->request(MTPchannels_GetChannels(\n"
                "\t\t\t\t\tMTP_vector<MTPInputChannel>(1, item)\n"
                "\t\t\t\t)).done([=](const MTPmessages_Chats &result) {\n"
                "\t\t\t\t\tresult.match([&](const auto &data) {\n"
                "\t\t\t\t\t\tsession->data().processChats(data.vchats());\n"
                "\t\t\t\t\t});\n"
                "\t\t\t\t\toneDone();\n"
                "\t\t\t\t}).fail(oneDone).send();\n"
                "\t\t\t}\n"
                "\t\t}).send();\n"
                "\t} else if (!batch->chats.isEmpty()) {\n"
                "\t\tconst auto items = base::take(batch->chats);\n"
                "\t\tapi->request(MTPmessages_GetChats(\n"
                "\t\t\tMTP_vector<MTPlong>(items)\n"
                "\t\t)).done(chatsDone).fail([=] {\n"
                "\t\t\tif (items.size() <= 1) {\n"
                "\t\t\t\tnext();\n"
                "\t\t\t\treturn;\n"
                "\t\t\t}\n"
                "\t\t\tconst auto left = std::make_shared<int>(items.size());\n"
                "\t\t\tconst auto oneDone = [=] {\n"
                "\t\t\t\tif (!--(*left)) {\n"
                "\t\t\t\t\tnext();\n"
                "\t\t\t\t}\n"
                "\t\t\t};\n"
                "\t\t\tfor (const auto &item : items) {\n"
                "\t\t\t\tapi->request(MTPmessages_GetChats(\n"
                "\t\t\t\t\tMTP_vector<MTPlong>(1, item)\n"
                "\t\t\t\t)).done([=](const MTPmessages_Chats &result) {\n"
                "\t\t\t\t\tresult.match([&](const auto &data) {\n"
                "\t\t\t\t\t\tsession->data().processChats(data.vchats());\n"
                "\t\t\t\t\t});\n"
                "\t\t\t\t\toneDone();\n"
                "\t\t\t\t}).fail(oneDone).send();\n"
                "\t\t\t}\n"
                "\t\t}).send();\n"
                "\t} else {",
            ),
        ],
    )

    print("All preload media patches applied successfully.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
