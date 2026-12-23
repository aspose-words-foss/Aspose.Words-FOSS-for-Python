from __future__ import annotations

import copy

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.words_foss.model.settings.odsodatasourcetype import OdsoDataSourceType
    from aspose.words_foss.model.settings.odsofieldmapdatacollection import OdsoFieldMapDataCollection
    from aspose.words_foss.model.settings.odsorecipientdatacollection import OdsoRecipientDataCollection
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    OdsoDataSourceType = _lazy_import(globals(), 'OdsoDataSourceType', 'aspose.words_foss.model.settings.odsodatasourcetype', 'OdsoDataSourceType')
    OdsoFieldMapDataCollection = _lazy_import(globals(), 'OdsoFieldMapDataCollection', 'aspose.words_foss.model.settings.odsofieldmapdatacollection', 'OdsoFieldMapDataCollection')
    OdsoRecipientDataCollection = _lazy_import(globals(), 'OdsoRecipientDataCollection', 'aspose.words_foss.model.settings.odsorecipientdatacollection', 'OdsoRecipientDataCollection')


class Odso:
    def __init__(self) -> None:
        self.__column_delimiter: str = "\x00"
        self.__first_row_contains_column_names: bool = False
        self.__data_source: str = ""
        self.__table_name: str = ""
        self.__data_source_type: OdsoDataSourceType = OdsoDataSourceType.Default
        self.__udl_connect_string: str = ""
        self.__field_map_datas: OdsoFieldMapDataCollection = OdsoFieldMapDataCollection()
        self.__recipient_datas: OdsoRecipientDataCollection = OdsoRecipientDataCollection()

    def clone(self) -> Odso:
        rhs = copy.copy(self)

        rhs.__field_map_datas = OdsoFieldMapDataCollection()
        for field_map_data in self.__field_map_datas:
            rhs.__field_map_datas.add(field_map_data.clone())

        rhs.__recipient_datas = OdsoRecipientDataCollection()
        for odso_recipient_data in self.__recipient_datas:
            rhs.__recipient_datas.add(odso_recipient_data.clone())

        return rhs

    @property
    def column_delimiter(self) -> str:
        return self.__column_delimiter

    @column_delimiter.setter
    def column_delimiter(self, value: str) -> None:
        self.__column_delimiter = value

    @property
    def data_source(self) -> str:
        return self.__data_source

    @data_source.setter
    def data_source(self, value: str) -> None:
        argumentutil.check_not_null(value, "value")
        self.__data_source = value

    @property
    def data_source_type(self) -> OdsoDataSourceType:
        return self.__data_source_type

    @data_source_type.setter
    def data_source_type(self, value: OdsoDataSourceType) -> None:
        self.__data_source_type = value

    @property
    def field_map_datas(self) -> OdsoFieldMapDataCollection:
        return self.__field_map_datas

    @field_map_datas.setter
    def field_map_datas(self, value: OdsoFieldMapDataCollection) -> None:
        argumentutil.check_not_null(value, "value")
        self.__field_map_datas = value

    @property
    def first_row_contains_column_names(self) -> bool:
        return self.__first_row_contains_column_names

    @first_row_contains_column_names.setter
    def first_row_contains_column_names(self, value: bool) -> None:
        self.__first_row_contains_column_names = value

    @property
    def recipient_datas(self) -> OdsoRecipientDataCollection:
        return self.__recipient_datas

    @recipient_datas.setter
    def recipient_datas(self, value: OdsoRecipientDataCollection) -> None:
        argumentutil.check_not_null(value, "value")
        self.__recipient_datas = value

    @property
    def table_name(self) -> str:
        return self.__table_name

    @table_name.setter
    def table_name(self, value: str) -> None:
        argumentutil.check_not_null(value, "value")
        self.__table_name = value

    @property
    def udl_connect_string(self) -> str:
        return self.__udl_connect_string

    @udl_connect_string.setter
    def udl_connect_string(self, value: str) -> None:
        argumentutil.check_not_null(value, "value")
        self.__udl_connect_string = value