from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.inttoobjdictionary import IntToObjDictionary
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.rw.html.reader.modellist.modellistlevelpropertyvalues.htmlcurrentnumbervaluepropertyvalue import HtmlCurrentNumberValuePropertyValue
    from aspose.words_foss.rw.html.reader.htmllistlevelid import HtmlListLevelId
    from aspose.words_foss.rw.html.reader.htmllistleveltypepropertyvalue import HtmlListLevelTypePropertyValue
    from aspose.words_foss.rw.html.reader.htmlmarkertype import HtmlMarkerType
    from aspose.words_foss.rw.html.reader.modellist.htmlmodellist import HtmlModelList
    from aspose.words_foss.rw.html.reader.modellist.htmlmodellistlevelpropertyvaluecollection import HtmlModelListLevelPropertyValueCollection
    from aspose.words_foss.rw.html.reader.modellist.htmlmodellistleveltype import HtmlModelListLevelType
    from aspose.words_foss.rw.html.reader.modellist.modellistlevelpropertyvalues.htmlnextnumbervaluepropertyvalue import HtmlNextNumberValuePropertyValue
    from aspose.words_foss.rw.html.reader.modellist.modellistlevelpropertyvalues.htmlnumberformatpropertyvalue import HtmlNumberFormatPropertyValue
    from aspose.words_foss.rw.html.reader.modellist.modellistlevelpropertyvalues.htmlnumberstylepropertyvalue import HtmlNumberStylePropertyValue
    from aspose.words_foss.rw.html.reader.modellist.modellistlevelpropertyvalues.htmlpicturebulletidpropertyvalue import HtmlPictureBulletIdPropertyValue
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle
    from aspose.words_foss.model.text.runpr import RunPr
else:
    IntToObjDictionary = _lazy_import(globals(), 'IntToObjDictionary', 'aspose.foundation.collections.auto.inttoobjdictionary', 'IntToObjDictionary')
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    HtmlCurrentNumberValuePropertyValue = _lazy_import(globals(), 'HtmlCurrentNumberValuePropertyValue', 'aspose.words_foss.rw.html.reader.modellist.modellistlevelpropertyvalues.htmlcurrentnumbervaluepropertyvalue', 'HtmlCurrentNumberValuePropertyValue')
    HtmlListLevelTypePropertyValue = _lazy_import(globals(), 'HtmlListLevelTypePropertyValue', 'aspose.words_foss.rw.html.reader.htmllistleveltypepropertyvalue', 'HtmlListLevelTypePropertyValue')
    HtmlMarkerType = _lazy_import(globals(), 'HtmlMarkerType', 'aspose.words_foss.rw.html.reader.htmlmarkertype', 'HtmlMarkerType')
    HtmlModelListLevelPropertyValueCollection = _lazy_import(globals(), 'HtmlModelListLevelPropertyValueCollection', 'aspose.words_foss.rw.html.reader.modellist.htmlmodellistlevelpropertyvaluecollection', 'HtmlModelListLevelPropertyValueCollection')
    HtmlNextNumberValuePropertyValue = _lazy_import(globals(), 'HtmlNextNumberValuePropertyValue', 'aspose.words_foss.rw.html.reader.modellist.modellistlevelpropertyvalues.htmlnextnumbervaluepropertyvalue', 'HtmlNextNumberValuePropertyValue')
    HtmlNumberFormatPropertyValue = _lazy_import(globals(), 'HtmlNumberFormatPropertyValue', 'aspose.words_foss.rw.html.reader.modellist.modellistlevelpropertyvalues.htmlnumberformatpropertyvalue', 'HtmlNumberFormatPropertyValue')
    HtmlNumberStylePropertyValue = _lazy_import(globals(), 'HtmlNumberStylePropertyValue', 'aspose.words_foss.rw.html.reader.modellist.modellistlevelpropertyvalues.htmlnumberstylepropertyvalue', 'HtmlNumberStylePropertyValue')
    HtmlPictureBulletIdPropertyValue = _lazy_import(globals(), 'HtmlPictureBulletIdPropertyValue', 'aspose.words_foss.rw.html.reader.modellist.modellistlevelpropertyvalues.htmlpicturebulletidpropertyvalue', 'HtmlPictureBulletIdPropertyValue')


