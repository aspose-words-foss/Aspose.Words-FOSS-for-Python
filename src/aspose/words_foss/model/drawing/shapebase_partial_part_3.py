from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.shapetype import ShapeType
else:
    ShapeType = _lazy_import(globals(), 'ShapeType', 'aspose.words_foss.model.drawing.shapetype', 'ShapeType')


class ShapeBase_partial_part_3:
    @property
    def is_brace(self) -> bool:
        return self.shape_type in (
            ShapeType.LeftBrace,
            ShapeType.RightBrace,
            ShapeType.BracePair,
        )

    @property
    def is_bracket(self) -> bool:
        return self.shape_type in (
            ShapeType.LeftBracket,
            ShapeType.RightBracket,
            ShapeType.BracketPair,
        )

    @property
    def is_callout_shape_type(self) -> bool:
        return self.shape_type in (
            ShapeType.AccentBorderCallout90,
            ShapeType.BorderCallout90,
            ShapeType.AccentCallout90,
            ShapeType.Callout90,
            ShapeType.CloudCallout,
            ShapeType.QuadArrowCallout,
            ShapeType.UpDownArrowCallout,
            ShapeType.LeftRightArrowCallout,
            ShapeType.DownArrowCallout,
            ShapeType.UpArrowCallout,
            ShapeType.RightArrowCallout,
            ShapeType.LeftArrowCallout,
            ShapeType.WedgeEllipseCallout,
            ShapeType.WedgeRRectCallout,
            ShapeType.WedgeRectCallout,
            ShapeType.AccentBorderCallout3,
            ShapeType.AccentBorderCallout2,
            ShapeType.AccentBorderCallout1,
            ShapeType.BorderCallout3,
            ShapeType.BorderCallout2,
            ShapeType.BorderCallout1,
            ShapeType.AccentCallout3,
            ShapeType.AccentCallout2,
            ShapeType.AccentCallout1,
            ShapeType.Callout3,
            ShapeType.Callout2,
            ShapeType.Callout1,
        )

    @property
    def is_connector_shape_type(self) -> bool:
        return self.shape_type in (
            ShapeType.BentConnector2,
            ShapeType.BentConnector3,
            ShapeType.BentConnector4,
            ShapeType.BentConnector5,
            ShapeType.CurvedConnector2,
            ShapeType.CurvedConnector3,
            ShapeType.CurvedConnector4,
            ShapeType.CurvedConnector5,
            ShapeType.FlowChartConnector,
            ShapeType.FlowChartOffpageConnector,
            ShapeType.StraightConnector1,
        )