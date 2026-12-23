from __future__ import annotations
from aspose.words_foss.model.document.document import Document
from dotnet.exceptions import Exception
from aspose.words_foss.model.drawing.relativehorizontalposition import RelativeHorizontalPosition
from aspose.words_foss.model.drawing.relativeverticalposition import RelativeVerticalPosition
from aspose.words_foss.model.drawing.shape import Shape
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml import dmlextensionuri
    from aspose.words_foss.model.drawing.core import imagedatautil
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.words_foss.model.warnings import warningutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.base.fileformat import FileFormat
    from aspose.foundation.collections.auto.stringtoobjdictionary import StringToObjDictionary
    from aspose.foundation.common import systempal
    from aspose.foundation.skia.images.pal.bitmappal import BitmapPal
    from aspose.words_foss.model.drawing.core.dml.fills.dmlblipfill import DmlBlipFill
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlcnvprpicture import DmlCnvPrPicture
    from aspose.words_foss.model.drawing.core.dml.dmlextension import DmlExtension
    from aspose.words_foss.model.drawing.core.dml.readers.dmlgeometryreader import DmlGeometryReader
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlnvdrawingproperties import DmlNvDrawingProperties
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlnvprpicture import DmlNvPrPicture
    from aspose.words_foss.model.drawing.core.dml.dmlpicture import DmlPicture
    from aspose.words_foss.model.drawing.core.dml.dmlwebvideoproperties import DmlWebVideoProperties
    from aspose.words_foss.model.document.documentbuilder import DocumentBuilder
    from dotnet.encoding import MemoryStream
    from dotnet.xml import Uri
    from aspose.words_foss.model.settings.mswordversion import MsWordVersion
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo
    from aspose.words_foss.model.drawing.shapemarkuplanguage import ShapeMarkupLanguage
    from aspose.words_foss.model.drawing.shapetype import ShapeType
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
    from aspose.words_foss.model.drawing.wraptype import WrapType
