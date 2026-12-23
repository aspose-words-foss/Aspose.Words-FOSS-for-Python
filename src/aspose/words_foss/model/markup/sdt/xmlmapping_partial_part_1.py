from __future__ import annotations
from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.document.loadformat import LoadFormat
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.drawing.shape import Shape
from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.text import controlchar
    from aspose.words_foss.model.document import fileformatutil
    from aspose.words_foss.model.markup.sdt import sdtcontenthelper
    from aspose.foundation.base import mathutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.base.fileformat import FileFormat
    from aspose.foundation.images import imageutil
    from dotnet.encoding import Encoding
    from dotnet.encoding import MemoryStream
    from aspose.words_foss.model.markup.markuplevel import MarkupLevel
    from aspose.words_foss.model.markup.sdt.sdttype import SdtType
    from aspose.words_foss.model.markup.sdt.xmlmappingcontext import XmlMappingContext
else:
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    fileformatutil = _lazy_import(globals(), 'fileformatutil', 'aspose.words_foss.model.document', 'fileformatutil')
    sdtcontenthelper = _lazy_import(globals(), 'sdtcontenthelper', 'aspose.words_foss.model.markup.sdt', 'sdtcontenthelper')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    FileFormat = _lazy_import(globals(), 'FileFormat', 'aspose.foundation.base.fileformat', 'FileFormat')
    imageutil = _lazy_import(globals(), 'imageutil', 'aspose.foundation.images', 'imageutil')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    MarkupLevel = _lazy_import(globals(), 'MarkupLevel', 'aspose.words_foss.model.markup.markuplevel', 'MarkupLevel')
    SdtType = _lazy_import(globals(), 'SdtType', 'aspose.words_foss.model.markup.sdt.sdttype', 'SdtType')


class XmlMapping_partial_part_1:
    @staticmethod
    def insert_document(sdt: StructuredDocumentTag, doc: Document) -> bool:
        if (
            sdt.level != MarkupLevel.Inline
            or sdt.parent_node.node_type != NodeType.Paragraph
            or not XmlMapping_partial_part_1.need_move_current_sdt_to_block_level(doc)
        ):
            return sdtcontenthelper.insert_content(sdt, doc, True) is not None

        last_para = doc.last_section.body.last_paragraph
        if sdtcontenthelper.can_remove(last_para):
            last_para.remove()

        sdtcontenthelper.insert_content(sdt, doc, True)

        return True

    @staticmethod
    def need_move_current_sdt_to_block_level(insertedDoc: Document) -> bool:
        if insertedDoc.sections.count > 1:
            return True

        body = insertedDoc.first_section.body
        first = body.first_non_annotation_child
        last = body.last_non_annotation_child

        if sdtcontenthelper.can_remove(last if isinstance(last, Paragraph) else None):
            last = last.previous_non_annotation_sibling

        if last is None:
            return False

        return first is not last and (
            first.next_non_annotation_sibling is not last
            or last.node_type != NodeType.Paragraph
            or last.has_child_nodes
        )

    @staticmethod
    def update_picture(sdt: StructuredDocumentTag, imageBytes: str) -> bool:
        image_data = stringutil.convert_from_base_64_safe(imageBytes)

        if imageutil.get_image_type(image_data) == FileFormat.Unknown:
            return False

        stream = MemoryStream(image_data)

        content_shape = sdt.get_child(NodeType.Shape, 0, True)

        if content_shape is None:
            return False

        content_shape.image_data.set_image(stream)
        XmlMapping_partial_part_1.update_picture_size(content_shape)

        return True

    @staticmethod
    def update_picture_size(contentShape: Shape) -> None:
        width = contentShape.width
        height = contentShape.height

        orig_img_size = imageutil.get_image_size(contentShape.image_data.image_bytes)
        contentShape.set_width_safe(orig_img_size.width_points)
        contentShape.set_height_safe(orig_img_size.height_points)

        has_aspect_ratio = contentShape.aspect_ratio_locked
        contentShape.aspect_ratio_locked = True

        if not mathutil.are_equal(width, height):
            if width > height:
                contentShape.height = height
            else:
                contentShape.width = width
        else:
            if orig_img_size.width_emus < orig_img_size.height_emus:
                contentShape.height = height
            else:
                contentShape.width = width

        contentShape.aspect_ratio_locked = has_aspect_ratio

    @staticmethod
    def update_textbox_sdt(sdt: StructuredDocumentTag, newContent: str, ctx: XmlMappingContext) -> bool:

        stream = MemoryStream(Encoding.UTF8.get_bytes(newContent))

        if stringutil.contains_only_whitespaces(newContent):
            lf = LoadFormat.Text
        elif "<pkg:package" not in newContent:
            lf = LoadFormat.Text
        else:
            lf = fileformatutil.detect_file_format(stream).load_format

        updated = True
        mapped_doc = None
        mapped_para_istd = -2147483648

        saved_sdt_para = None
        if sdt.has_child_nodes and sdt.first_child.node_type == NodeType.Paragraph:
            saved_sdt_para = sdt.first_child.clone(False)

        if lf == LoadFormat.Text or (lf == LoadFormat.Unknown and sdt.sdt_type == SdtType.PlainText):
            if sdt.sdt_type == SdtType.RichText or sdt.multiline:
                pass
            else:
                newContent = newContent.replace(controlchar.CrLf, "").replace(controlchar.ParagraphBreak, "")

            newContent = newContent.replace("_x000d_", "").replace("_x000D_", "")

            sdtcontenthelper.set_display_text(sdt, newContent)
        elif lf != LoadFormat.Unknown:
            if sdt.parent_node.node_type == NodeType.StructuredDocumentTag and not sdt.parent_node.xml_mapping.is_empty:
                return True

            mapped_doc = Document(stream, None, False)

            mapped_para_istd = mapped_doc.first_section.body.first_paragraph.para_pr.istd

            updated = XmlMapping_partial_part_1.insert_document(sdt, mapped_doc)

            for inner_tag in sdt.get_child_nodes(NodeType.StructuredDocumentTag, True):
                ctx.inner_tags.append(inner_tag)
        else:
            return False

        if not sdt.is_removed and not sdt.has_child_nodes:
            sdtcontenthelper.insert_default_content(sdt, True)

            if (
                mapped_doc is not None
                and mapped_para_istd != -2147483648
                and sdt.first_child.node_type == NodeType.Paragraph
            ):
                first_para = sdt.first_child

                if saved_sdt_para is not None:
                    saved_sdt_para.para_pr.expand_to(first_para.para_pr)
                    saved_sdt_para.paragraph_break_run_pr.expand_to(first_para.paragraph_break_run_pr)
                    first_para.text_id = saved_sdt_para.text_id
                    first_para.para_id = saved_sdt_para.para_id

                imported_style = sdt.document.styles.import_style(
                    mapped_doc.styles.get_by_istd(mapped_para_istd, True)
                )
                first_para.para_pr.istd = imported_style.istd
        else:
            sdt.is_showing_placeholder_text = False

        return updated