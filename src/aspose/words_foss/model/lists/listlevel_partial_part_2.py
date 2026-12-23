from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.styles import styleindex
    from aspose.foundation.base import mathutil
    from aspose.foundation.collections.generic.hashsetgeneric import HashSetGeneric
    from aspose.foundation.images import imageutil
    from aspose.words_foss.model.formatting.charactercategory import CharacterCategory
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle
    from aspose.words_foss.model.drawing.shapetype import ShapeType
    from aspose.words_foss.model.text.tabalignment import TabAlignment
    from aspose.words_foss.model.text.tableader import TabLeader
else:
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    HashSetGeneric = _lazy_import(globals(), 'HashSetGeneric', 'aspose.foundation.collections.generic.hashsetgeneric', 'HashSetGeneric')
    imageutil = _lazy_import(globals(), 'imageutil', 'aspose.foundation.images', 'imageutil')
    CharacterCategory = _lazy_import(globals(), 'CharacterCategory', 'aspose.words_foss.model.formatting.charactercategory', 'CharacterCategory')
    NumberStyle = _lazy_import(globals(), 'NumberStyle', 'aspose.words_foss.model.numbering.numberstyle', 'NumberStyle')
    ShapeType = _lazy_import(globals(), 'ShapeType', 'aspose.words_foss.model.drawing.shapetype', 'ShapeType')
    TabAlignment = _lazy_import(globals(), 'TabAlignment', 'aspose.words_foss.model.text.tabalignment', 'TabAlignment')
    TabLeader = _lazy_import(globals(), 'TabLeader', 'aspose.words_foss.model.text.tableader', 'TabLeader')

if TYPE_CHECKING:
    from aspose.foundation.base.pair import Pair
    from aspose.words_foss.model.drawing.imagedata import ImageData
    from aspose.words_foss.model.lists.listlevel import ListLevel
    from aspose.words_foss.model.drawing.shape import Shape


