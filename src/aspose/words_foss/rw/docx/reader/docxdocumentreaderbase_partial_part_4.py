from __future__ import annotations
from typing import overload

from aspose.words_foss.model.footnotes.footnote import Footnote
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.docx.reader import docxcommentsreader
    from aspose.words_foss.model.nrx import docxcontenttype
    from aspose.words_foss.rw.docx.reader import docxsettingsreader
    from aspose.words_foss.rw import formatrevisionutil
    from aspose.words_foss.rw.vml import vmlutil
    from aspose.foundation.collections import dictionaryextension
    from aspose.foundation.common import compresseddata
    from aspose.foundation.common import fileformatcore
    from aspose.foundation.images import imageutil
    from aspose.foundation.io import streamutil
    from aspose.foundation.opcpackaging import opccontenttype
    from aspose.foundation.opcpackaging.opcpackagepart import OpcPackagePart
    from aspose.foundation.skia.images.pal import bitmaputilpal
    from dotnet.drawing import SizeF
    from dotnet.encoding import streams
    from aspose.words_foss.model.footnotes.footnotetype import FootnoteType
else:
    docxcommentsreader = _lazy_import(globals(), 'docxcommentsreader', 'aspose.words_foss.rw.docx.reader', 'docxcommentsreader')
    docxcontenttype = _lazy_import(globals(), 'docxcontenttype', 'aspose.words_foss.model.nrx', 'docxcontenttype')
    docxsettingsreader = _lazy_import(globals(), 'docxsettingsreader', 'aspose.words_foss.rw.docx.reader', 'docxsettingsreader')
    formatrevisionutil = _lazy_import(globals(), 'formatrevisionutil', 'aspose.words_foss.rw', 'formatrevisionutil')
    vmlutil = _lazy_import(globals(), 'vmlutil', 'aspose.words_foss.rw.vml', 'vmlutil')
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')
    compresseddata = _lazy_import(globals(), 'compresseddata', 'aspose.foundation.common', 'compresseddata')
    fileformatcore = _lazy_import(globals(), 'fileformatcore', 'aspose.foundation.common', 'fileformatcore')
    imageutil = _lazy_import(globals(), 'imageutil', 'aspose.foundation.images', 'imageutil')
    streamutil = _lazy_import(globals(), 'streamutil', 'aspose.foundation.io', 'streamutil')
    opccontenttype = _lazy_import(globals(), 'opccontenttype', 'aspose.foundation.opcpackaging', 'opccontenttype')
    bitmaputilpal = _lazy_import(globals(), 'bitmaputilpal', 'aspose.foundation.skia.images.pal', 'bitmaputilpal')
    SizeF = _lazy_import(globals(), 'SizeF', 'dotnet.drawing', 'SizeF')
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')


