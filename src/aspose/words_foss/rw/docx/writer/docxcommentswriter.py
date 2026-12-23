from __future__ import annotations
import datetime

from aspose.words_foss.model.text.comment import Comment
from aspose.words_foss.model.nrx.docxnamespaces import DocxNamespaces
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections.auto.inttointdictionary import IntToIntDictionary
    from aspose.foundation.common import randomutil
    from aspose.words_foss.rw.docx.reader import docxcommentsextensiblereader
    from aspose.words_foss.model.nrx import docxcontenttype
    from aspose.words_foss.model.nrx import nrxxmlutil
    from aspose.words_foss.model.text.commentreaction import CommentReaction
    from aspose.words_foss.model.text.commentreactioncollection import CommentReactionCollection
    from aspose.words_foss.model.text.commentreactioninfo import CommentReactionInfo
    from aspose.words_foss.rw.nrx.writer.docxbuilder import DocxBuilder
    from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase import DocxDocumentWriterBase
    from aspose.words_foss.model.settings.mswordversioncore import MsWordVersionCore
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    IntToIntDictionary = _lazy_import(globals(), 'IntToIntDictionary', 'aspose.foundation.collections.auto.inttointdictionary', 'IntToIntDictionary')
    randomutil = _lazy_import(globals(), 'randomutil', 'aspose.foundation.common', 'randomutil')
    docxcommentsextensiblereader = _lazy_import(globals(), 'docxcommentsextensiblereader', 'aspose.words_foss.rw.docx.reader', 'docxcommentsextensiblereader')
    docxcontenttype = _lazy_import(globals(), 'docxcontenttype', 'aspose.words_foss.model.nrx', 'docxcontenttype')
    nrxxmlutil = _lazy_import(globals(), 'nrxxmlutil', 'aspose.words_foss.model.nrx', 'nrxxmlutil')
    MsWordVersionCore = _lazy_import(globals(), 'MsWordVersionCore', 'aspose.words_foss.model.settings.mswordversioncore', 'MsWordVersionCore')


