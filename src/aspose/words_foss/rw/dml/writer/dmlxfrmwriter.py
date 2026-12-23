from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.words_foss.rw.dml.writer.dmlbasicswriter import write_cx_cy
    from aspose.words_foss.rw.dml.writer.dmlbasicswriter import write_xy
    from aspose.words_foss.model.drawing.core.dml.transforms.dmlgrouptransform import DmlGroupTransform
    from aspose.words_foss.model.drawing.core.dml.transforms.dmltransform import DmlTransform
    from aspose.words_foss.model.drawing.fliporientation import FlipOrientation
    from aspose.words_foss.rw.dml.writer.idmlshapewritercontext import IDmlShapeWriterContext
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    write_cx_cy = _lazy_import(globals(), 'write_cx_cy', 'aspose.words_foss.rw.dml.writer.dmlbasicswriter', 'write_cx_cy')
    write_xy = _lazy_import(globals(), 'write_xy', 'aspose.words_foss.rw.dml.writer.dmlbasicswriter', 'write_xy')
    DmlGroupTransform = _lazy_import(globals(), 'DmlGroupTransform', 'aspose.words_foss.model.drawing.core.dml.transforms.dmlgrouptransform', 'DmlGroupTransform')
    FlipOrientation = _lazy_import(globals(), 'FlipOrientation', 'aspose.words_foss.model.drawing.fliporientation', 'FlipOrientation')


@overload
def write(dmlTransform: DmlTransform, writer: IDmlShapeWriterContext, /) -> None: ...


@overload
def write(tagName: str, dmlTransform: DmlTransform, writer: IDmlShapeWriterContext, /) -> None: ...


def write(dmlTransform: DmlTransform | str, writer: IDmlShapeWriterContext | DmlTransform, writer_3: IDmlShapeWriterContext = ..., /) -> None:
    if writer_3 is ...:
        tag_name = "a:xfrm"
        dml_transform = dmlTransform
        shape_writer = writer
    else:
        tag_name = dmlTransform
        dml_transform = writer
        shape_writer = writer_3

    if dml_transform is None:
        return

    builder = shape_writer.builder

    builder.start_element(tag_name)

    # Write only non-zero rotation.
    # Value stores without fractional part in output XML.
    rot_val = mathutil.double_to_int(dml_transform.rotation.value)
    builder.write_attribute_if_not_zero("rot", rot_val)

    orientation = dml_transform.flip_orientation
    flip_h = (orientation == FlipOrientation.Horizontal) or (orientation == FlipOrientation.Both)
    flip_v = (orientation == FlipOrientation.Vertical) or (orientation == FlipOrientation.Both)

    builder.write_attribute_if_true("flipH", flip_h)
    builder.write_attribute_if_true("flipV", flip_v)

    write_xy(
        "a:off",
        mathutil.double_to_int(dml_transform.x),
        mathutil.double_to_int(dml_transform.y),
        builder,
    )
    write_cx_cy(
        "a:ext",
        mathutil.double_to_int(dml_transform.width),
        mathutil.double_to_int(dml_transform.height),
        builder,
    )

    dml_grp_transform = dml_transform if isinstance(dml_transform, DmlGroupTransform) else None
    if dml_grp_transform is not None:
        write_xy(
            "a:chOff",
            mathutil.double_to_int(dml_grp_transform.child_x),
            mathutil.double_to_int(dml_grp_transform.child_y),
            builder,
        )
        write_cx_cy(
            "a:chExt",
            mathutil.double_to_int(dml_grp_transform.child_width),
            mathutil.double_to_int(dml_grp_transform.child_height),
            builder,
        )

    builder.end_element(tag_name)