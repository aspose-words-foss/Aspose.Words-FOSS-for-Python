from __future__ import annotations

from typing import TYPE_CHECKING, overload

from aspose.foundation.base import debug
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.words_foss.model.markup.markuplevel import MarkupLevel
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.markup.sdt.sdtappearance import SdtAppearance
    from aspose.words_foss.model.markup.sdt.sdttype import SdtType
    from aspose.words_foss.model.markup.sdt.sdtwebextensionrelationship import SdtWebExtensionRelationship
    from aspose.words_foss.model.nodes import nodeutil
    from aspose.words_foss.model.formatting import revisionattr
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    MarkupLevel = _lazy_import(globals(), 'MarkupLevel', 'aspose.words_foss.model.markup.markuplevel', 'MarkupLevel')
    Node = _lazy_import(globals(), 'Node', 'aspose.words_foss.model.nodes.node', 'Node')
    SdtAppearance = _lazy_import(globals(), 'SdtAppearance', 'aspose.words_foss.model.markup.sdt.sdtappearance', 'SdtAppearance')
    SdtType = _lazy_import(globals(), 'SdtType', 'aspose.words_foss.model.markup.sdt.sdttype', 'SdtType')
    SdtWebExtensionRelationship = _lazy_import(globals(), 'SdtWebExtensionRelationship', 'aspose.words_foss.model.markup.sdt.sdtwebextensionrelationship', 'SdtWebExtensionRelationship')
    nodeutil = _lazy_import(globals(), 'nodeutil', 'aspose.words_foss.model.nodes', 'nodeutil')
    revisionattr = _lazy_import(globals(), 'revisionattr', 'aspose.words_foss.model.formatting', 'revisionattr')

if TYPE_CHECKING:
    from aspose.words_foss.model.buildingblocks.buildingblock import BuildingBlock
    from aspose.words_foss.model.revisions.editrevision import EditRevision
    from aspose.words_foss.model.revisions.moverevision.moverevision import MoveRevision
    from aspose.words_foss.model.document.revisionsview import RevisionsView


