from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.words_foss.rw.nrx.reader.inrxstyleidtoistd import INrxStyleIdToIstd
from aspose.words_foss.rw.nrx.reader.ivmlshapereadercontext import IVmlShapeReaderContext
from aspose.words_foss.model.loading.loadoptions import LoadOptions
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.drawing.shape import Shape
from aspose.words_foss.model.tables.table import Table
from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase_partial_part_1 import NrxDocumentReaderBase_partial_part_1
from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase_partial_part_2 import NrxDocumentReaderBase_partial_part_2
from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase_partial_part_3 import NrxDocumentReaderBase_partial_part_3
from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase_partial_part_4 import NrxDocumentReaderBase_partial_part_4
from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase_partial_part_5 import NrxDocumentReaderBase_partial_part_5
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.byteshash import BytesHash
    from aspose.foundation.collections.auto.inttoobjdictionary import IntToObjDictionary
    from aspose.foundation.collections.generic.hashsetgeneric import HashSetGeneric
    from aspose.foundation.collections.generic.sortedintegerlistgeneric import SortedIntegerListGeneric
    from dotnet.encoding import Encoding
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from aspose.words_foss.model.drawing.core.connectorrule import ConnectorRule
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.lists.listdef import ListDef
    from aspose.words_foss.rw.markupresolver import MarkupResolver
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.rw.nrx.reader.nrxstoryreaderbase import NrxStoryReaderBase
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo
    from aspose.words_foss.model.text.parapr import ParaPr
    from aspose.words_foss.model.revisions.revisionbase import RevisionBase
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.sections.sectpr import SectPr
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
    from aspose.words_foss.model.drawing.core.shapepr import ShapePr
    from aspose.words_foss.rw.nrx.reader.storyrevisionstack import StoryRevisionStack
    from aspose.words_foss.model.styles.style import Style
    from aspose.words_foss.model.tables.tablepr import TablePr
    from aspose.words_foss.model.document.warningsource import WarningSource
else:
    IntToObjDictionary = _lazy_import(globals(), 'IntToObjDictionary', 'aspose.foundation.collections.auto.inttoobjdictionary', 'IntToObjDictionary')
    HashSetGeneric = _lazy_import(globals(), 'HashSetGeneric', 'aspose.foundation.collections.generic.hashsetgeneric', 'HashSetGeneric')
    MarkupResolver = _lazy_import(globals(), 'MarkupResolver', 'aspose.words_foss.rw.markupresolver', 'MarkupResolver')
    ParaPr = _lazy_import(globals(), 'ParaPr', 'aspose.words_foss.model.text.parapr', 'ParaPr')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')
    SectPr = _lazy_import(globals(), 'SectPr', 'aspose.words_foss.model.sections.sectpr', 'SectPr')
    StoryRevisionStack = _lazy_import(globals(), 'StoryRevisionStack', 'aspose.words_foss.rw.nrx.reader.storyrevisionstack', 'StoryRevisionStack')
    TablePr = _lazy_import(globals(), 'TablePr', 'aspose.words_foss.model.tables.tablepr', 'TablePr')

if TYPE_CHECKING:
    from aspose.words_foss.model.text.comment import Comment
    from aspose.words_foss.rw.nrx.reader.nrxsectprreaderbase import NrxSectPrReaderBase


