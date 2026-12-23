from __future__ import annotations
from aspose.words_foss.model.document.documentbase_partial_part_1 import DocumentBase_partial_part_1
from aspose.words_foss.model.document.documentbase_partial_part_2 import DocumentBase_partial_part_2

from typing import overload

from aspose.words_foss.model.nodes.compositenode import CompositeNode
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.settings.docpr import DocPr
    from aspose.words_foss.model.importing.importformatmode import ImportFormatMode
    from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener
    from aspose.words_foss.model.loading.iresourceloadingcallback import IResourceLoadingCallback
    from aspose.words_foss.model.document.iwarningcallback import IWarningCallback
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.nodechangingcallbackchain import NodeChangingCallbackChain
    from aspose.words_foss.model.nodes.nullnode import NullNode
    from aspose.words_foss.model.document.personcollectioninternal import PersonCollectionInternal
    from aspose.words_foss.model.document.uniqueidmanager import UniqueIdManager
    from aspose.words_foss.model.document.variablecollection import VariableCollection
    from aspose.words_foss.model.document.warninginfo import WarningInfo
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    DocPr = _lazy_import(globals(), 'DocPr', 'aspose.words_foss.model.settings.docpr', 'DocPr')
    ImportFormatMode = _lazy_import(globals(), 'ImportFormatMode', 'aspose.words_foss.model.importing.importformatmode', 'ImportFormatMode')
    Node = _lazy_import(globals(), 'Node', 'aspose.words_foss.model.nodes.node', 'Node')
    NodeChangingCallbackChain = _lazy_import(globals(), 'NodeChangingCallbackChain', 'aspose.words_foss.model.nodes.nodechangingcallbackchain', 'NodeChangingCallbackChain')
    NullNode = _lazy_import(globals(), 'NullNode', 'aspose.words_foss.model.nodes.nullnode', 'NullNode')
    PersonCollectionInternal = _lazy_import(globals(), 'PersonCollectionInternal', 'aspose.words_foss.model.document.personcollectioninternal', 'PersonCollectionInternal')
    UniqueIdManager = _lazy_import(globals(), 'UniqueIdManager', 'aspose.words_foss.model.document.uniqueidmanager', 'UniqueIdManager')
    VariableCollection = _lazy_import(globals(), 'VariableCollection', 'aspose.words_foss.model.document.variablecollection', 'VariableCollection')
    WarningInfo = _lazy_import(globals(), 'WarningInfo', 'aspose.words_foss.model.document.warninginfo', 'WarningInfo')