class DocxCommentsWriter:
    def __init__(self, writer: DocxDocumentWriterBase) -> None:
        self.__writer: DocxDocumentWriterBase = writer
        self.__builder_ex: DocxBuilder | None = None
        self.__builder_ids: DocxBuilder | None = None
        self.__builder_extensible: DocxBuilder | None = None
        self.__comment_id_to_para_id_map: IntToIntDictionary = IntToIntDictionary()

        if writer.compliance != OoxmlComplianceCore.Ecma376:
            self.__builder_ex = writer.create_child_part_and_builder(
                "commentsExtended.xml",
                docxcontenttype.CommentsExtended,
                writer.rel_types.comments_ex)
            self.__builder_ex.start_document_with_standard_namespaces("w15:commentsEx")

            if writer.ms_word_extensions_version >= MsWordVersionCore.Word2016:
                self.__builder_ids = writer.create_child_part_and_builder(
                    "commentsIds.xml",
                    docxcontenttype.CommentsIds,
                    writer.rel_types.comments_ids)
                self.__builder_ids.start_document_with_standard_namespaces("w16cid:commentsIds")

            if writer.ms_word_extensions_version >= MsWordVersionCore.Word2019:
                self.__builder_extensible = writer.create_child_part_and_builder(
                    "commentsExtensible.xml",
                    docxcontenttype.CommentsExtensible,
                    writer.rel_types.comments_extensible)
                self.__builder_extensible.start_document_with_standard_namespaces(
                    "w16cex:commentsExtensible")

        self.__builder: DocxBuilder = writer.create_child_part_and_builder(
            "comments.xml",
            docxcontenttype.Comments,
            writer.rel_types.comments)
        self.__builder.start_document_with_standard_namespaces("w:comments")

    def close(self) -> None:
        self.__builder.end_document()

        if self.__builder_ex is not None:
            self.__builder_ex.end_document()

        if self.__builder_ids is not None:
            self.__builder_ids.end_document()

        if self.__builder_extensible is not None:
            self.__builder_extensible.end_document()

    def generate_durable_id(self) -> int:
        while True:
            # The hash code of a new GUID; made positive below.
            durable_id = randomutil.guid_hash_code(randomutil.new_guid())
            # Let's use positive values.
            durable_id &= 0x7fffffff

            if durable_id == 0:
                continue

            if self.__writer.save_info.UsedCommentDurableIds.contains(durable_id):
                continue

            self.__writer.save_info.UsedCommentDurableIds.add(durable_id)

            return durable_id

    def get_or_generate_para_id(self, comment: Comment) -> int:
        para_id = comment.last_paragraph.para_id

        if para_id == 0:
            para_id = self.__writer.generate_para_id(
                comment.last_paragraph.parent_story.story_type)

        self.__writer.comment_paragraph_to_para_id.add(comment.last_paragraph, para_id)
        self.__comment_id_to_para_id_map.add(comment.id, para_id)

        return para_id

    def write_comment_ex(self, comment: Comment, paraId: int) -> None:
        if self.__builder_ex is None:
            return

        self.__builder_ex.start_element("w15:commentEx")

        # Note here is w15 prefix.
        self.__builder_ex.write_attribute("w15:paraId", nrxxmlutil.int_to_hex(paraId))

        if (comment.parent_id != Comment.NoParent) and \
                self.__comment_id_to_para_id_map.contains_key(comment.parent_id):
            self.__builder_ex.write_attribute(
                "w15:paraIdParent",
                nrxxmlutil.int_to_hex(self.__comment_id_to_para_id_map[comment.parent_id]))

        self.__builder_ex.write_attribute("w15:done", comment.done)

        self.__builder_ex.end_element()  # w15:commentEx

    def write_comment_extensible(self, comment: Comment) -> None:
        if self.__builder_extensible is None or (
                comment.date_time_utc == datetime.datetime.min
                and not comment.is_intelligent_placeholder
                and not comment.has_reactions):
            return

        self.__builder_extensible.start_element("w16cex:commentExtensible")

        self.__builder_extensible.write_attribute(
            "w16cex:durableId",
            nrxxmlutil.int_to_hex(comment.durable_id))

        if comment.date_time_utc != datetime.datetime.min:
            self.__builder_extensible.write_attribute("w16cex:dateUtc", comment.date_time_utc)

        # It seems MS Word does not write 'intelligentPlaceholder' if it is 'false'.
        if comment.is_intelligent_placeholder:
            self.__builder_extensible.write_attribute(
                "w16cex:intelligentPlaceholder",
                comment.date_time_utc)

        if comment.has_reactions:
            self.write_comment_reaction_extension(comment.reactions)

        self.__builder_extensible.end_element()  # w16cex:commentExtensible

    def write_comment_id(self, comment: Comment, paraId: int) -> None:
        if self.__builder_ids is None:
            return

        self.__builder_ids.start_element("w16cid:commentId")

        self.__builder_ids.write_attribute("w16cid:paraId", nrxxmlutil.int_to_hex(paraId))

        durable_id = comment.durable_id
        if durable_id == 0:
            comment.durable_id = self.generate_durable_id()

        self.__builder_ids.write_attribute(
            "w16cid:durableId",
            nrxxmlutil.int_to_hex(comment.durable_id))

        self.__builder_ids.end_element()  # w16cid:commentId

    def write_comment_reaction(self, reaction: CommentReaction) -> None:
        self.__builder_extensible.start_element("cr:reaction")
        self.__builder_extensible.write_attribute("reactionType", reaction.reaction_type)

        for reaction_info in reaction.reaction_infos:
            self.write_comment_reaction_info(reaction_info)

        self.__builder_extensible.end_element()  # cr:reaction

    def write_comment_reaction_extension(self, reactions: CommentReactionCollection) -> None:
        self.__builder_extensible.start_element("w16cex:extLst")
        self.__builder_extensible.start_element("w16:ext")

        self.__builder_extensible.write_attribute_string(
            "w16:uri",
            docxcommentsextensiblereader.ReactionsExtentionUri)

        self.__builder_extensible.start_element("cr:reactions")
        namespaces = DocxNamespaces(
            self.__builder_extensible.ooxml_compliance == OoxmlComplianceCore.IsoStrict)
        self.__builder_extensible.write_attribute_string("xmlns:cr", namespaces.comment_reaction)

        for reaction in reactions:
            self.write_comment_reaction(reaction)

        self.__builder_extensible.end_element()  # cr:reactions
        self.__builder_extensible.end_element()  # w16:ext
        self.__builder_extensible.end_element()  # w16cex:extLst

    def write_comment_reaction_info(self, reactionInfo: CommentReactionInfo) -> None:
        self.__builder_extensible.start_element("cr:reactionInfo")

        if reactionInfo.date_time_utc != datetime.datetime.min:
            self.__builder_extensible.write_attribute("dateUtc", reactionInfo.date_time_utc)

        if stringutil.has_chars(reactionInfo.user_id):
            self.__builder_extensible.start_element("cr:user")

            self.__builder_extensible.write_attribute("userId", reactionInfo.user_id)
            self.__builder_extensible.write_attribute("userProvider", reactionInfo.user_provider)
            self.__builder_extensible.write_attribute("userName", reactionInfo.user_name)

            self.__builder_extensible.end_element()  # cr:user

        self.__builder_extensible.end_element()  # cr:reactionInfo

    def write_end(self) -> None:
        self.__builder.end_element()  # w:comment

        # Restore current writer's builder to "Main Document" part.
        self.__writer.pop_builder()

    def write_start(self, comment: Comment, annotationId: int) -> None:
        para_id = self.get_or_generate_para_id(comment)

        self.write_comment_ex(comment, para_id)
        self.write_comment_id(comment, para_id)
        self.write_comment_extensible(comment)

        self.__builder.start_element("w:comment")
        self.__builder.write_attribute("w:id", annotationId)
        self.__builder.write_attribute("w:author", comment.author)

        if comment.local_date_time != datetime.datetime.min:
            # On saving a document, MS Word writes comment local time as is, without conversion to UTC. Do the same.
            # DateTimeKind.Unspecified is 0 in this port.
            self.__builder.write_attribute("w:date", comment.local_date_time, 0)

        self.__builder.write_attribute("w:initials", comment.initial)

        # All the following story nodes will be written to "Comments" part.
        self.__writer.push_builder(self.__builder)