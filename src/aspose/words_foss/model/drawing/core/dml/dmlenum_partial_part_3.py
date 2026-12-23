from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmlbevelpresettype import DmlBevelPresetType
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmllightrigdirection import DmlLightRigDirection
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmllightrigtype import DmlLightRigType
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmlpresetmaterialtype import DmlPresetMaterialType
    from aspose.words_foss.model.drawing.core.dml.text.bullets.dmltextbullettype import DmlTextBulletType
    from aspose.words_foss.model.drawing.core.dml.text.dmltextshapetype import DmlTextShapeType
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.effectdagtype import EffectDagType
    from aspose.words_foss.model.drawing.shapetype import ShapeType
    from aspose.words_foss.model.text.tabalignment import TabAlignment
else:
    DmlBevelPresetType = _lazy_import(globals(), 'DmlBevelPresetType', 'aspose.words_foss.model.drawing.core.dml.scene3d.dmlbevelpresettype', 'DmlBevelPresetType')
    DmlLightRigDirection = _lazy_import(globals(), 'DmlLightRigDirection', 'aspose.words_foss.model.drawing.core.dml.scene3d.dmllightrigdirection', 'DmlLightRigDirection')
    DmlLightRigType = _lazy_import(globals(), 'DmlLightRigType', 'aspose.words_foss.model.drawing.core.dml.scene3d.dmllightrigtype', 'DmlLightRigType')
    DmlPresetMaterialType = _lazy_import(globals(), 'DmlPresetMaterialType', 'aspose.words_foss.model.drawing.core.dml.scene3d.dmlpresetmaterialtype', 'DmlPresetMaterialType')
    DmlTextBulletType = _lazy_import(globals(), 'DmlTextBulletType', 'aspose.words_foss.model.drawing.core.dml.text.bullets.dmltextbullettype', 'DmlTextBulletType')
    DmlTextShapeType = _lazy_import(globals(), 'DmlTextShapeType', 'aspose.words_foss.model.drawing.core.dml.text.dmltextshapetype', 'DmlTextShapeType')
    EffectDagType = _lazy_import(globals(), 'EffectDagType', 'aspose.words_foss.model.drawing.core.dml.shapeeffects.effectdagtype', 'EffectDagType')
    ShapeType = _lazy_import(globals(), 'ShapeType', 'aspose.words_foss.model.drawing.shapetype', 'ShapeType')
    TabAlignment = _lazy_import(globals(), 'TabAlignment', 'aspose.words_foss.model.text.tabalignment', 'TabAlignment')


def bevel_preset_type_to_dml(value: DmlBevelPresetType) -> str:
    from aspose.words_foss.model.drawing.core.dml import dmlenum

    return dmlenum.__bevel_preset_type_map.get_value(int(value), "")


def dml_preset_geom_to_shape_type(presetName: str) -> ShapeType:
    from aspose.words_foss.model.drawing.core.dml import dmlenum

    if not dmlenum.__preset_to_shape_type_map.contains_key(presetName):
        return ShapeType.CustomShape

    return ShapeType(dmlenum.__preset_to_shape_type_map[presetName])


def dml_to_bevel_preset_type(value: str) -> DmlBevelPresetType:
    from aspose.words_foss.model.drawing.core.dml import dmlenum

    return DmlBevelPresetType(
        dmlenum.__bevel_preset_type_map.get_value(value, int(DmlBevelPresetType.Circle))
    )


def dml_to_effect_dag_type(value: str) -> EffectDagType:
    from aspose.words_foss.model.drawing.core.dml import dmlenum

    return EffectDagType(
        dmlenum.__effect_dag_type_map.get_value(value, int(EffectDagType.Sibling))
    )


def dml_to_light_rig_direction(value: str) -> DmlLightRigDirection:
    from aspose.words_foss.model.drawing.core.dml import dmlenum

    return DmlLightRigDirection(
        dmlenum.__light_rig_direction_map.get_value(value, int(DmlLightRigDirection.Top))
    )


def dml_to_light_rig_type(value: str) -> DmlLightRigType:
    from aspose.words_foss.model.drawing.core.dml import dmlenum

    return DmlLightRigType(
        dmlenum.__light_rig_type_map.get_value(value, int(DmlLightRigType.Balanced))
    )


def dml_to_preset_material(value: str) -> DmlPresetMaterialType:
    from aspose.words_foss.model.drawing.core.dml import dmlenum

    return DmlPresetMaterialType(
        dmlenum.__preset_material_map.get_value(value, int(DmlPresetMaterialType.WarmMatte))
    )


def dml_to_tab_alignment(value: str) -> TabAlignment:
    from aspose.words_foss.model.drawing.core.dml import dmlenum

    return TabAlignment(
        dmlenum.__tab_alignment_map.get_value(value, int(TabAlignment.Center))
    )


def dml_to_text_bullet_type(value: str) -> DmlTextBulletType:
    from aspose.words_foss.model.drawing.core.dml import dmlenum

    return DmlTextBulletType(
        dmlenum.__text_bullet_type_map.get_value(value, int(DmlTextBulletType.ArabicPeriod))
    )


