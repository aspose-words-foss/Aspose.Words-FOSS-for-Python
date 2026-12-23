from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.inttoobjdictionary import IntToObjDictionary
    from aspose.foundation.collections.generic.hashsetgeneric import HashSetGeneric
    from aspose.foundation.common import randomutil
    from aspose.words_foss.rw.docx.reader.commentex import CommentEx
    from aspose.words_foss.rw.docx.reader.commentextensible import CommentExtensible
else:
    IntToObjDictionary = _lazy_import(globals(), 'IntToObjDictionary', 'aspose.foundation.collections.auto.inttoobjdictionary', 'IntToObjDictionary')
    HashSetGeneric = _lazy_import(globals(), 'HashSetGeneric', 'aspose.foundation.collections.generic.hashsetgeneric', 'HashSetGeneric')
    randomutil = _lazy_import(globals(), 'randomutil', 'aspose.foundation.common', 'randomutil')
    CommentEx = _lazy_import(globals(), 'CommentEx', 'aspose.words_foss.rw.docx.reader.commentex', 'CommentEx')
    CommentExtensible = _lazy_import(globals(), 'CommentExtensible', 'aspose.words_foss.rw.docx.reader.commentextensible', 'CommentExtensible')

if TYPE_CHECKING:
    from aspose.words_foss.model.text.paragraph import Paragraph


class ParagraphToCommentMapper:
    def __init__(self) -> None:
        self.__durable_ids_used_in_comments = HashSetGeneric()
        self.__para_ids_used_in_comments = HashSetGeneric()
        self.__para_id_to_comment_ex = IntToObjDictionary()
        self.__para_id_to_comment_extensible: dict[int, CommentExtensible] = {}
        self.__para_id_to_paragraph_map = IntToObjDictionary()

    def apply_comment_ex_data(self) -> None:
        enumerator = self.__para_id_to_comment_ex.get_enumerator()

        while enumerator.move_next():
            para_id = enumerator.current_key
            comment_ex = enumerator.current_value

            para = self.__para_id_to_paragraph_map[para_id]
            if para is None:
                continue

            comment = para.get_ancestor(NodeType.Comment)

            # Update Done mark.
            comment.done = comment_ex.Done

            parent_para = self.__para_id_to_paragraph_map[comment_ex.ParentParaId]
            if parent_para is None:
                continue

            parent_comment = parent_para.get_ancestor(NodeType.Comment)

            # Update reference to parent comment.
            comment.parent_id = parent_comment.id

    def apply_comment_extensible_data(self) -> None:
        for para_id, extensible in self.__para_id_to_comment_extensible.items():
            para = self.__para_id_to_paragraph_map[para_id]
            if para is None:
                continue

            comment = para.get_ancestor(NodeType.Comment)

            comment.durable_id = extensible.durable_id
            comment.date_time_utc = extensible.utc_date_time
            comment.reactions = extensible.reactions
            comment.is_intelligent_placeholder = extensible.is_intelligent_placeholder

    @property
    def durable_ids_used_in_comments(self) -> HashSetGeneric[int]:
        return self.__durable_ids_used_in_comments

    def find_comment_extensible(self, durableId: int) -> CommentExtensible:
        for extensible in self.__para_id_to_comment_extensible.values():
            if extensible.durable_id == durableId:
                return extensible
        return None

    def generate_and_store_durable_id(self) -> int:
        return self.generate_and_store_id_to_storage(self.__durable_ids_used_in_comments, "DurableId")

    @staticmethod
    def generate_and_store_id_to_storage(storage: HashSetGeneric[int], initializer: str) -> int:
        mask = 0x7FFFFFFF

        while True:
            new_id = randomutil.guid_hash_code(randomutil.new_guid(initializer)) & mask
            if new_id == 0 or storage.contains(new_id):
                continue

            storage.add(new_id)
            return new_id

    def generate_and_store_para_id(self) -> int:
        return self.generate_and_store_id_to_storage(self.__para_ids_used_in_comments, "ParaId")

    def map_para_id_and_durable_id(self, paraId: int, durableId: int) -> None:
        unique_durable_id = durableId

        if self.__durable_ids_used_in_comments.contains(unique_durable_id):
            if paraId not in self.__para_id_to_comment_extensible:
                unique_durable_id = self.generate_and_store_durable_id()
        else:
            self.__durable_ids_used_in_comments.add(unique_durable_id)

        self.__para_id_to_comment_extensible[paraId] = CommentExtensible(paraId, unique_durable_id)

    def map_para_id_and_paragraph(self, paraId: int, para: 'Paragraph') -> None:
        if (paraId != -2147483648) and (
            self.__para_id_to_comment_ex.contains_key(paraId)
            or paraId in self.__para_id_to_comment_extensible
        ):
            self.__para_id_to_paragraph_map.add(paraId, para)

    def map_para_id_and_parent_para_id(self, paraId: int, paraIdParent: int, done: bool) -> None:
        # WORDSNET-24514 Use last "CommentEx" occurrence from the sequence.
        self.__para_id_to_comment_ex[paraId] = CommentEx(paraIdParent, done)

    def map_para_id_and_resolve_duplicate_if_needed(self, paraId: int) -> int:
        if not self.__para_ids_used_in_comments.contains(paraId):
            self.__para_ids_used_in_comments.add(paraId)
            return paraId

        unique_para_id = self.generate_and_store_para_id()
        if self.__para_id_to_comment_ex.contains_key(paraId):
            self.__para_id_to_comment_ex.add(unique_para_id, CommentEx(0, False))
            new_durable_id = self.generate_and_store_durable_id()
            self.__para_id_to_comment_extensible[unique_para_id] = CommentExtensible(unique_para_id, new_durable_id)
        return unique_para_id

    @property
    def para_id_to_comment_ex(self) -> IntToObjDictionary[CommentEx]:
        return self.__para_id_to_comment_ex

    @property
    def para_id_to_comment_extensible(self) -> dict[int, CommentExtensible]:
        return self.__para_id_to_comment_extensible

    @property
    def para_id_to_paragraph_map(self) -> 'IntToObjDictionary[Paragraph]':
        return self.__para_id_to_paragraph_map

    @property
    def para_ids_used_in_comments(self) -> HashSetGeneric[int]:
        return self.__para_ids_used_in_comments