else:
    dmlextensionuri = _lazy_import(globals(), 'dmlextensionuri', 'aspose.words_foss.model.drawing.core.dml', 'dmlextensionuri')
    imagedatautil = _lazy_import(globals(), 'imagedatautil', 'aspose.words_foss.model.drawing.core', 'imagedatautil')
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    warningutil = _lazy_import(globals(), 'warningutil', 'aspose.words_foss.model.warnings', 'warningutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    FileFormat = _lazy_import(globals(), 'FileFormat', 'aspose.foundation.base.fileformat', 'FileFormat')
    StringToObjDictionary = _lazy_import(globals(), 'StringToObjDictionary', 'aspose.foundation.collections.auto.stringtoobjdictionary', 'StringToObjDictionary')
    systempal = _lazy_import(globals(), 'systempal', 'aspose.foundation.common', 'systempal')
    BitmapPal = _lazy_import(globals(), 'BitmapPal', 'aspose.foundation.skia.images.pal.bitmappal', 'BitmapPal')
    DmlBlipFill = _lazy_import(globals(), 'DmlBlipFill', 'aspose.words_foss.model.drawing.core.dml.fills.dmlblipfill', 'DmlBlipFill')
    DmlCnvPrPicture = _lazy_import(globals(), 'DmlCnvPrPicture', 'aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlcnvprpicture', 'DmlCnvPrPicture')
    DmlExtension = _lazy_import(globals(), 'DmlExtension', 'aspose.words_foss.model.drawing.core.dml.dmlextension', 'DmlExtension')
    DmlGeometryReader = _lazy_import(globals(), 'DmlGeometryReader', 'aspose.words_foss.model.drawing.core.dml.readers.dmlgeometryreader', 'DmlGeometryReader')
    DmlNvDrawingProperties = _lazy_import(globals(), 'DmlNvDrawingProperties', 'aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlnvdrawingproperties', 'DmlNvDrawingProperties')
    DmlNvPrPicture = _lazy_import(globals(), 'DmlNvPrPicture', 'aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlnvprpicture', 'DmlNvPrPicture')
    DmlPicture = _lazy_import(globals(), 'DmlPicture', 'aspose.words_foss.model.drawing.core.dml.dmlpicture', 'DmlPicture')
    DmlWebVideoProperties = _lazy_import(globals(), 'DmlWebVideoProperties', 'aspose.words_foss.model.drawing.core.dml.dmlwebvideoproperties', 'DmlWebVideoProperties')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    Uri = _lazy_import(globals(), 'Uri', 'dotnet.xml', 'Uri')
    MsWordVersion = _lazy_import(globals(), 'MsWordVersion', 'aspose.words_foss.model.settings.mswordversion', 'MsWordVersion')
    NrxXmlReader = _lazy_import(globals(), 'NrxXmlReader', 'aspose.words_foss.model.nrx.nrxxmlreader', 'NrxXmlReader')
    OoxmlComplianceInfo = _lazy_import(globals(), 'OoxmlComplianceInfo', 'aspose.words_foss.model.document.ooxmlcomplianceinfo', 'OoxmlComplianceInfo')
    ShapeMarkupLanguage = _lazy_import(globals(), 'ShapeMarkupLanguage', 'aspose.words_foss.model.drawing.shapemarkuplanguage', 'ShapeMarkupLanguage')
    ShapeType = _lazy_import(globals(), 'ShapeType', 'aspose.words_foss.model.drawing.shapetype', 'ShapeType')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')


class VideoInserter:
    __player_width: float = 640.0
    __player_height: float = 390.0
    __format_request: str = "?url={0}&format=xml&maxwidth={1}&maxheight={2}"
    __warning_message: str = (
    'Video from {0} can not be embedded. Please contact us through the Aspose.Words support forum: '
    'https://www.aspose.com/community/forums/default.aspx.'
)
    __supported_video_hosts: StringToObjDictionary[str]

    def __init__(self, documentBuilder: DocumentBuilder) -> None:
        self.__document_builder: DocumentBuilder = documentBuilder

    @staticmethod
    def create_dml_picture(videoEmbedCode: str, thumbnailImageBytes: list[int], shapeId: int) -> DmlPicture:
        # MSW inserts video as Dml picture with special extension.
        dml_picture = DmlPicture()
        dml_picture.geometry = DmlGeometryReader.get_preset_geometry("rect")

        blip_fill = DmlBlipFill()
        blip_fill.blip.extensions = StringToObjDictionary()

        # Create video extension.
        extension = DmlExtension(dmlextensionuri.VideoPr, None)
        extension.web_video_pr = DmlWebVideoProperties(
            videoEmbedCode, VideoInserter.__player_width, VideoInserter.__player_height)
        blip_fill.blip.extensions.add(dmlextensionuri.VideoPr, extension)

        if thumbnailImageBytes is None:
            thumbnailImageBytes = VideoInserter.create_empty_thumbnail_image()

        # Set thumbnail image.
        blip_fill.blip.embed_image = thumbnailImageBytes

        dml_picture.blip_fill = blip_fill

        # Dml shape requires NvDrawingProperties.Id.
        nv_pr_picture = DmlNvPrPicture()
        nv_pr_picture.nv_drawing_properties = DmlNvDrawingProperties(shapeId, "")
        nv_pr_picture.c_nv_properties = DmlCnvPrPicture()
        dml_picture.non_visual_pr = nv_pr_picture

        return dml_picture

    @staticmethod
    def create_empty_thumbnail_image() -> list[int]:
        # Mimic MSW behavior and create black bitmap 10x10.
        with BitmapPal(10, 10) as no_thumbnail_img:
            # F0SS

            with MemoryStream() as ms:
                no_thumbnail_img.save(ms, FileFormat.Png)
                thumbnail_image_bytes = ms.to_array()

        return thumbnail_image_bytes

    @property
    def document(self) -> Document:
        return self.__document_builder.document

    @staticmethod
    def init_supported_video_hosts() -> StringToObjDictionary[str]:
        # Use "https" to avoid exception "The remote server returned an error: (403) Forbidden." from Youtube
        VideoInserter.__supported_video_hosts = StringToObjDictionary()
        VideoInserter.__supported_video_hosts.add("youtube.com", "https://www.youtube.com/oembed")
        VideoInserter.__supported_video_hosts.add("www.youtube.com", "https://www.youtube.com/oembed")
        VideoInserter.__supported_video_hosts.add("youtu.be", "https://www.youtube.com/oembed")
        VideoInserter.__supported_video_hosts.add("vimeo.com", "https://vimeo.com/api/oembed.xml")

        return VideoInserter.__supported_video_hosts

    def insert_from_url(self, videoUrl: str, horzPos: RelativeHorizontalPosition, left: float, vertPos: RelativeVerticalPosition, top: float, width: float, height: float, wrapType: WrapType) -> Shape:
        # Vimeo and YouTube support discovery of the oEmbed URL (http://oembed.com/). Each page that has a video will have
        # two link tags with types application/json+oembed and application/xml+oembed containing the URLs for
        # JSON and XML oEmbed responses. This response will be used to get embedHtml and thumbnailUrl.
        # Please follow this link to get more information https://developer.vimeo.com/apis/oembed

        o_embed_api_endpoint = ""
        thumbnail_url = ""
        embed_html = ""
        img_bytes = None

        # Get the domain name.
        url = Uri(videoUrl)
        domain_name = url.host

        # Get oEmbed Api endpoint by the domain name.
        if VideoInserter.__supported_video_hosts.contains_key(domain_name):
            o_embed_api_endpoint = VideoInserter.__supported_video_hosts[domain_name]

        if stringutil.has_chars(o_embed_api_endpoint):
            video_stream = None
            try:
                # Load oEmbed response stream.
                # The size constants are whole numbers, which C# prints without a decimal part.
                href = (o_embed_api_endpoint + self.__format_request).format(
                    videoUrl, int(self.__player_width), int(self.__player_height))
                video_stream = systempal.open_stream_from_href(href)
            except Exception as ex:
                warningutil.warn(self.document.warning_callback, WarningType.UnexpectedContent,
                                     WarningSource.Unknown, ex.message)

            if video_stream is not None:
                xml_reader = NrxXmlReader(video_stream)

                while xml_reader.read_child("oembed"):
                    local_name = xml_reader.local_name
                    if local_name == "html":
                        embed_html = xml_reader.read_string()
                    elif local_name == "thumbnail_url":
                        thumbnail_url = xml_reader.read_string()
                    else:
                        # Other tags are not required, ignore.
                        xml_reader.ignore_element()
                video_stream.close()
        else:
            warningutil.warn(self.document.warning_callback, WarningType.UnexpectedContent,
                                 WarningSource.Unknown, self.__warning_message.format(domain_name))

        if stringutil.has_chars(thumbnail_url):
            img_bytes = imagedatautil.load_image_bytes(thumbnail_url, self.document)

        return self.insert_from_video_embed_code(videoUrl, embed_html, img_bytes, horzPos, left, vertPos,
                                                 top, width, height, wrapType)

    def insert_from_video_embed_code(self, videoUrl: str, videoEmbedCode: str, thumbnailImageBytes: list[int], horzPos: RelativeHorizontalPosition, left: float, vertPos: RelativeVerticalPosition, top: float, width: float, height: float, wrapType: WrapType) -> Shape:
        # Document have to be optimized for MS Word 2013 to show video.
        self.document.compatibility_options.optimize_for(MsWordVersion.Word2013)

        # Mark the document as has drawing extensions because there is wp15:webVideoPr.
        OoxmlComplianceInfo.mark_as_has_drawing_extensions(self.document)

        # Create Dml shape.
        shape = Shape(self.document, ShapeMarkupLanguage.Dml)

        shape.run_pr = self.__document_builder.get_run_pr_copy()
        shape.relative_horizontal_position = horzPos
        shape.relative_vertical_position = vertPos
        shape.left = left
        shape.top = top
        shape.wrap_type = wrapType

        shape.set_shape_type(ShapeType.Image)

        # Set clickable shape hyperlink address.
        shape.set_shape_attr_internal(shapeattr.HyperlinkAddress, videoUrl)

        shape.dml_node = self.create_dml_picture(videoEmbedCode, thumbnailImageBytes,
                                                 self.document.get_next_shape_id())

        # We have to set size after DmlNode was set.
        shape.set_size_safe(width, height)

        # We presume we are inserting a top level shape, it has to be inserted into the tree
        # for the shape size validation below to work properly.
        self.__document_builder.insert_node(shape)

        return shape

    @classmethod
    def _static_init(cls) -> None:
        cls.__supported_video_hosts = cls.init_supported_video_hosts()


VideoInserter._static_init()