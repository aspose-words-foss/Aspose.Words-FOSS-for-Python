from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.rw.docx.reader.commentextensible import CommentExtensible
    from aspose.words_foss.model.text.commentreaction import CommentReaction
    from aspose.words_foss.model.text.commentreactioncollection import CommentReactionCollection
    from aspose.words_foss.model.text.commentreactioninfo import CommentReactionInfo
    from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase
    from aspose.words_foss.model.settings.mswordversioncore import MsWordVersionCore
    from aspose.words_foss.model.nrx.nrxxmlutil import try_hex_to_int
else:
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    CommentReaction = _lazy_import(globals(), 'CommentReaction', 'aspose.words_foss.model.text.commentreaction', 'CommentReaction')
    CommentReactionCollection = _lazy_import(globals(), 'CommentReactionCollection', 'aspose.words_foss.model.text.commentreactioncollection', 'CommentReactionCollection')
    CommentReactionInfo = _lazy_import(globals(), 'CommentReactionInfo', 'aspose.words_foss.model.text.commentreactioninfo', 'CommentReactionInfo')
    MsWordVersionCore = _lazy_import(globals(), 'MsWordVersionCore', 'aspose.words_foss.model.settings.mswordversioncore', 'MsWordVersionCore')
    try_hex_to_int = _lazy_import(globals(), 'try_hex_to_int', 'aspose.words_foss.model.nrx.nrxxmlutil', 'try_hex_to_int')

ReactionsExtentionUri: str = "{CE6994B0-6A32-4C9F-8C6B-6E91EDA988CE}"


def read(reader: DocxDocumentReaderBase) -> None:
    xml_reader = reader.switch_to_part_reader_by_rel_type(
        reader.rel_types.comments_extensible)
    if xml_reader is None:
        return

    reader.compliance_info.mark_as_has_docx_extensions_of(
        MsWordVersionCore.Word2019)

    while xml_reader.read_child("commentsExtensible"):
        if xml_reader.local_name == "commentExtensible":
            read_comment_extensible(reader)
        else:
            xml_reader.ignore_element()

    reader.restore_part_reader()


def read_comment_extensible(reader: DocxDocumentReaderBase) -> None:
    xml_reader = reader.xml_reader

    durable_id = try_hex_to_int(xml_reader.read_attribute("durableId", "0"))

    extensible = reader.find_comment_extensible(durable_id)
    if extensible is None:
        xml_reader.ignore_element()
        return

    extensible.utc_date_time = formatterpal.xml_to_date_time(
        xml_reader.read_attribute("dateUtc", ""))
    extensible.is_intelligent_placeholder = xml_reader.read_bool_attribute(
        "intelligentPlaceholder", False)

    while xml_reader.read_child("commentExtensible"):
        if xml_reader.local_name == "extLst":
            read_comment_extensible_extension_list(reader, extensible)
        else:
            xml_reader.ignore_element()


def read_comment_extensible_extension(reader: DocxDocumentReaderBase, extensible: CommentExtensible) -> None:
    xml_reader = reader.xml_reader

    uri = xml_reader.read_attribute("uri", None)

    # Only one extension is known at the moment.
    if uri != ReactionsExtentionUri:
        xml_reader.ignore_element()
        return

    while xml_reader.read_child("ext"):
        if xml_reader.local_name == "reactions":
            extensible.reactions = read_comment_reactions(reader)
        else:
            xml_reader.ignore_element()


def read_comment_extensible_extension_list(reader: DocxDocumentReaderBase, extensible: CommentExtensible) -> None:
    xml_reader = reader.xml_reader

    while xml_reader.read_child("extLst"):
        if xml_reader.local_name == "ext":
            read_comment_extensible_extension(reader, extensible)
        else:
            xml_reader.ignore_element()


def read_comment_reaction(reader: DocxDocumentReaderBase) -> CommentReaction:
    xml_reader = reader.xml_reader

    reaction = CommentReaction()
    reaction.reaction_type = xml_reader.read_int_attribute("reactionType", 0)

    while xml_reader.read_child("reaction"):
        if xml_reader.local_name == "reactionInfo":
            reaction.reaction_infos.add(read_comment_reaction_info(reader))
        else:
            xml_reader.ignore_element()

    return reaction


def read_comment_reaction_info(reader: DocxDocumentReaderBase) -> CommentReactionInfo:
    xml_reader = reader.xml_reader

    reaction_info = CommentReactionInfo()
    reaction_info.date_time_utc = formatterpal.xml_to_date_time(
        xml_reader.read_attribute("dateUtc", ""))

    while xml_reader.read_child("reactionInfo"):
        if xml_reader.local_name == "user":
            read_comment_reaction_user(reader, reaction_info)
        else:
            xml_reader.ignore_element()

    return reaction_info


def read_comment_reaction_user(reader: DocxDocumentReaderBase, reactionInfo: CommentReactionInfo) -> None:
    xml_reader = reader.xml_reader

    reactionInfo.user_id = xml_reader.read_attribute("userId", None)
    reactionInfo.user_name = xml_reader.read_attribute("userName", None)
    reactionInfo.user_provider = xml_reader.read_attribute("userProvider", None)

    while xml_reader.read_child("user"):
        xml_reader.ignore_element()


def read_comment_reactions(reader: DocxDocumentReaderBase) -> CommentReactionCollection:
    xml_reader = reader.xml_reader

    reactions = CommentReactionCollection()

    while xml_reader.read_child("reactions"):
        if xml_reader.local_name == "reaction":
            reactions.add(read_comment_reaction(reader))
        else:
            xml_reader.ignore_element()

    return reactions