from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections import dictionaryextension
    from aspose.foundation.crypto import hashutil
    from aspose.words_foss.model.markup.markuplevel import MarkupLevel
    from aspose.words_foss.model.nodes import nodeutil
    from aspose.words_foss.model.document.warninginfo import WarningInfo
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')
    hashutil = _lazy_import(globals(), 'hashutil', 'aspose.foundation.crypto', 'hashutil')
    MarkupLevel = _lazy_import(globals(), 'MarkupLevel', 'aspose.words_foss.model.markup.markuplevel', 'MarkupLevel')
    nodeutil = _lazy_import(globals(), 'nodeutil', 'aspose.words_foss.model.nodes', 'nodeutil')
    WarningInfo = _lazy_import(globals(), 'WarningInfo', 'aspose.words_foss.model.document.warninginfo', 'WarningInfo')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')

if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from aspose.words_foss.model.footnotes.footnotetype import FootnoteType
    from aspose.words_foss.model.drawing.ole.core.iembeddedobject import IEmbeddedObject
    from aspose.words_foss.model.markup.imarkupnode import IMarkupNode
    from aspose.words_foss.rw.inlinemarkupresolver import InlineMarkupResolver
    from aspose.words_foss.model.lists.listdef import ListDef
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.text.paragraph import Paragraph
    from aspose.words_foss.model.revisions.revisionbase import RevisionBase
    from aspose.words_foss.model.drawing.shape import Shape
    from aspose.words_foss.model.drawing.core.shapepr import ShapePr
    from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag


class NrxDocumentReaderBase_partial_part_1:
    @property
    def abstract_num_id_to_list_def(self) -> dict[int, ListDef]:
        return self._NrxDocumentReaderBase__abstract_num_id_to_list_def

    def add_pending_inline(self, inline: Node, ancestor: Node) -> None:
        from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase import NrxDocumentReaderBase

        if ancestor is None:
            ancestor = self._NrxDocumentReaderBase__cur_container
        story = (
            ancestor
            if nodeutil.is_story_node_type(ancestor)
            else ancestor.get_story_ancestor(NodeType.Any)
        )
        info = NrxDocumentReaderBase.InlineInfo(inline, story)
        self._NrxDocumentReaderBase__pending_inlines.append(info)

    def add_pending_paragraph(self, para: Paragraph) -> None:
        self._NrxDocumentReaderBase__pending_paragraphs.append(para)

    def add_shape_type(self, id: str, shapePr: ShapePr) -> None:
        if stringutil.has_chars(id):
            self._NrxDocumentReaderBase__shape_templates[id] = shapePr

    @property
    def current_custom_xml_revision(self) -> RevisionBase:
        return self._NrxDocumentReaderBase__current_custom_xml_revision

    @current_custom_xml_revision.setter
    def current_custom_xml_revision(self, value: RevisionBase) -> None:
        self._NrxDocumentReaderBase__current_custom_xml_revision = value

    def get_bin_data(self, src: str) -> list[int]:
        raise NotImplementedError

    def get_embedded_object(self, id: str) -> IEmbeddedObject:
        raise NotImplementedError

    def get_footnote_by_id(self, footnoteType: FootnoteType, id: int) -> 'Footnote':
        raise NotImplementedError

    def get_last_paragraph_of_sdt(self, sdt: IMarkupNode) -> CompositeNode:
        sdt_children = self._NrxDocumentReaderBase__markup_resolver.get_read_markup_range(sdt)
        composite = None
        for i in range(len(sdt_children) - 1, -1, -1):
            if sdt_children[i].is_composite:
                composite = sdt_children[i]
                while composite is not None and composite.node_type != NodeType.Paragraph:
                    composite = composite.last_non_markup_composite_descendant
                break
        return composite

    def get_missing_source(self, shape: Shape) -> str:
        return self._NrxDocumentReaderBase__missing_shape_sources.get(shape)

    def get_non_duplicated_bytes(self, binData: list[int]) -> list[int]:
        table = self._NrxDocumentReaderBase__image_bytes_by_guid_table
        guid = hashutil.get_sha_512_hash(binData)
        cached_bin_data = dictionaryextension.get_value_or_null(table, guid)
        if cached_bin_data is None:
            cached_bin_data = binData
            table[guid] = cached_bin_data
        return cached_bin_data

    def get_relationship_target(self, relId: str) -> str:
        raise NotImplementedError

    @property
    def id_to_bookmark_name(self) -> dict[int, str]:
        return self._NrxDocumentReaderBase__id_to_bookmark_name

    @property
    def inline_resolver(self) -> InlineMarkupResolver:
        return self._NrxDocumentReaderBase__markup_resolver.inline_resolver

    def mark_missing_source(self, shape: Shape, src: str) -> None:
        self._NrxDocumentReaderBase__missing_shape_sources[shape] = src

    def markup_start(self, sdt: StructuredDocumentTag) -> None:
        if sdt.level == MarkupLevel.Inline:
            self.add_and_push_container(sdt)
        self._NrxDocumentReaderBase__markup_resolver.pending_start(sdt)

    @property
    def preserve_space(self) -> bool:
        return self._NrxDocumentReaderBase__preserve_space

    @preserve_space.setter
    def preserve_space(self, value: bool) -> None:
        self._NrxDocumentReaderBase__preserve_space = value

    def read_bin_data(self) -> None:
        raise NotImplementedError

    def read_global_sect_pr(self, isLastSectPr: bool) -> None:
        self._NrxDocumentReaderBase__sect_pr_reader.read(self, self.GlobalSectPr)
        if isLastSectPr:
            self._NrxDocumentReaderBase__is_last_sect_pr_read = True
        if self.cur_container.node_type == NodeType.Body:
            self.is_block_level_global_sect_pr = True

    def warn(self, warningType: WarningType, source: WarningSource, description: str) -> None:
        callback = self._NrxDocumentReaderBase__load_options.warning_callback
        if callback is not None:
            callback.warning(WarningInfo(warningType, source, description))

    def warn_unexpected(self, description: str) -> None:
        self.warn(WarningType.UnexpectedContent, WarningSource.Nrx, description)