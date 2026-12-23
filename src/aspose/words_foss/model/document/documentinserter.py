from __future__ import annotations

from typing import overload

from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.document.documentinserter_partial_part_1 import DocumentInserter_partial_part_1
from aspose.words_foss.model.document.documentinserter_partial_part_2 import DocumentInserter_partial_part_2
from aspose.words_foss.model.document.documentinserter_partial_part_3 import DocumentInserter_partial_part_3
from aspose.words_foss.model.text.paragraph import Paragraph
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nodes import nodeutil
    from aspose.words_foss.model.formatting import paraattr
    from aspose.foundation.collections.auto.inttointdictionary import IntToIntDictionary
    from aspose.words_foss.model.document.documentbuilder import DocumentBuilder
    from aspose.words_foss.model.importing.importformatmode import ImportFormatMode
    from aspose.words_foss.model.document.importformatoptions import ImportFormatOptions
    from aspose.words_foss.model.document.importinfocollector import ImportInfoCollector
    from aspose.words_foss.model.importing.nodeimporter import NodeImporter
    from aspose.words_foss.model.formatting.paraprexpandflags import ParaPrExpandFlags
    from aspose.words_foss.model.document.revisionsview import RevisionsView
    from aspose.words_foss.model.styles.style import Style
else:
    nodeutil = _lazy_import(globals(), 'nodeutil', 'aspose.words_foss.model.nodes', 'nodeutil')
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')
    IntToIntDictionary = _lazy_import(globals(), 'IntToIntDictionary', 'aspose.foundation.collections.auto.inttointdictionary', 'IntToIntDictionary')
    DocumentBuilder = _lazy_import(globals(), 'DocumentBuilder', 'aspose.words_foss.model.document.documentbuilder', 'DocumentBuilder')
    ImportFormatMode = _lazy_import(globals(), 'ImportFormatMode', 'aspose.words_foss.model.importing.importformatmode', 'ImportFormatMode')
    ImportInfoCollector = _lazy_import(globals(), 'ImportInfoCollector', 'aspose.words_foss.model.document.importinfocollector', 'ImportInfoCollector')
    ParaPrExpandFlags = _lazy_import(globals(), 'ParaPrExpandFlags', 'aspose.words_foss.model.formatting.paraprexpandflags', 'ParaPrExpandFlags')
    RevisionsView = _lazy_import(globals(), 'RevisionsView', 'aspose.words_foss.model.document.revisionsview', 'RevisionsView')


