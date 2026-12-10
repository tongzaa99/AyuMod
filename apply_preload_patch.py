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
                "\t[[nodiscard]] bool preloadMedia() const { return _preloadMedia.current(); }",
            ),
            (
                "\tvoid setSaveDeletedMessages(bool val);\n"
                "\tvoid setSaveMessagesHistory(bool val);\n"
                "\tvoid setSaveForBots(bool val);",
                "\tvoid setSaveDeletedMessages(bool val);\n"
                "\tvoid setSaveMessagesHistory(bool val);\n"
                "\tvoid setSaveForBots(bool val);\n"
                "\tvoid setPreloadMedia(bool val);",
            ),
            (
                "\t[[nodiscard]] rpl::producer<bool> saveForBotsValue() const { return _saveForBots.value(); }\n"
                "\t[[nodiscard]] rpl::producer<bool> saveForBotsChanges() const { return _saveForBots.changes(); }",
                "\t[[nodiscard]] rpl::producer<bool> saveForBotsValue() const { return _saveForBots.value(); }\n"
                "\t[[nodiscard]] rpl::producer<bool> saveForBotsChanges() const { return _saveForBots.changes(); }\n"
                "\t[[nodiscard]] rpl::producer<bool> preloadMediaValue() const { return _preloadMedia.value(); }\n"
                "\t[[nodiscard]] rpl::producer<bool> preloadMediaChanges() const { return _preloadMedia.changes(); }",
            ),
            (
                "\trpl::variable<bool> _saveDeletedMessages = true;\n"
                "\trpl::variable<bool> _saveMessagesHistory = true;\n"
                "\trpl::variable<bool> _saveForBots = false;",
                "\trpl::variable<bool> _saveDeletedMessages = true;\n"
                "\trpl::variable<bool> _saveMessagesHistory = true;\n"
                "\trpl::variable<bool> _saveForBots = false;\n"
                "\trpl::variable<bool> _preloadMedia = true;",
            ),
        ],
    )

    apply_edits(
        root,
        "Telegram/SourceFiles/ayu/ayu_settings.cpp",
        [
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
                "}",
            ),
            (
                '\t\t{"saveDeletedMessages", s._saveDeletedMessages.current()},\n'
                '\t\t{"saveMessagesHistory", s._saveMessagesHistory.current()},\n'
                '\t\t{"saveForBots", s._saveForBots.current()},',
                '\t\t{"saveDeletedMessages", s._saveDeletedMessages.current()},\n'
                '\t\t{"saveMessagesHistory", s._saveMessagesHistory.current()},\n'
                '\t\t{"saveForBots", s._saveForBots.current()},\n'
                '\t\t{"preloadMedia", s._preloadMedia.current()},',
            ),
            (
                '\ts._saveDeletedMessages = j.value("saveDeletedMessages", defaults._saveDeletedMessages.current());\n'
                '\ts._saveMessagesHistory = j.value("saveMessagesHistory", defaults._saveMessagesHistory.current());\n'
                '\ts._saveForBots = j.value("saveForBots", defaults._saveForBots.current());',
                '\ts._saveDeletedMessages = j.value("saveDeletedMessages", defaults._saveDeletedMessages.current());\n'
                '\ts._saveMessagesHistory = j.value("saveMessagesHistory", defaults._saveMessagesHistory.current());\n'
                '\ts._saveForBots = j.value("saveForBots", defaults._saveForBots.current());\n'
                '\ts._preloadMedia = j.value("preloadMedia", defaults._preloadMedia.current());',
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
                "void preloadMessageMedia(not_null<HistoryItem *> item);",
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
                "#include <atomic>\n"
                "#include <functional>\n"
                "#include <latch>\n"
                "#include <QDir>\n"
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
                "void preloadMessageMedia(not_null<HistoryItem*> item) {\n"
                "\tif (!AyuSettings::getInstance().preloadMedia() || !item->isRegular()) {\n"
                "\t\treturn;\n"
                "\t}\n"
                "\tconst auto media = item->media();\n"
                "\tif (!media) {\n"
                "\t\treturn;\n"
                "\t}\n"
                "\tconst auto origin = item->fullId();\n"
                "\tif (const auto photo = media->photo()) {\n"
                "\t\tif (photo->isNull() || photo->uploading() || photo->cancelled()) {\n"
                "\t\t\treturn;\n"
                "\t\t}\n"
                "\t\tconst auto active = photo->activeMediaView();\n"
                "\t\tif ((!active || !active->loaded())\n"
                "\t\t\t&& !photo->loading()\n"
                "\t\t\t&& !photo->failed(Data::PhotoSize::Large)) {\n"
                "\t\t\tphoto->load(origin, LoadFromCloudOrLocal, true);\n"
                "\t\t}\n"
                "\t\tif (photo->hasVideo()\n"
                "\t\t\t&& !photo->videoLoading(Data::PhotoSize::Large)\n"
                "\t\t\t&& !photo->videoFailed(Data::PhotoSize::Large)) {\n"
                "\t\t\tphoto->loadVideo(Data::PhotoSize::Large, origin);\n"
                "\t\t}\n"
                "\t\treturn;\n"
                "\t}\n"
                "\tif (const auto document = media->document()) {\n"
                "\t\tif (document->isNull()\n"
                "\t\t\t|| document->status != FileReady\n"
                "\t\t\t|| document->uploading()\n"
                "\t\t\t|| document->cancelled()) {\n"
                "\t\t\treturn;\n"
                "\t\t}\n"
                "\t\tif (document->hasThumbnail()\n"
                "\t\t\t&& !document->thumbnailLoading()\n"
                "\t\t\t&& !document->thumbnailFailed()) {\n"
                "\t\t\tdocument->loadThumbnail(origin);\n"
                "\t\t}\n"
                "\t\tif (const auto active = document->activeMediaView();\n"
                "\t\t\t\tactive && active->loaded()) {\n"
                "\t\t\treturn;\n"
                "\t\t}\n"
                "\t\tif (!document->filepath(true).isEmpty() || document->loading()) {\n"
                "\t\t\treturn;\n"
                "\t\t}\n"
                "\t\tif (document->saveToCache()) {\n"
                "\t\t\tif (document->isAnimation()\n"
                "\t\t\t\t|| document->isVideoMessage()\n"
                "\t\t\t\t|| document->isVoiceMessage()) {\n"
                "\t\t\t\tdocument->save(origin, QString(), LoadFromCloudOrLocal, true);\n"
                "\t\t\t}\n"
                "\t\t\treturn;\n"
                "\t\t}\n"
                "\t\tconst auto isPreloadableFile = document->isVideoFile()\n"
                "\t\t\t|| document->isVideoMessage()\n"
                "\t\t\t|| (document->isImage() && !document->sticker());\n"
                "\t\tconstexpr auto kMaxPreloadMediaSize = int64(50) * 1024 * 1024;\n"
                "\t\tif (!isPreloadableFile\n"
                "\t\t\t|| document->size <= 0\n"
                "\t\t\t|| document->size > kMaxPreloadMediaSize) {\n"
                "\t\t\treturn;\n"
                "\t\t}\n"
                "\t\tauto &session = item->history()->session();\n"
                "\t\tconst auto baseDir = session.local().tempDirectory();\n"
                "\t\tif (baseDir.isEmpty()) {\n"
                "\t\t\treturn;\n"
                "\t\t}\n"
                '\t\tconst auto dirPath = QDir(baseDir).filePath(u"preload"_q);\n'
                "\t\tif (!QDir().mkpath(dirPath)) {\n"
                "\t\t\treturn;\n"
                "\t\t}\n"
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
                "\t\t\treturn;\n"
                "\t\t}\n"
                "\t\tdocument->save(origin, path, LoadFromCloudOrLocal, true);\n"
                "\t}\n"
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

    print("All preload media patches applied successfully.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
