from aspose.words_foss import _public_api as _api  # integrate_port public_api
class FieldUpdatingProgressArgs:
    def __init__(self, totalFieldsCount: int, updatedFieldsCount: int, updateCompleted: bool) -> None:
        self.__total_fields_count: int = totalFieldsCount
        self.__updated_fields_count: int = updatedFieldsCount
        self.__update_completed: bool = updateCompleted

    @property
    def total_fields_count(self) -> int:
        return self.__total_fields_count

    @property
    def update_completed(self) -> bool:
        return self.__update_completed

    @property
    def updated_fields_count(self) -> int:
        return self.__updated_fields_count


from inspect import getattr_static as _static

FieldUpdatingProgressArgs.__init__ = _api.keywords(_static(FieldUpdatingProgressArgs, '__init__'), False, [['totalFieldsCount', 'updatedFieldsCount', 'updateCompleted']])