class DocxDocumentReaderBase_partial_part_4:
    def do_read(self) -> None:
        raise NotImplementedError

    def ensure_style_points_to_existing_list(self) -> None:
        for list in self.document.lists:
            self.fix_list_style(list)

    @overload
    def get_bin_data(self, relId: str, /) -> list[int]: ...
    @overload
    def get_bin_data(self, imagePart: OpcPackagePart, /) -> tuple[list[int], str]: ...
    def get_bin_data(self, relId: str | OpcPackagePart, contentType: str = ..., /) -> list[int]:
        if isinstance(relId, str):
            image_part = self.get_relationship_target_part(relId)
            part_name = '' if image_part is None else image_part.name
            cached_bin_data = dictionaryextension.get_value_or_null(
                self._DocxDocumentReaderBase__image_bytes_by_part_name, part_name)
            if cached_bin_data is None:
                cached_bin_data, _content_type = self.get_bin_data(image_part)
                self._DocxDocumentReaderBase__image_bytes_by_part_name[part_name] = cached_bin_data
            return cached_bin_data

        from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase

        image_part = relId
        content_type = ''
        if DocxDocumentReaderBase.is_valid_image_part(image_part):
            if self.load_options.convert_metafiles_to_png and imageutil.is_metafile(
                    fileformatcore.from_ext(image_part.extension)):
                image_size_core = imageutil.get_metafile_size(
                    compresseddata.get_stream(image_part.stream))
                resolution = SizeF(image_size_core.horizontal_resolution,
                                   image_size_core.vertical_resolution)
                content_type = opccontenttype.ImagePng
                image_part.stream.seek(0)
                with compresseddata.get_stream(image_part.stream) as image_part_stream:
                    bin_data = bitmaputilpal.convert_metafile_to_bitmap_using_gdi_plus(
                        image_part_stream, resolution, False, None)
            else:
                content_type = image_part.content_type
                image_part.stream.seek(0)
                if content_type == docxcontenttype.ImagePictCompressed:
                    bin_data = vmlutil.unpack_pict_image(
                        streamutil.copy_stream_to_byte_array(image_part.stream))
                elif imageutil.is_standard_metafile(image_part.stream):
                    # WORDSNET-6777: some wmf pictures need a placeable header.
                    image_part.stream.seek(0)
                    metafile_size = imageutil.get_metafile_size(image_part.stream)
                    image_part.stream.seek(0)
                    bin_data = imageutil.prepend_wmf_placeable_header(
                        image_part.stream, metafile_size)
                else:
                    bin_data = streamutil.copy_stream_to_byte_array(image_part.stream)
        else:
            # WORDSNET-8253: rels with Target="NULL" load NoImage.
            bin_data = imageutil.get_no_image_bytes()

        return (self.get_non_duplicated_bytes(bin_data), content_type)

    def get_detached_bin_data(self, relId: str) -> list[int]:
        bin_part = self.get_relationship_target_part(relId)
        return None if bin_part is None else streamutil.copy_stream_to_byte_array(bin_part.stream)

    def get_footnote_by_id(self, footnoteType: FootnoteType, id: int) -> Footnote:
        return self._DocxDocumentReaderBase__footnotes_reader.get_footnote_by_id(footnoteType, id)

    @overload
    def is_valid_image_part(self, relId: str, /) -> bool: ...
    @overload
    def is_valid_image_part(imagePart: OpcPackagePart, /) -> bool: ...
    def is_valid_image_part(self, relId: str | OpcPackagePart = ..., /) -> bool:
        from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase

        if isinstance(self, DocxDocumentReaderBase):
            return DocxDocumentReaderBase.is_valid_image_part(
                self.get_relationship_target_part(relId))

        image_part = self
        if image_part is None:
            return False

        # andrnosk: WORDSNET-10229 Consider XML OpcPackagePart as invalid image part.
        if image_part.content_type == opccontenttype.Xml or image_part.extension == 'xml':
            return False

        # Word preserves octet streams even if they are zero sized for unknown reason.
        if image_part.content_type == docxcontenttype.OctetStream:
            return True

        # For image content types zero size seems to be invalid.
        if streams.length(image_part.stream) == 0:
            return False

        return True

    def read(self) -> None:
        from aspose.words_foss.rw.docx.reader import docxcommentsexreader as _unused_comments_ex  # noqa: F401
        from aspose.words_foss.rw.docx.reader import docxcommentsextensiblereader
        from aspose.words_foss.rw.docx.reader import docxcommentsidsreader
        from aspose.words_foss.rw.docx.reader import docxfonttablereader
        from aspose.words_foss.rw.docx.reader import docxpeoplereader
        from aspose.words_foss.rw.docx.reader import docxwebsettingsreader
        from aspose.words_foss.rw.docx.reader.docxfootnotesreader import DocxFootnotesReader

        docxfonttablereader.read(self)
        docxsettingsreader.read(self)
        docxwebsettingsreader.read(self)
        self._DocxDocumentReaderBase__styles_reader.read(self)
        self._DocxDocumentReaderBase__numbering_reader.read(self)
        docxpeoplereader.read(self)
        _unused_comments_ex.read(self)
        docxcommentsidsreader.read(self)
        docxcommentsextensiblereader.read(self)
        docxcommentsreader.read(self)
        self._DocxDocumentReaderBase__footnotes_reader = DocxFootnotesReader(self)

        self.do_read()

        for style in self.document.styles:
            formatrevisionutil.convert_to_positive_difference(style)

        self.update_comment_tree()
        self.update_z_orders()
        self.resolve_duplicate_shape_ids()
        self.update_textbox_next_shape_ids()
        self.update_dml_next_shape_ids()
        self.resolve_doc_pr_styles()

        self.insert_alt_chunks()
        self.document.lists.fix_up_lists_with_circular_references()
        self.ensure_style_points_to_existing_list()
        self.ensure_used_lists_exist()
        self.update_tables_with_missed_table_grid()
        self.update_connectors()
        self.document.lists.clear_list_style_references_levels()

        self.resolve_toggle_issues()

    def update_tables_with_missed_table_grid(self) -> None:
        for table in self.TablesWithMissedTableGrid:
            table.update_layout()