class NrxDocumentReaderBase(
    NrxDocumentReaderBase_partial_part_1,
    NrxDocumentReaderBase_partial_part_2,
    NrxDocumentReaderBase_partial_part_3,
    NrxDocumentReaderBase_partial_part_4,
    NrxDocumentReaderBase_partial_part_5,
    INrxStyleIdToIstd,
    IVmlShapeReaderContext,
):
    __toggle_keys: list[int] = [60, 120, 80, 130, 70, 260, 110]

    class InlineInfo:
        def __init__(self, inline: Node, story: Node) -> None:
            self.__inline: Node = inline
            self.__story: Node = story

        @property
        def inline(self) -> Node:
            return self.__inline

        @property
        def story(self) -> Node:
            return self.__story

    def __init__(self, doc: DocumentBase, loadOptions: LoadOptions, warningSource: WarningSource, complianceInfo: OoxmlComplianceInfo, storyReader: NrxStoryReaderBase, sectPrReader: 'NrxSectPrReaderBase') -> None:
        self.IsInAlternateContent: bool = False
        self.StoryRevisionStack: StoryRevisionStack = None
        self.UsedListIds: list[int] = []
        self.TablesWithMissedTableGrid: list[Table] = []
        self.ConnectorRules: dict[str, ConnectorRule] = {}
        self.GlobalSectPr: SectPr = SectPr()
        self.GlobalParaPr: ParaPr = ParaPr()
        self.GlobalRowPr: TablePr = TablePr()
        self.GlobalParagraphBreakRunPr: RunPr = RunPr()
        self.ClickAndTypeStyleId: str = None
        self.DefaultTableStyleId: str = None
        self.__toggle_issue_styles: HashSetGeneric[int] = HashSetGeneric()
        self.__load_options: LoadOptions = None
        self.__doc: DocumentBase = None
        self.__cur_container: CompositeNode = None
        self.__is_in_header_footer: bool = False
        self.__pending_cross_structure_annotations: list[Node] = []
        self.__pending_inlines: list[NrxDocumentReaderBase.InlineInfo] = []
        self.__pending_blocks: list[Node] = []
        self.__pending_paragraphs: list[Paragraph] = []
        self.__z_order_list_header: list[ShapeBase] = []
        self.__z_order_list_main: list[ShapeBase] = []
        self.__shape_original_ids_map: dict[str, ShapeBase] = {}
        self.__all_shapes: list[ShapeBase] = []
        self.__dml_text_boxes: IntToObjDictionary[ShapeBase] = IntToObjDictionary()
        self.__dml_linked_textboxes: dict[int, SortedIntegerListGeneric[ShapeBase]] = {}
        self.__dml_txbx_by_index: dict[int, Shape] = {}
        self.__style_id_to_istd: dict[object, int] = {}
        self.__id_to_bookmark_name: dict[int, str] = {}
        self.__abstract_num_id_to_list_def: dict[int, ListDef] = {}
        self.__image_bytes_by_guid_table: dict[BytesHash, list[int]] = {}
        self.__markup_resolver: MarkupResolver = None
        self.__preserve_space: bool = False
        self.__shape_templates: dict[str, ShapePr] = {}
        self.__compliance_info: OoxmlComplianceInfo = None
        self.__story_reader: NrxStoryReaderBase = None
        self.__sect_pr_reader: 'NrxSectPrReaderBase' = None
        self.__detected_encoding: Encoding = None
        self.__missed_lists_list_def: ListDef = None
        self.__current_custom_xml_revision: RevisionBase = None
        self.__last_sect_pr: SectPr = SectPr()
        self.__is_last_sect_pr_read: bool = False
        self.__default_styles: IntToObjDictionary[Style] = IntToObjDictionary(4)
        self.__pending_block_destination: CompositeNode = None
        self.__missing_shape_sources: dict[Shape, str] = {}
        self.__group_nesting_level: int = 0
        self.__is_block_level_global_sect_pr: bool = False


        self.__doc = doc
        self.__cur_container = doc
        self.__markup_resolver = MarkupResolver(loadOptions, warningSource)
        self.__load_options = loadOptions
        self.__compliance_info = complianceInfo
        self.__story_reader = storyReader
        self.__sect_pr_reader = sectPrReader
        self.StoryRevisionStack = StoryRevisionStack(loadOptions.warning_callback, warningSource)
        # WORDSNET-14959. MS Word versions 2007 - 2019 get LCID from Windows registry.
        if loadOptions.use_system_lcid:
            self.GlobalSectPr.update_defaults_by_lcid()

    def add_and_push_container(self, newContainer: CompositeNode) -> None:
        self.__cur_container.append_child_for_load(newContainer)
        self.__cur_container = newContainer

    def add_comment(self, comment: 'Comment') -> None:
        raise NotImplementedError

    @property
    def compliance_info(self) -> OoxmlComplianceInfo:
        return self.__compliance_info

    @property
    def cur_container(self) -> CompositeNode:
        return self.__cur_container

    @cur_container.setter
    def cur_container(self, value: CompositeNode) -> None:
        self.__cur_container = value

    @property
    def default_styles(self) -> IntToObjDictionary[Style]:
        return self.__default_styles

    @property
    def detected_encoding(self) -> Encoding:
        return self.__detected_encoding

    @detected_encoding.setter
    def detected_encoding(self, value: Encoding) -> None:
        self.__detected_encoding = value

    @property
    def document(self) -> DocumentBase:
        return self.__doc

    def flush_pending_markup(self, node: Node) -> None:
        self.__markup_resolver.flush_pending_starts(node)

    def get_comment_by_id(self, id: int) -> 'Comment':
        raise NotImplementedError

    @property
    def group_nesting_level(self) -> int:
        return self.__group_nesting_level

    @group_nesting_level.setter
    def group_nesting_level(self, value: int) -> None:
        self.__group_nesting_level = value

    @property
    def is_block_level_global_sect_pr(self) -> bool:
        return self.__is_block_level_global_sect_pr

    @is_block_level_global_sect_pr.setter
    def is_block_level_global_sect_pr(self, value: bool) -> None:
        self.__is_block_level_global_sect_pr = value

    @property
    def is_custom_xml_tag(self) -> bool:
        raise NotImplementedError

    @property
    def is_docx(self) -> bool:
        raise NotImplementedError

    @property
    def is_equation_xml_reader(self) -> bool:
        raise NotImplementedError

    def is_external_image(self, src: str) -> bool:
        raise NotImplementedError

    @property
    def is_in_header_footer(self) -> bool:
        return self.__is_in_header_footer

    @is_in_header_footer.setter
    def is_in_header_footer(self, value: bool) -> None:
        self.__is_in_header_footer = value

    @property
    def is_last_sect_pr_read(self) -> bool:
        return self.__is_last_sect_pr_read

    @property
    def is_smart_tag(self) -> bool:
        raise NotImplementedError

    @property
    def last_sect_pr(self) -> SectPr:
        return self.__last_sect_pr

    @property
    def load_options(self) -> LoadOptions:
        return self.__load_options

    def resolve_markup(self) -> None:
        self.__markup_resolver.resolve()