from __future__ import annotations
from aspose.words_foss.model.document.document import Document
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.values import cssvalue
    from aspose.words_foss.rw.html.css.rules.values import cssvaluetype
    from aspose.words_foss.model.drawing.core import filltypecore
    from aspose.words_foss.rw.htmlcommon import htmlimageutil
    from aspose.words_foss.model.drawing import shape
    from aspose.words_foss.model.drawing import shapetype
    from aspose.words_foss.rw.html.css.rules.cssdeclaration import CssDeclaration
else:
    cssvalue = _lazy_import(globals(), 'cssvalue', 'aspose.words_foss.rw.html.css.rules.values', 'cssvalue')
    cssvaluetype = _lazy_import(globals(), 'cssvaluetype', 'aspose.words_foss.rw.html.css.rules.values', 'cssvaluetype')
    filltypecore = _lazy_import(globals(), 'filltypecore', 'aspose.words_foss.model.drawing.core', 'filltypecore')
    htmlimageutil = _lazy_import(globals(), 'htmlimageutil', 'aspose.words_foss.rw.htmlcommon', 'htmlimageutil')
    shape = _lazy_import(globals(), 'shape', 'aspose.words_foss.model.drawing', 'shape')
    shapetype = _lazy_import(globals(), 'shapetype', 'aspose.words_foss.model.drawing', 'shapetype')


class DocumentFormatter_partial_part_2:
    @staticmethod
    def apply_background_image(document: Document, backgroundImageBytes: list[int], backgroundImageDeclaration: CssDeclaration) -> None:
        if backgroundImageDeclaration is None:
            return


        background_image_value = backgroundImageDeclaration.value.first_value
        if background_image_value.value_type == cssvaluetype.CssValueType.Uri:
            # WORDSNET-24088 Some image formats are not fully supported by the document model in all scenarios.
            # As a workaround, such image formats are converted to PNG upon loading.
            backgroundImageBytes = htmlimageutil.get_supported_image_bytes(backgroundImageBytes)
            if backgroundImageBytes is not None:
                if document.background_shape is None:
                    document.background_shape = shape.Shape(document, shapetype.ShapeType.Rectangle)

                document.background_shape.fill_core.set_image_bytes(backgroundImageBytes)
                document.background_shape.fill_core.fill_type = filltypecore.FillTypeCore.Texture
        elif background_image_value.equals(cssvalue.CssValue.none()):
            # "background-image" has a priority over "background-color" and these properties both use DocumentBase.BackgroundShape
            # so the background image is eliminated only if background color was not previously set.
            if document.background_shape is None or not document.background_shape.filled:
                document.set_background_shape_safe(None)

    def to_document(self, document: Document, backgroundImageBytes: list[int]) -> None:
        for declaration in self._DocumentFormatter__css_style_tracker.element_declarations:
            declaration.to_document(document)

        self.apply_background_image(
            document,
            backgroundImageBytes,
            self._DocumentFormatter__css_style_tracker.element_declarations["background-image"],
        )