def dml_to_text_shape_type(value: str) -> DmlTextShapeType:
    from aspose.words_foss.model.drawing.core.dml import dmlenum

    return DmlTextShapeType(
        dmlenum.__text_shape_type_map.get_value(value, int(DmlTextShapeType.TextNoShape))
    )


def effect_dag_type_to_dml(value: EffectDagType) -> str:
    from aspose.words_foss.model.drawing.core.dml import dmlenum

    return dmlenum.__effect_dag_type_map.get_value(int(value), "sib")


def has_vml_preset_geometry(shapeType: ShapeType) -> bool:
    if shapeType in (
        ShapeType.NonPrimitive,
        ShapeType.CustomShape,
        ShapeType.SingleCornerSnipped,
        ShapeType.DiagonalCornersSnipped,
        ShapeType.TopCornersSnipped,
        ShapeType.TopCornersOneRoundedOneSnipped,
        ShapeType.SingleCornerRounded,
        ShapeType.DiagonalCornersRounded,
        ShapeType.TopCornersRounded,
        ShapeType.Heptagon,
        ShapeType.Cloud,
        ShapeType.Seal6,
        ShapeType.Seal7,
        ShapeType.Seal10,
        ShapeType.Seal12,
        ShapeType.SwooshArrow,
        ShapeType.Teardrop,
        ShapeType.SquareTabs,
        ShapeType.PlaqueTabs,
        ShapeType.Pie,
        ShapeType.WedgePie,
        ShapeType.InverseLine,
        ShapeType.MathDivide,
        ShapeType.MathEqual,
        ShapeType.MathMinus,
        ShapeType.MathMultiply,
        ShapeType.MathNotEqual,
        ShapeType.MathPlus,
        ShapeType.NonIsoscelesTrapezoid,
        ShapeType.LeftRightCircularArrow,
        ShapeType.LeftRightRibbon,
        ShapeType.LeftCircularArrow,
        ShapeType.Frame,
        ShapeType.Funnel,
        ShapeType.Gear6,
        ShapeType.Gear9,
        ShapeType.HalfFrame,
        ShapeType.Decagon,
        ShapeType.DiagonalStripe,
        ShapeType.Dodecagon,
        ShapeType.Corner,
        ShapeType.CornerTabs,
        ShapeType.Chord,
        ShapeType.ChartPlus,
        ShapeType.ChartStar,
        ShapeType.ChartX,
        # Probably, DML has not appropriate analogue for shape types below.
        ShapeType.OleControl,
        ShapeType.OleObject,
    ):
        return False
    return True


def is_custom_geometry_shape_fallback(shapeType: ShapeType) -> bool:
    if shapeType in (
        ShapeType.QuadArrowCallout,
        ShapeType.QuadArrow,
        ShapeType.LeftUpArrow,
        ShapeType.BentArrow,
        ShapeType.BentUpArrow,
        ShapeType.UturnArrow,
        ShapeType.Trapezoid,
        ShapeType.LeftRightUpArrow,
        ShapeType.Heart,
        ShapeType.CircularArrow,
        ShapeType.BlockArc,
        ShapeType.Arc,
        ShapeType.Star,
    ):
        return True
    return not has_vml_preset_geometry(shapeType)


def light_rig_direction_to_dml(value: DmlLightRigDirection) -> str:
    from aspose.words_foss.model.drawing.core.dml import dmlenum

    return dmlenum.__light_rig_direction_map.get_value(int(value), "")


def light_rig_type_dml(value: DmlLightRigType) -> str:
    from aspose.words_foss.model.drawing.core.dml import dmlenum

    return dmlenum.__light_rig_type_map.get_value(int(value), "")


def preset_material_to_dml(value: DmlPresetMaterialType) -> str:
    from aspose.words_foss.model.drawing.core.dml import dmlenum

    return dmlenum.__preset_material_map.get_value(int(value), "")


def shape_type_to_dml_preset_geom(value: ShapeType) -> str:
    from aspose.words_foss.model.drawing.core.dml import dmlenum

    if not dmlenum.__shape_type_to_preset_map.contains_key(int(value)):
        return "rect"

    return dmlenum.__shape_type_to_preset_map[int(value)]


def shape_type_to_dml_preset_text_wrap_type(value: ShapeType) -> DmlTextShapeType:
    from aspose.words_foss.model.drawing.core.dml import dmlenum

    if not dmlenum.__shape_type_to_preset_text_wrap_type_map.contains_key(int(value)):
        return DmlTextShapeType.None_

    return DmlTextShapeType(
        dmlenum.__shape_type_to_preset_text_wrap_type_map[int(value)]
    )


def tab_alignment_to_dml(value: TabAlignment) -> str:
    from aspose.words_foss.model.drawing.core.dml import dmlenum

    return dmlenum.__tab_alignment_map.get_value(int(value), "")


def text_bullet_type_to_dml(value: DmlTextBulletType) -> str:
    from aspose.words_foss.model.drawing.core.dml import dmlenum

    return dmlenum.__text_bullet_type_map.get_value(int(value), "")


def text_shape_type_to_dml(value: DmlTextShapeType) -> str:
    from aspose.words_foss.model.drawing.core.dml import dmlenum

    return dmlenum.__text_shape_type_map.get_value(int(value), "")