class DocumentInserter(DocumentInserter_partial_part_1, DocumentInserter_partial_part_2, DocumentInserter_partial_part_3):
    __non_replacing_attrs: list[int] = [2030, 2350, 2360, 2370, 2060, 2380]

    @overload
    def __init__(self, dstDoc: Document, /) -> None: ...
    @overload
    def __init__(self, documentBuilder: DocumentBuilder, /) -> None: ...
    def __init__(self, dstDoc: Document | DocumentBuilder, /) -> None:
        self.__document_builder: DocumentBuilder = None
        self.__dst_doc: Document = None
        self.__node_importer: NodeImporter = None
        self.__info_collector: ImportInfoCollector = ImportInfoCollector()
        self.__para_before: Paragraph = None
        self.__para_after: Paragraph = None
        if isinstance(dstDoc, DocumentBuilder):
            self.__document_builder = dstDoc
            self.__dst_doc = dstDoc.document
        else:
            self.__dst_doc = dstDoc

    @staticmethod
    def apply_list_def_copy(fromPara: Paragraph) -> None:
        list_id = int(fromPara.fetch_para_attr(paraattr.ListId))
        if list_id == 0:
            return

        doc = fromPara.document
        old_list = doc.lists.get_list_by_list_id(list_id)
        new_list = doc.lists.add_copy(old_list)

        cur_para = fromPara
        while cur_para is not None:
            cur_list_id = int(cur_para.para_pr.fetch_attr(paraattr.ListId))

            if cur_list_id == old_list.list_id:
                cur_para.para_pr.set_attr(paraattr.ListId, new_list.list_id)

            cur_para = nodeutil.find_next_paragraph(cur_para)

    @property
    def current_paragraph(self) -> Paragraph:
        return self.document_builder.current_paragraph

    @property
    def document_builder(self) -> DocumentBuilder:
        if self.__document_builder is None:
            self.__document_builder = DocumentBuilder(self.__dst_doc)

        return self.__document_builder

    @property
    def dst_doc(self) -> Document:
        return self.__dst_doc

    def get_source_style(self, importedParagraph: Paragraph) -> Style:
        dst_style = importedParagraph.paragraph_style

        src_styles = self.src_doc.styles

        istd_src_style = self.__node_importer.context.imported_istds.try_get_value_indirect(dst_style.istd)
        if istd_src_style != -2147483648:
            src_style = src_styles.get_by_istd(istd_src_style, False)
        else:
            src_style = src_styles.find_locale_independent_match(dst_style)

        return src_style

    @property
    def is_insert_at_end(self) -> bool:
        return self.__para_after is None or self.__para_after.is_empty_or_contains_only_cross_annotation

    @property
    def is_insert_at_start(self) -> bool:
        return (self.__para_before is None
                or self.__para_after is None
                or self.__para_before.is_empty_or_contains_only_cross_annotation)

    @property
    def options(self) -> ImportFormatOptions:
        return self.__node_importer.context.import_format_options

    def process_no_smart_style(self, paragraph: Paragraph) -> None:
        src_style = self.get_source_style(paragraph)
        if src_style is None:
            return

        dst_para_pr = paragraph.para_pr

        src_style_list_id = int(src_style.fetch_para_attr(paraattr.ListId))
        # If style is not numbered, then exit.
        # WORDSNET-22149 Also do not expand source style, if paragraph is explicitly not a list item to mimic Word.
        if src_style_list_id == 0 or dst_para_pr.is_explicitly_not_list_item:
            return

        # Otherwise, import source style list to apply it to the destination
        # paragraph, if there is no direct list applied yet (i.e. expand listId no-override).
        if dst_para_pr.list_id == 0:
            dst_para_pr.list_id = self.dst_doc.lists.import_list(self.__node_importer.context, src_style_list_id)

        dst_list_id = int(paragraph.fetch_para_attr(paraattr.ListId, RevisionsView.Original))
        # This is listId, which paragraph has in the source document.
        src_list_id = self.__node_importer.context.imported_list_ids.get_key(dst_list_id)
        if IntToIntDictionary.is_null_substitute(src_list_id):
            src_list_id = src_style_list_id

        # This is resolved list level, which paragraph has in both: source and destination document.
        list_level = int(paragraph.fetch_para_attr(paraattr.ListLevel, RevisionsView.Original))

        # WORDSNET-27484 Check, if there is no list level set in numbered style of the source document.
        # If so, then mimic Word and set it from the direct (resolved) list level of the paragraph.
        # Note, resolved list level value is the same in source and destination documents.
        has_src_style_list_level = src_style.para_pr.contains(paraattr.ListLevel)
        if not has_src_style_list_level:
            src_style.para_pr[paraattr.ListLevel] = list_level

        # Expand source style attributes.
        src_style_expanded_para_pr = src_style.get_expanded_para_pr(ParaPrExpandFlags.DocumentDefaults)

        # Restore original list level of the source style.
        if not has_src_style_list_level:
            src_style.para_pr.remove(paraattr.ListLevel)
            # Also remove it from the expanded collection.
            src_style_expanded_para_pr.remove(paraattr.ListLevel)

        # Now check, if resolved source listId is not the same, as the source style listId of the paragraph,
        # then it means the paragraph has direct listId attribute. Word applies its formatting too.
        if src_list_id != src_style_list_id:
            src_list = self.src_doc.lists.get_list_by_list_id(src_list_id)
            src_direct_list_level = src_list.get_list_level_override_aware(list_level)
            src_direct_list_level.para_pr.expand_to(src_style_expanded_para_pr)

        # Preserve direct paragraph attributes.
        dst_para_pr.expand_to(src_style_expanded_para_pr)

        # WORDSNET-22709 Word also collapses it over inherited attributes in destination document.
        # WORDSNET-23909 Don't collapse direct formatting in KeepDifferentStyles mode (by design).
        if self.__node_importer.context.import_format_mode == ImportFormatMode.KeepDifferentStyles:
            keys_to_ignore = dst_para_pr.get_keys()
        else:
            keys_to_ignore = [paraattr.Istd]
        dst_inherited_para_pr = paragraph.get_expanded_para_pr(ParaPrExpandFlags.NoDirectFormatting)
        src_style_expanded_para_pr.collapse(dst_inherited_para_pr, *keys_to_ignore)

        paragraph.para_pr = src_style_expanded_para_pr

    @property
    def src_doc(self) -> Document:
        return self.__node_importer.context.src_doc