class DocumentBase(DocumentBase_partial_part_1, DocumentBase_partial_part_2, CompositeNode):
    MapDivider: int = 1024

    def __init__(self) -> None:
        # Fields are zeroed before the base constructor runs, as in C#.
        self.InternManager: 'InternManager' = None
        self.__null_node: Node = None
        self.__node_changing_callback_chain: NodeChangingCallbackChain = None
        self.__tree_change_count: int = 0
        self.__next_shape_id: int = 0
        self.__next_dml_text_box_id: int = 0
        self.__next_annotation_id: int = 0
        self.__sdt_id_manager: UniqueIdManager = None
        self.__sdt_placeholder_manager: 'SdtPlaceholderManager' = None
        self.__is_ignore_last_section_break: bool = False
        self.__font_infos: 'FontInfoCollection' = None
        self.__styles: 'StyleCollection' = None
        self.__lists: 'ListCollection' = None
        self.__html_block_collection: 'HtmlBlockCollection' = None
        self.__people: PersonCollectionInternal = None
        self.__doc_pr: DocPr = None
        self.__variables: VariableCollection = None
        self.__footnote_separators: 'FootnoteSeparatorCollection' = None
        self.__background_shape: 'Shape' = None
        self.__resource_loading_callback: IResourceLoadingCallback = None
        self.__warning_callback: IWarningCallback = None
        self.__temporary_doc: 'Document' = None
        self._image_transparency_flag_cache: dict[int, bool] = None
        self.__is_test_mode_for_text_wrapping: bool = False
        self.__is_test_mode_for_bounding_box: bool = False
        self.__is_test_mode_for_word_art: bool = False
        self.__suspend_mapped_custom_xml_update: int = 0
        super().__init__()

        from aspose.words_foss.model.fonts.fontinfocollection import FontInfoCollection
        from aspose.words_foss.model.footnotes.footnoteseparatorcollection import FootnoteSeparatorCollection
        from aspose.words_foss.model.formatting.htmlblockcollection import HtmlBlockCollection
        from aspose.words_foss.model.lists.listcollection import ListCollection
        from aspose.words_foss.model.styles.stylecollection import StyleCollection

        # Field initializers and the constructor body, in C# order.
        self.__null_node = NullNode(self)

        # We just need a start to make new shapes unique ids.
        # This number is well above MS Word native shape numbers so its safe.
        self.__next_shape_id = 100000

        # Textbox 'id' is an unsignedShort value; half of ushort.MaxValue is used as the start.
        # 0x7FFF is excluded from the id range (WORDSNET-22298).
        self.__next_dml_text_box_id = 32768

        self.__font_infos = FontInfoCollection()
        self.__styles = StyleCollection(self)
        self.__lists = ListCollection(self)
        self.__html_block_collection = HtmlBlockCollection()
        self.__people = PersonCollectionInternal()
        self.__doc_pr = DocPr()
        self.__variables = VariableCollection()
        self.__footnote_separators = FootnoteSeparatorCollection()
        self.__node_changing_callback_chain = NodeChangingCallbackChain()

    @overload
    def clone(self, isCloneChildren: bool, cloningListener: INodeCloningListener, /) -> Node: ...
    @overload
    def clone(self, isCloneChildren: bool, /) -> Node: ...
    def clone(self, isCloneChildren: bool, cloningListener: INodeCloningListener = ..., /) -> Node:
        if cloningListener is ...:
            return Node.clone(self, isCloneChildren)

        # Calling the base clones all child nodes if necessary.
        # We don't need to import child nodes because all styles, lists etc are cloned too
        # and existing ids will work fine.
        lhs = CompositeNode.clone(self, isCloneChildren, cloningListener)

        lhs.__null_node = NullNode(lhs)
        lhs.__node_changing_callback_chain = NodeChangingCallbackChain()

        # The SDT id manager is shallow-cloned by the base; the ids are restored below
        # by RestoreSdtIds, so the placeholder manager is recreated on demand.
        lhs.__sdt_id_manager = None

        # Placeholders are created again and attached to SDTs when needed.
        lhs.__sdt_placeholder_manager = None

        # Copy only objects that can be changed during the document lifetime.
        lhs.__font_infos = self.__font_infos.clone()
        lhs.__styles = self.__styles.clone(lhs)
        lhs.__lists = self.__lists.clone(lhs, cloningListener)
        lhs.__doc_pr = self.__doc_pr.clone()
        lhs.__variables = self.__variables.clone()
        lhs.__footnote_separators = self.__footnote_separators.clone(lhs, cloningListener)
        lhs.__html_block_collection = self.__html_block_collection.clone()
        lhs.__people = self.__people.clone()

        if self.__background_shape is not None:
            lhs.__background_shape = lhs.import_node(self.__background_shape, True, cloningListener)

        if isCloneChildren:
            self.restore_sdt_ids(lhs)

        if self.InternManager is not None:
            lhs.InternManager = None

        # WORDSNET-28264 The temporary document is not safe to use in a cloned copy.
        lhs.__temporary_doc = None

        return lhs

    @property
    def doc_pr(self) -> DocPr:
        return self.__doc_pr

    @property
    def document(self) -> 'DocumentBase':
        return self

    @property
    def font_infos(self) -> 'FontInfoCollection':
        return self.__font_infos

    @property
    def footnote_separators(self) -> 'FootnoteSeparatorCollection':
        return self.__footnote_separators

    def get_next_dml_text_box_id(self) -> int:
        value = self.__next_dml_text_box_id
        self.__next_dml_text_box_id = value + 1
        return value

    @property
    def html_block_collection(self) -> 'HtmlBlockCollection':
        return self.__html_block_collection

    @overload
    def import_node(self, srcNode: Node, isImportChildren: bool, /) -> Node: ...
    @overload
    def import_node(self, srcNode: Node, isImportChildren: bool, cloningListener: INodeCloningListener, /) -> Node: ...
    @overload
    def import_node(self, srcNode: Node, isImportChildren: bool, importFormatMode: ImportFormatMode, /) -> Node: ...
    @overload
    def import_node(self, srcNode: Node, isImportChildren: bool, importFormatMode: ImportFormatMode, cloningListener: INodeCloningListener, /) -> Node: ...
    def import_node(self, srcNode: Node, isImportChildren: bool, cloningListener: INodeCloningListener | ImportFormatMode = ..., cloningListener_4: INodeCloningListener = ..., /) -> Node:
        from aspose.words_foss.model.importing.nodeimporter import NodeImporter

        # ImportNode(srcNode, isImportChildren): UseDestinationStyles and no listener.
        import_format_mode = ImportFormatMode.UseDestinationStyles
        listener = None
        if isinstance(cloningListener, ImportFormatMode):
            import_format_mode = cloningListener
            if cloningListener_4 is not ...:
                listener = cloningListener_4
        elif cloningListener is not ...:
            listener = cloningListener

        importer = NodeImporter(srcNode.document, self, import_format_mode)
        return importer.import_node(srcNode, isImportChildren, listener)

    @property
    def is_ignore_last_section_break(self) -> bool:
        return self.__is_ignore_last_section_break

    @is_ignore_last_section_break.setter
    def is_ignore_last_section_break(self, value: bool) -> None:
        self.__is_ignore_last_section_break = value

    @property
    def is_test_mode_for_text_wrapping(self) -> bool:
        return self.__is_test_mode_for_text_wrapping

    @is_test_mode_for_text_wrapping.setter
    def is_test_mode_for_text_wrapping(self, value: bool) -> None:
        self.__is_test_mode_for_text_wrapping = value

    @property
    def lists(self) -> 'ListCollection':
        return self.__lists

    @property
    def null_node(self) -> Node:
        return self.__null_node

    @property
    def people(self) -> PersonCollectionInternal:
        return self.__people

    def reset_state(self) -> None:
        from aspose.words_foss.model.styles.stylecollection import StyleCollection

        self.__styles = StyleCollection(self)
        self.remove_all_children()

    @property
    def resource_loading_callback(self) -> IResourceLoadingCallback:
        return self.__resource_loading_callback

    @resource_loading_callback.setter
    def resource_loading_callback(self, value: IResourceLoadingCallback) -> None:
        self.__resource_loading_callback = value

    def restore_sdt_ids(self, lhs: 'DocumentBase') -> None:
        sdts = self.get_child_nodes(NodeType.StructuredDocumentTag, True)
        if sdts.count != 0:
            dst_sdts = lhs.get_child_nodes(NodeType.StructuredDocumentTag, True)
            for sdt_idx in range(dst_sdts.count):
                dst_sdts[sdt_idx].set_id(sdts[sdt_idx].id)

    @property
    def sdt_id_manager(self) -> UniqueIdManager:
        if self.__sdt_id_manager is None:
            self.__sdt_id_manager = UniqueIdManager()
        return self.__sdt_id_manager

    @property
    def sdt_placeholder_manager(self) -> 'SdtPlaceholderManager':
        if self.__sdt_placeholder_manager is None:
            from aspose.words_foss.model.markup.sdt.sdtplaceholdermanager import SdtPlaceholderManager

            self.__sdt_placeholder_manager = SdtPlaceholderManager(self)
        return self.__sdt_placeholder_manager

    @property
    def styles(self) -> 'StyleCollection':
        return self.__styles

    @property
    def variables(self) -> VariableCollection:
        return self.__variables

    def warn(self, type: WarningType, source: WarningSource, description: str) -> None:
        if self.warning_callback is not None:
            self.warning_callback.warning(WarningInfo(type, source, description))

    @property
    def warning_callback(self) -> IWarningCallback:
        return self.__warning_callback

    @warning_callback.setter
    def warning_callback(self, value: IWarningCallback) -> None:
        self.__warning_callback = value


from inspect import getattr_static as _static

DocumentBase.clone = _api.keywords(_static(DocumentBase, 'clone'), False, [['isCloneChildren', 'cloningListener'], ['isCloneChildren']])
DocumentBase.import_node = _api.keywords(_static(DocumentBase, 'import_node'), False, [['srcNode', 'isImportChildren'], ['srcNode', 'isImportChildren', 'cloningListener'], ['srcNode', 'isImportChildren', 'importFormatMode'], ['srcNode', 'isImportChildren', 'importFormatMode', 'cloningListener']])
