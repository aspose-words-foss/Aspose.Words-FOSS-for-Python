from __future__ import annotations
from typing import overload

from aspose.words_foss.model.nrx.docxnamespace import DocxNamespace
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import enumutilpal
    from aspose.words_foss.model.nrx import nrxnamespaces
else:
    enumutilpal = _lazy_import(globals(), 'enumutilpal', 'aspose.foundation.base', 'enumutilpal')
    nrxnamespaces = _lazy_import(globals(), 'nrxnamespaces', 'aspose.words_foss.model.nrx', 'nrxnamespaces')


class DocxNamespaces:
    __xmlns_2010: list[str] = []
    __xmlns_2016: list[str] = []
    __well_known_namespaces: list[str] = []
    __docx_namespaces_strict: list[str] = []
    __docx_namespaces_transitional: list[str] = []

    @classmethod
    def _static_init(cls) -> None:
        docx_namespace_count = enumutilpal.get_effective_array_length(DocxNamespace, 41)

        cls.__docx_namespaces_strict = [None] * docx_namespace_count
        cls.init_docx_namespaces_strict()

        cls.__docx_namespaces_transitional = [None] * docx_namespace_count
        cls.init_docx_namespaces_transitional()

        # Populate gXmlns2010 array list with Word 2010 namespaces, which we are using to check
        # whether Choice can be matched upon reading AlternateContent.
        cls.__xmlns_2010.append(cls.get_namespace(DocxNamespace.WordprocessingCanvas, False))
        cls.__xmlns_2010.append(cls.get_namespace(DocxNamespace.DrawingMLIso29500, False))
        cls.__xmlns_2010.append(cls.get_namespace(DocxNamespace.W14Markup, False))
        cls.__xmlns_2010.append(cls.get_namespace(DocxNamespace.WordprocessingGroup, False))
        cls.__xmlns_2010.append(cls.get_namespace(DocxNamespace.WordprocessingInk, False))
        cls.__xmlns_2010.append(cls.get_namespace(DocxNamespace.WordrocessingShape, False))
        cls.__xmlns_2010.append(cls.get_namespace(DocxNamespace.MarkupCompatibility, False))

        # The gXmlns2016 list contains Word 2016 namespaces and is used to check
        # whether Choice can be matched upon reading AlternateContent.
        cls.__xmlns_2016.append(cls.get_namespace(DocxNamespace.DrawingMLChartEx, False))
        cls.__xmlns_2016.append(cls.get_namespace(DocxNamespace.DrawingMLChartEx1, False))
        cls.__xmlns_2016.append(cls.get_namespace(DocxNamespace.DrawingMLChartEx2, False))
        cls.__xmlns_2016.append(cls.get_namespace(DocxNamespace.DrawingMLChartEx3, False))
        cls.__xmlns_2016.append(cls.get_namespace(DocxNamespace.DrawingMLChartEx4, False))
        cls.__xmlns_2016.append(cls.get_namespace(DocxNamespace.DrawingMLChartEx5, False))

        cls.__well_known_namespaces.append(nrxnamespaces.Vml)
        cls.__well_known_namespaces.append(nrxnamespaces.Office)
        cls.__well_known_namespaces.append(nrxnamespaces.Word)
        cls.__well_known_namespaces.append(nrxnamespaces.Math)

    def __init__(self, isStrict: bool) -> None:
        self.__is_strict: bool = isStrict

    @property
    def active_x(self) -> str:
        return self.get_namespace(DocxNamespace.ActiveX)

    @property
    def chart_ex(self) -> str:
        return self.get_namespace(DocxNamespace.DrawingMLChartEx)

    @property
    def chart_ex_1(self) -> str:
        return self.get_namespace(DocxNamespace.DrawingMLChartEx1)

    @property
    def chart_ex_2(self) -> str:
        return self.get_namespace(DocxNamespace.DrawingMLChartEx2)

    @property
    def chart_ex_3(self) -> str:
        return self.get_namespace(DocxNamespace.DrawingMLChartEx3)

    @property
    def chart_ex_4(self) -> str:
        return self.get_namespace(DocxNamespace.DrawingMLChartEx4)

    @property
    def chart_ex_5(self) -> str:
        return self.get_namespace(DocxNamespace.DrawingMLChartEx5)

    @property
    def comment_reaction(self) -> str:
        return self.get_namespace(DocxNamespace.CommentReaction)

    @property
    def custom_xml(self) -> str:
        return self.get_namespace(DocxNamespace.CustomXml)

    @property
    def digital_signature(self) -> str:
        return self.get_namespace(DocxNamespace.DigitalSignature)

    @property
    def drawing_ml(self) -> str:
        return self.get_namespace(DocxNamespace.DrawingML)

    @property
    def drawing_ml_chart(self) -> str:
        return self.get_namespace(DocxNamespace.DrawingMLChart)

    @property
    def drawing_ml_diagram(self) -> str:
        return self.get_namespace(DocxNamespace.DrawingMLDiagram)

    @property
    def drawing_ml_iso_29500(self) -> str:
        return self.get_namespace(DocxNamespace.DrawingMLIso29500)

    @property
    def drawing_ml_locked_canvas(self) -> str:
        return self.get_namespace(DocxNamespace.DrawingMLLockedCanvas)

    @property
    def drawing_ml_main(self) -> str:
        return self.get_namespace(DocxNamespace.DrawingMLMain)

    @property
    def drawing_ml_picture(self) -> str:
        return self.get_namespace(DocxNamespace.DrawingMLPicture)

    @overload
    def get_namespace(self, docxNamespace: DocxNamespace, /) -> str: ...
    @overload
    def get_namespace(docxNamespace: DocxNamespace, isStrict: bool, /) -> str: ...
    def get_namespace(self, docxNamespace: DocxNamespace, isStrict: bool = ..., /) -> str:
        if isinstance(self, DocxNamespaces):
            # Instance call: x.get_namespace(docxNamespace[, isStrict]).
            if isStrict is ...:
                isStrict = self.__is_strict
        else:
            # Static call: DocxNamespaces.get_namespace(docxNamespace, isStrict).
            docxNamespace, isStrict = self, docxNamespace
        docx_namespaces = (
            DocxNamespaces.__docx_namespaces_strict
            if isStrict
            else DocxNamespaces.__docx_namespaces_transitional
        )
        return docx_namespaces[int(docxNamespace)]

    @staticmethod
    def init_docx_namespaces_strict() -> None:
        # From package.
        strict = DocxNamespaces.__docx_namespaces_strict
        strict[DocxNamespace.Relationships] = "http://purl.oclc.org/ooxml/officeDocument/relationships"
        strict[DocxNamespace.Main] = "http://purl.oclc.org/ooxml/wordprocessingml/main"
        strict[DocxNamespace.WmlBeta] = "http://schemas.microsoft.com/office/word/2006/wordml"
        strict[DocxNamespace.SchemaLibrary] = "http://schemas.openxmlformats.org/schemaLibrary/2006/main"  # Is the same for strict.
        strict[DocxNamespace.CustomXml] = "http://purl.oclc.org/ooxml/officeDocument/customXml"
        strict[DocxNamespace.DrawingML] = "http://purl.oclc.org/ooxml/drawingml/wordprocessingDrawing"
        strict[DocxNamespace.DrawingMLMain] = "http://purl.oclc.org/ooxml/drawingml/main"
        strict[DocxNamespace.DrawingMLPicture] = "http://purl.oclc.org/ooxml/drawingml/picture"
        strict[DocxNamespace.DrawingMLDiagram] = "http://purl.oclc.org/ooxml/drawingml/diagram"
        strict[DocxNamespace.DrawingMLChart] = "http://purl.oclc.org/ooxml/drawingml/chart"
        strict[DocxNamespace.DrawingMLLockedCanvas] = "http://purl.oclc.org/ooxml/drawingml/lockedCanvas"
        strict[DocxNamespace.ActiveX] = "http://schemas.microsoft.com/office/2006/activeX"
        strict[DocxNamespace.DigitalSignature] = "http://schemas.openxmlformats.org/package/2006/digital-signature"  # Is the same for strict.
        strict[DocxNamespace.MicrosoftDigitalSignature] = "http://schemas.microsoft.com/office/2006/digsig"  # Is the same for strict.
        strict[DocxNamespace.DrawingMLChartDrawing] = "http://purl.oclc.org/ooxml/drawingml/chartDrawing"
        strict[DocxNamespace.Math] = "http://purl.oclc.org/ooxml/officeDocument/math"

        # Word 2010 additional namespaces.
        strict[DocxNamespace.MarkupCompatibility] = "http://schemas.openxmlformats.org/markup-compatibility/2006"
        strict[DocxNamespace.WordprocessingCanvas] = "http://schemas.microsoft.com/office/word/2010/wordprocessingCanvas"
        strict[DocxNamespace.DrawingMLIso29500] = "http://schemas.microsoft.com/office/word/2010/wordprocessingDrawing"
        strict[DocxNamespace.WordprocessingGroup] = "http://schemas.microsoft.com/office/word/2010/wordprocessingGroup"
        strict[DocxNamespace.WordprocessingInk] = "http://schemas.microsoft.com/office/word/2010/wordprocessingInk"
        strict[DocxNamespace.WordrocessingShape] = "http://schemas.microsoft.com/office/word/2010/wordprocessingShape"
        strict[DocxNamespace.W14Markup] = "http://schemas.microsoft.com/office/word/2010/wordml"
        strict[DocxNamespace.DrawingMLDiagram2008] = "http://schemas.microsoft.com/office/drawing/2008/diagram"

        # Word 2012
        strict[DocxNamespace.W15Markup] = "http://schemas.microsoft.com/office/word/2012/wordml"
        strict[DocxNamespace.DrawingMLChart2007] = "http://schemas.microsoft.com/office/drawing/2007/8/2/chart"
        strict[DocxNamespace.DrawingMLChartColorStyle] = "http://schemas.microsoft.com/office/2011/relationships/chartColorStyle"
        strict[DocxNamespace.DrawingMLChartStyle] = "http://schemas.microsoft.com/office/2011/relationships/chartStyle"

        # Word 2016
        strict[DocxNamespace.DrawingMLChartEx] = "http://schemas.microsoft.com/office/drawing/2014/chartex"
        strict[DocxNamespace.DrawingMLChartEx1] = "http://schemas.microsoft.com/office/drawing/2015/9/8/chartex"
        strict[DocxNamespace.DrawingMLChartEx2] = "http://schemas.microsoft.com/office/drawing/2015/10/21/chartex"
        strict[DocxNamespace.DrawingMLChartEx3] = "http://schemas.microsoft.com/office/drawing/2016/5/9/chartex"
        strict[DocxNamespace.DrawingMLChartEx4] = "http://schemas.microsoft.com/office/drawing/2016/5/10/chartex"
        strict[DocxNamespace.DrawingMLChartEx5] = "http://schemas.microsoft.com/office/drawing/2016/5/11/chartex"
        strict[DocxNamespace.W16Symex] = "http://schemas.microsoft.com/office/word/2015/wordml/symex"
        strict[DocxNamespace.W16Cid] = "http://schemas.microsoft.com/office/word/2016/wordml/cid"
        strict[DocxNamespace.W16Markup] = "http://schemas.microsoft.com/office/word/2018/wordml"
        strict[DocxNamespace.W16Cex] = "http://schemas.microsoft.com/office/word/2018/wordml/cex"
        strict[DocxNamespace.W16Sdtdh] = "http://schemas.microsoft.com/office/word/2020/wordml/sdtdatahash"
        strict[DocxNamespace.Chart16Ac] = "http://schemas.microsoft.com/office/drawing/2014/chart/ac"
        strict[DocxNamespace.CommentReaction] = "http://schemas.microsoft.com/office/comments/2020/reactions"

    @staticmethod
    def init_docx_namespaces_transitional() -> None:
        # From package.
        transitional = DocxNamespaces.__docx_namespaces_transitional
        transitional[DocxNamespace.Relationships] = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
        transitional[DocxNamespace.Main] = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
        transitional[DocxNamespace.WmlBeta] = "http://schemas.microsoft.com/office/word/2006/wordml"
        transitional[DocxNamespace.SchemaLibrary] = "http://schemas.openxmlformats.org/schemaLibrary/2006/main"
        transitional[DocxNamespace.CustomXml] = "http://schemas.openxmlformats.org/officeDocument/2006/customXml"
        transitional[DocxNamespace.DrawingML] = "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
        transitional[DocxNamespace.DrawingMLMain] = "http://schemas.openxmlformats.org/drawingml/2006/main"
        transitional[DocxNamespace.DrawingMLPicture] = "http://schemas.openxmlformats.org/drawingml/2006/picture"
        transitional[DocxNamespace.DrawingMLDiagram] = "http://schemas.openxmlformats.org/drawingml/2006/diagram"
        transitional[DocxNamespace.DrawingMLChart] = "http://schemas.openxmlformats.org/drawingml/2006/chart"
        transitional[DocxNamespace.DrawingMLLockedCanvas] = "http://schemas.openxmlformats.org/drawingml/2006/lockedCanvas"
        transitional[DocxNamespace.ActiveX] = "http://schemas.microsoft.com/office/2006/activeX"
        transitional[DocxNamespace.DigitalSignature] = "http://schemas.openxmlformats.org/package/2006/digital-signature"
        transitional[DocxNamespace.MicrosoftDigitalSignature] = "http://schemas.microsoft.com/office/2006/digsig"
        transitional[DocxNamespace.DrawingMLChartDrawing] = "http://schemas.openxmlformats.org/drawingml/2006/chartDrawing"
        transitional[DocxNamespace.Math] = nrxnamespaces.Math

        # Word 2010 additional namespaces.
        transitional[DocxNamespace.MarkupCompatibility] = "http://schemas.openxmlformats.org/markup-compatibility/2006"
        transitional[DocxNamespace.WordprocessingCanvas] = "http://schemas.microsoft.com/office/word/2010/wordprocessingCanvas"
        transitional[DocxNamespace.DrawingMLIso29500] = "http://schemas.microsoft.com/office/word/2010/wordprocessingDrawing"
        transitional[DocxNamespace.WordprocessingGroup] = "http://schemas.microsoft.com/office/word/2010/wordprocessingGroup"
        transitional[DocxNamespace.WordprocessingInk] = "http://schemas.microsoft.com/office/word/2010/wordprocessingInk"
        transitional[DocxNamespace.WordrocessingShape] = "http://schemas.microsoft.com/office/word/2010/wordprocessingShape"
        transitional[DocxNamespace.W14Markup] = "http://schemas.microsoft.com/office/word/2010/wordml"
        transitional[DocxNamespace.DrawingMLDiagram2008] = "http://schemas.microsoft.com/office/drawing/2008/diagram"

        # Word 2012
        transitional[DocxNamespace.W15Markup] = "http://schemas.microsoft.com/office/word/2012/wordml"
        transitional[DocxNamespace.DrawingMLChart2007] = "http://schemas.microsoft.com/office/drawing/2007/8/2/chart"
        transitional[DocxNamespace.DrawingMLChartColorStyle] = "http://schemas.microsoft.com/office/2011/relationships/chartColorStyle"
        transitional[DocxNamespace.DrawingMLChartStyle] = "http://schemas.microsoft.com/office/2011/relationships/chartStyle"

        # Word 2016
        transitional[DocxNamespace.DrawingMLChartEx] = "http://schemas.microsoft.com/office/drawing/2014/chartex"
        transitional[DocxNamespace.DrawingMLChartEx1] = "http://schemas.microsoft.com/office/drawing/2015/9/8/chartex"
        transitional[DocxNamespace.DrawingMLChartEx2] = "http://schemas.microsoft.com/office/drawing/2015/10/21/chartex"
        transitional[DocxNamespace.DrawingMLChartEx3] = "http://schemas.microsoft.com/office/drawing/2016/5/9/chartex"
        transitional[DocxNamespace.DrawingMLChartEx4] = "http://schemas.microsoft.com/office/drawing/2016/5/10/chartex"
        transitional[DocxNamespace.DrawingMLChartEx5] = "http://schemas.microsoft.com/office/drawing/2016/5/11/chartex"
        transitional[DocxNamespace.W16Symex] = "http://schemas.microsoft.com/office/word/2015/wordml/symex"
        transitional[DocxNamespace.W16Cid] = "http://schemas.microsoft.com/office/word/2016/wordml/cid"
        transitional[DocxNamespace.W16Markup] = "http://schemas.microsoft.com/office/word/2018/wordml"
        transitional[DocxNamespace.W16Cex] = "http://schemas.microsoft.com/office/word/2018/wordml/cex"
        transitional[DocxNamespace.W16Sdtdh] = "http://schemas.microsoft.com/office/word/2020/wordml/sdtdatahash"
        transitional[DocxNamespace.Chart16Ac] = "http://schemas.microsoft.com/office/drawing/2014/chart/ac"
        transitional[DocxNamespace.CommentReaction] = "http://schemas.microsoft.com/office/comments/2020/reactions"

    @staticmethod
    def is_well_known_namespace(nameSpace: str) -> bool:
        return nameSpace in DocxNamespaces.__well_known_namespaces

    @staticmethod
    def is_word_2010_namespace(nameSpace: str) -> bool:
        return nameSpace in DocxNamespaces.__xmlns_2010

    @staticmethod
    def is_word_2016_namespace(nameSpace: str) -> bool:
        return nameSpace in DocxNamespaces.__xmlns_2016

    @property
    def main(self) -> str:
        return self.get_namespace(DocxNamespace.Main)

    @property
    def markup_compatibility(self) -> str:
        return self.get_namespace(DocxNamespace.MarkupCompatibility)

    @property
    def math(self) -> str:
        return self.get_namespace(DocxNamespace.Math)

    @property
    def microsoft_digital_signature(self) -> str:
        return self.get_namespace(DocxNamespace.MicrosoftDigitalSignature)

    @property
    def relationships(self) -> str:
        return self.get_namespace(DocxNamespace.Relationships)

    @property
    def schema_library(self) -> str:
        return self.get_namespace(DocxNamespace.SchemaLibrary)

    @staticmethod
    def to_iso_strict(namespaceUrl: str) -> str:
        transitional = DocxNamespaces.__docx_namespaces_transitional
        strict = DocxNamespaces.__docx_namespaces_strict
        for i in range(len(transitional)):
            if transitional[i] == namespaceUrl:
                return strict[i]
        return namespaceUrl

    @staticmethod
    def to_iso_transitional(namespaceUrl: str) -> str:
        strict = DocxNamespaces.__docx_namespaces_strict
        transitional = DocxNamespaces.__docx_namespaces_transitional
        for i in range(len(strict)):
            if strict[i] == namespaceUrl:
                return transitional[i]
        return namespaceUrl

    @property
    def w_14_markup(self) -> str:
        return self.get_namespace(DocxNamespace.W14Markup)

    @property
    def w_15_markup(self) -> str:
        return self.get_namespace(DocxNamespace.W15Markup)

    @property
    def w_16_cex(self) -> str:
        return self.get_namespace(DocxNamespace.W16Cex)

    @property
    def w_16_cid(self) -> str:
        return self.get_namespace(DocxNamespace.W16Cid)

    @property
    def w_16_markup(self) -> str:
        return self.get_namespace(DocxNamespace.W16Markup)

    @property
    def w_16_sdtdh(self) -> str:
        return self.get_namespace(DocxNamespace.W16Sdtdh)

    @property
    def w_16_symex(self) -> str:
        return self.get_namespace(DocxNamespace.W16Symex)

    @property
    def wml_beta(self) -> str:
        return self.get_namespace(DocxNamespace.WmlBeta)

    @property
    def wordprocessing_canvas(self) -> str:
        return self.get_namespace(DocxNamespace.WordprocessingCanvas)

    @property
    def wordprocessing_group(self) -> str:
        return self.get_namespace(DocxNamespace.WordprocessingGroup)

    @property
    def wordprocessing_ink(self) -> str:
        return self.get_namespace(DocxNamespace.WordprocessingInk)

    @property
    def wordrocessing_shape(self) -> str:
        return self.get_namespace(DocxNamespace.WordrocessingShape)


DocxNamespaces._static_init()