class HtmlListItemBase:
    def __init__(self, listLevelId: HtmlListLevelId, markerType: HtmlMarkerType, listLabelString: str) -> None:

        self.__list_level_id = listLevelId
        self.__marker_type = markerType
        self.__list_label_string = listLabelString

        self.__property_values: IntToObjDictionary[HtmlModelListLevelPropertyValueCollection] = IntToObjDictionary()

    def add_to_list(self, modelList: HtmlModelList) -> None:
        modelList.add_list_item(self.list_level_id.list_level_number)

        enumerator = self.__property_values.get_enumerator()
        while enumerator.move_next():
            model_list_level = modelList.get_list_level(enumerator.current_key)
            property_values = enumerator.current_value
            property_values.modify_list_level(model_list_level)

        self.post_modify_list(modelList)

    def can_add_to_list(self, modelList: HtmlModelList) -> bool:
        enumerator = self.__property_values.get_enumerator()
        while enumerator.move_next():
            model_list_level = modelList.get_list_level(enumerator.current_key)
            property_values = enumerator.current_value
            if not property_values.can_modify_list_level(model_list_level):
                return False

        return True

    def get_property_values(self, modelListLevelNumber: int) -> HtmlModelListLevelPropertyValueCollection:
        if not self.__property_values.contains_key(modelListLevelNumber):
            property_values = HtmlModelListLevelPropertyValueCollection()

            self.__property_values.add(modelListLevelNumber, property_values)

            return property_values

        return self.__property_values[modelListLevelNumber]

    @property
    def is_pseudo_element(self) -> bool:
        return self.marker_type == HtmlMarkerType.PseudoElement

    @property
    def list_label_string(self) -> str:
        return self.__list_label_string

    @property
    def list_level_id(self) -> HtmlListLevelId:
        return self.__list_level_id

    @property
    def marker_type(self) -> HtmlMarkerType:
        return self.__marker_type

    def post_modify_list(self, modelList: HtmlModelList) -> None:
        raise NotImplementedError

    @staticmethod
    def remove_font_attributes_for_ordered_list(runPr: RunPr) -> None:
        # WORDSNET-3456 Ordered lists shouldn't have any specified fonts for labels. They are applicable for bullets.
        runPr.remove(fontattr.NameAscii)
        runPr.remove(fontattr.NameFarEast)
        runPr.remove(fontattr.NameOther)
        runPr.remove(fontattr.NameBi)

    def set_list_level_type(self, modelListLevelType: HtmlModelListLevelType) -> None:
        self.get_property_values(self.list_level_id.list_level_number).add(
            HtmlListLevelTypePropertyValue(modelListLevelType))

    def set_number_format(self, numberFormat: str) -> None:
        self.get_property_values(self.list_level_id.list_level_number).add(
            HtmlNumberFormatPropertyValue(numberFormat))

    def set_number_style(self, listLevelNumber: int, numberStyle: NumberStyle) -> None:
        self.get_property_values(listLevelNumber).add(HtmlNumberStylePropertyValue(numberStyle))

    def set_number_value(self, listLevelNumber: int, numberValue: int) -> None:
        if listLevelNumber != self.list_level_id.list_level_number:
            self.get_property_values(listLevelNumber).add(HtmlCurrentNumberValuePropertyValue(numberValue))
        else:
            self.get_property_values(listLevelNumber).add(HtmlNextNumberValuePropertyValue(numberValue))

    def set_picture_bullet_id(self, pictureBulletId: int) -> None:
        self.get_property_values(self.list_level_id.list_level_number).add(
            HtmlPictureBulletIdPropertyValue(pictureBulletId))