class ListLevel_partial_part_2:

    def create_picture_bullet(self) -> None:
        from aspose.words_foss.model.drawing.shape import Shape

        shape = Shape(self._ListLevel__document, ShapeType.Image)

        # Add picture bullet shape to the collection of picture bullets available in this document.
        self._ListLevel__document.lists.add_picture_bullet(shape)

        # Set picture bullet Id.
        self.picture_bullet_id = self._ListLevel__document.lists.picture_bullet_count - 1

        self.number_style = NumberStyle.Bullet
        self.number_format = "\uF0B7"

        # Set "NoImage.png" as picture bullet image.
        shape.image_data.set_image(imageutil.get_no_image_stream())

    def delete_picture_bullet(self) -> None:
        if self.has_picture_bullet:
            self.picture_bullet_id = -1

            # Apply default bullet parameters.
            self.number_style = NumberStyle.Bullet
            self.number_format = "\uF0B7"
            self.run_pr.name = "Symbol"

    def equals(self, level: ListLevel) -> bool:
        return self.equals_core(level, HashSetGeneric())

    def equals_core(self, level: ListLevel, alreadyComparedLinkedStyles: HashSetGeneric[Pair]) -> bool:
        from aspose.words_foss.model.styles.style import Style

        # Verify list-level generic attributes.
        if not self.generic_equals(level):
            return False

        # Compare run properties.
        if not self.run_pr.equals(level.run_pr, Style.ComparisonIgnorableKeys):
            return False

        # Compare paragraph properties.
        if not self.para_pr.equals(level.para_pr, Style.ComparisonIgnorableKeys):
            return False

        # Compare formatting of linked styles.
        # WORDSNET-19497 Compare linked styles from existing ones.
        linked_style = self._ListLevel__document.styles.get_by_istd(self.para_style_istd, False)
        level_linked_style = level._ListLevel__document.styles.get_by_istd(level.para_style_istd, False)

        if not Style.are_equal(linked_style, level_linked_style, alreadyComparedLinkedStyles):
            return False

        return True

    def fetch_inherited_run_attr(self, key: int) -> object:
        from aspose.words_foss.model.text.runpr import RunPr
        from aspose.words_foss.model.text import inlinehelper

        if self._ListLevel__parent_run_attr_source is None:
            return RunPr.get_default_attr(key)

        # AM. According to RK comment in ListLabel.FetchInheritedRunAttr don't take decoration from paragraph.
        # WORDSNET-15727 ListFormat.ListLevel.Font does not report bold attribute properly.
        # Bold or Italic attributes have to be get from Paragraph if ListLevel is not bullet.
        if ((key == fontattr.Bold) or (key == fontattr.Italic)) and (self.number_style == NumberStyle.Bullet):
            return RunPr.get_default_attr(key)

        return inlinehelper.fetch_attr(self._ListLevel__parent_run_attr_source, key)

    def generic_equals(self, level: ListLevel) -> bool:
        return (
            (self.number_style == level.number_style)
            and (self.number_format == level.number_format)
            and (self.alignment == level.alignment)
            and (self.label_character_category == level.label_character_category)
            and (self.is_legal == level.is_legal)
            and (self.restart_after_level == level.restart_after_level)
            and (self.is_restart_after_level_custom == level.is_restart_after_level_custom)
            and (self.trailing_character == level.trailing_character)
            and (self.picture_bullet_id == level.picture_bullet_id)
            and (self.picture_bullet is level.picture_bullet)
            and (self.level_number == level.level_number)
            and mathutil.are_equal(self.tab_position, level.tab_position)
            and mathutil.are_equal(self.number_position, level.number_position)
            and mathutil.are_equal(self.text_position, level.text_position)
        )

    def get_hash_code(self) -> int:
        from aspose.words_foss.model.styles.style import Style

        hash_code = hash(self.number_style)
        if self.number_format is not None:
            hash_code = (hash_code * 397) ^ hash(self.number_format)
        hash_code = (hash_code * 397) ^ hash(self.alignment)
        hash_code = (hash_code * 397) ^ hash(self.label_character_category)
        hash_code = (hash_code * 397) ^ hash(self.is_legal)
        hash_code = (hash_code * 397) ^ hash(self.restart_after_level)
        hash_code = (hash_code * 397) ^ hash(self.is_restart_after_level_custom)
        hash_code = (hash_code * 397) ^ hash(self.trailing_character)
        hash_code = (hash_code * 397) ^ hash(self.picture_bullet_id)
        hash_code = (hash_code * 397) ^ hash(self.level_number)
        hash_code = (hash_code * 397) ^ hash(self.tab_position)
        hash_code = (hash_code * 397) ^ hash(self.number_position)
        hash_code = (hash_code * 397) ^ hash(self.text_position)

        hash_code = (hash_code * 397) ^ self.run_pr.get_hash_code(Style.ComparisonIgnorableKeys)
        hash_code = (hash_code * 397) ^ self.para_pr.get_hash_code(Style.ComparisonIgnorableKeys)

        if self.para_style_istd != styleindex.Nil:
            hash_code = (hash_code * 397) ^ 1

        # C# int arithmetic wraps (unchecked): keep the low 32 bits as a signed int.
        return ((hash_code + 0x80000000) & 0xFFFFFFFF) - 0x80000000

    @property
    def has_picture_bullet(self) -> bool:
        return self.picture_bullet is not None

    @property
    def image_data(self) -> ImageData:
        if self.picture_bullet is not None:
            return self.picture_bullet.image_data
        return None

    @property
    def label_character_category(self) -> CharacterCategory:
        style = self.number_style
        if style in (
            NumberStyle.Aiueo,
            NumberStyle.AiueoHalfWidth,
            NumberStyle.Iroha,
            NumberStyle.IrohaHalfWidth,
            NumberStyle.Kanji,
            NumberStyle.KanjiDigit,
            NumberStyle.KanjiTraditional,
            NumberStyle.KanjiTraditional2,
            # WORDSNET-5985 encircled numbers are displayed in Far Eastern font by MS Word when used in list labels.
            NumberStyle.NumberInCircle,
        ):
            # Add other eastern styles as needed.
            return CharacterCategory.FarEast

        # WORDSNET-6256 Font specified for complex script is used for rendering Hebrew labels.
        if style in (NumberStyle.Hebrew1, NumberStyle.Hebrew2):
            return CharacterCategory.ComplexScript

        return CharacterCategory.Ascii

    @property
    def picture_bullet(self) -> Shape:
        lists = self._ListLevel__document.lists
        if (self.picture_bullet_id >= 0) and (self.picture_bullet_id < lists.picture_bullet_count):
            return lists.get_picture_bullet(self.picture_bullet_id)
        return None

    @property
    def tab_position(self) -> float:
        tab_stops = self.para_pr.tab_stops
        if (tab_stops is not None) and (tab_stops.count > 0):
            return tab_stops[0].position
        return 0.0

    @tab_position.setter
    def tab_position(self, value: float) -> None:
        from aspose.words_foss.model.text.tabstopcollection import TabStopCollection

        if self.para_pr.tab_stops is None:
            self.para_pr.tab_stops = TabStopCollection()

        self.para_pr.tab_stops.clear()

        self.para_pr.tab_stops.add(value, TabAlignment.List, TabLeader.None_)