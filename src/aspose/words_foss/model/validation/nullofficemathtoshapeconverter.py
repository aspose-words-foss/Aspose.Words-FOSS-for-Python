from typing import TYPE_CHECKING

from aspose.words_foss.model.validation.officemathtoshapeconverter import OfficeMathToShapeConverter
from aspose.words_foss.model.document.saveformat import SaveFormat

if TYPE_CHECKING:
    from aspose.words_foss.model.document.document import Document
    from aspose.words_foss.model.math.officemath import OfficeMath
    from aspose.words_foss.model.drawing.shape import Shape


class NullOfficeMathToShapeConverter(OfficeMathToShapeConverter):

    def __init__(self, document: 'Document') -> None:
        super().__init__(document, SaveFormat.Unknown)

    def insert_shape_at_compatible_tree_level(self, officeMath: 'OfficeMath', mathShape: 'Shape') -> None:
        # Do nothing.
        pass