class StructuredDocumentTag_partial_part_4:

    @property
    def building_block_category(self) -> str:
        from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
        self.validate_usage(self.is_sdt_doc_part, StructuredDocumentTag._StructuredDocumentTag__error_building_block_category)
        return self.control_properties.building_block_category

    @building_block_category.setter
    def building_block_category(self, value: str) -> None:
        from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
        argumentutil.check_not_null(value, "value")
        self.validate_usage(self.sdt_type == SdtType.BuildingBlockGallery, StructuredDocumentTag._StructuredDocumentTag__error_building_block_category)
        self.control_properties.building_block_category = value

    @property
    def building_block_gallery(self) -> str:
        from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
        self.validate_usage(self.is_sdt_doc_part, StructuredDocumentTag._StructuredDocumentTag__error_building_block_type)
        return self.control_properties.building_block_type

    @building_block_gallery.setter
    def building_block_gallery(self, value: str) -> None:
        from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
        argumentutil.check_not_null(value, "value")
        self.validate_usage(self.sdt_type == SdtType.BuildingBlockGallery, StructuredDocumentTag._StructuredDocumentTag__error_building_block_type)
        self.control_properties.building_block_type = value

    @property
    def checked(self) -> bool:
        from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
        self.validate_usage(self.sdt_type == SdtType.Checkbox, StructuredDocumentTag._StructuredDocumentTag__error_checkbox_checked)
        return self.control_properties.checked

    @checked.setter
    def checked(self, value: bool) -> None:
        from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
        self.validate_usage(self.sdt_type == SdtType.Checkbox, StructuredDocumentTag._StructuredDocumentTag__error_checkbox_checked)
        self.control_properties.checked = value
        self.update_checkbox_content(value)

    def clear_run_attrs(self) -> None:
        self._StructuredDocumentTag__contents_run_pr.clear()

    @property
    def content_value(self) -> str:
        from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
        return self.get_text().strip(''.join(StructuredDocumentTag._StructuredDocumentTag__breaks))

    @property
    def delete_revision(self) -> EditRevision:
        return self.contents_run_pr.delete_revision

    @delete_revision.setter
    def delete_revision(self, value: EditRevision) -> None:
        self.contents_run_pr.delete_revision = value

    def fetch_inherited_run_attr(self, key: int) -> object:
        return self._StructuredDocumentTag__contents_run_pr.fetch_inherited_attr(key)

    @overload
    def get_direct_run_attr(self, key: int, /) -> object: ...
    @overload
    def get_direct_run_attr(self, key: int, revisionsView: RevisionsView, /) -> object: ...
    def get_direct_run_attr(self, key: int, revisionsView: RevisionsView = ..., /) -> object:
        if revisionsView is ...:
            return self._StructuredDocumentTag__contents_run_pr[key]
        return self._StructuredDocumentTag__contents_run_pr.get_direct_attr(key, revisionsView)

    @property
    def has_non_markup_non_annotation_descendant(self) -> bool:
        node = self.next_pre_order(self)
        while node is not None and (nodeutil.is_markup_node(node) or nodeutil.is_cross_structure_annotation(node)):
            node = node.next_pre_order(self)
        return node is not None

    def insert_default_content_if_empty(self) -> None:
        from aspose.words_foss.model.markup.sdt import sdtcontenthelper
        if not self.xml_mapping.is_empty:
            return


        composite_child = self.first_non_markup_composite_descendant
        if composite_child is not None:
            if ((composite_child is not self.last_non_markup_composite_descendant) or
                    (composite_child.first_non_annotation_child is not None) or
                    (composite_child.node_type != NodeType.Paragraph)):
                return
        else:
            if self.has_non_markup_non_annotation_descendant:
                return

        self.is_showing_placeholder_text = True
        if (self.placeholder is not None) or (self.sdt_type == SdtType.Picture) or (self.sdt_type == SdtType.Checkbox):
            if composite_child is not None:
                # Keep annotations.
                self.insert_before(composite_child.first_child, None, composite_child)
                composite_child.remove()

            sdtcontenthelper.insert_default_content(self, True)
        else:
            sdtcontenthelper.insert_content_for_empty_sdt(
                composite_child if composite_child is not None else self,
                self.contents_run_pr,
                (self.level == MarkupLevel.Block) and (composite_child is None),
                self.end_character_run_pr,
            )

    @property
    def insert_revision(self) -> EditRevision:
        return self.contents_run_pr.insert_revision

    @insert_revision.setter
    def insert_revision(self, value: EditRevision) -> None:
        self.contents_run_pr.insert_revision = value

    @property
    def is_docx_extension(self) -> bool:
        return ((self.sdt_type == SdtType.Checkbox) or
                (self.sdt_type == SdtType.EntityPicker) or
                self.is_repeating_section or
                self.is_repeating_section_item or
                (self.appearance != SdtAppearance.Default) or
                (self.web_extension_relationship != SdtWebExtensionRelationship.None_) or
                (self.base_color is not None) or
                (self.theme_color is not None) or
                self.xml_mapping.is_docx_15_extension)

    @property
    def is_repeating_section_item(self) -> bool:
        return self.sdt_type == SdtType.RepeatingSectionItem

    @property
    def is_sdt_doc_part(self) -> bool:
        return (self.sdt_type == SdtType.BuildingBlockGallery) or (self.sdt_type == SdtType.DocPartObj)

    @property
    def move_from_revision(self) -> MoveRevision:
        return self.contents_run_pr.move_from_revision

    @move_from_revision.setter
    def move_from_revision(self, value: MoveRevision) -> None:
        self.contents_run_pr.move_from_revision = value

    @property
    def move_to_revision(self) -> MoveRevision:
        return self.contents_run_pr.move_to_revision

    @move_to_revision.setter
    def move_to_revision(self, value: MoveRevision) -> None:
        self.contents_run_pr.move_to_revision = value

    @property
    def placeholder(self) -> BuildingBlock:
        return self._StructuredDocumentTag__placeholder

    def remove_move_revisions(self) -> None:
        self.contents_run_pr.remove(revisionattr.MoveFromRevision)
        self.contents_run_pr.remove(revisionattr.MoveToRevision)

    def remove_run_attr(self, key: int) -> None:
        self._StructuredDocumentTag__contents_run_pr.remove(key)

    @overload
    def remove_self_only(self) -> None: ...
    @overload
    def remove_self_only(self, isUpdateDataBoundContent: bool, /) -> None: ...
    def remove_self_only(self, isUpdateDataBoundContent: bool = ..., /) -> None:
        if isUpdateDataBoundContent is ...:
            isUpdateDataBoundContent = True
        # WORDSNET-13527 Update data bound content before removing this sdt.
        if isUpdateDataBoundContent:
            self.xml_mapping.update_content()

        nodeutil.reset_displaced_annotation_references(self, True)

        self.core_remove_self_only()

    def set_checkbox_run_attr(self, key: int, value: object) -> None:
        from aspose.words_foss.model.markup.sdt import sdtcontenthelper
        cur_run = self.get_child(NodeType.Run, 0, True)
        if cur_run is None:
            sdtcontenthelper.insert_default_content(self, False)
            cur_run = self.get_child(NodeType.Run, 0, True)
        cur_run.run_pr.set_attr(key, value)
        check_box = self.control_properties
        cur_run.run_pr.name = (check_box.checked_state_info.font_name if check_box.checked
                               else check_box.unchecked_state_info.font_name)

    def set_run_attr(self, key: int, value: object) -> None:
        self._StructuredDocumentTag__contents_run_pr.set_attr(key, value)

        # WORDSNET-15602 Sets attribute for both RunPr collections - SDT and SDT Content.
        if self.sdt_type == SdtType.Checkbox:
            self.set_checkbox_run_attr(key, value)

    @property
    def tag(self) -> str:
        return self._StructuredDocumentTag__tag

    @tag.setter
    def tag(self, value: str) -> None:
        argumentutil.check_not_null(value, "value")
        self._StructuredDocumentTag__tag = value

    @property
    def theme_color(self) -> str:
        return self._StructuredDocumentTag__theme_color

    @theme_color.setter
    def theme_color(self, value: str) -> None:
        self._StructuredDocumentTag__theme_color = value

    @overload
    def to_string(self) -> str: ...
    @overload
    def to_string(self, saveFormat: SaveFormat, /) -> str: ...
    @overload
    def to_string(self, saveOptions: SaveOptions, /) -> str: ...
    def to_string(self, saveFormat: SaveFormat | SaveOptions = ..., /) -> str:
        if saveFormat is ...:
            return "{} <{}:{}>".format(
                Node.to_string(self),
                self.level.name,
                "" if self.tag is None else self.tag,
            )
        return Node.to_string(self, saveFormat)

    @property
    def web_extension_relationship(self) -> SdtWebExtensionRelationship:
        return self._StructuredDocumentTag__web_extension_relationship

    @web_extension_relationship.setter
    def web_extension_relationship(self, value: SdtWebExtensionRelationship) -> None:
        self._StructuredDocumentTag__web_extension_relationship = value


from inspect import getattr_static as _static

StructuredDocumentTag_partial_part_4.remove_self_only = _api.keywords(_static(StructuredDocumentTag_partial_part_4, 'remove_self_only'), False, [[], ['isUpdateDataBoundContent']])
StructuredDocumentTag_partial_part_4.to_string = _api.keywords(_static(StructuredDocumentTag_partial_part_4, 'to_string'), False, [[], ['saveFormat'], ['saveOptions']])
