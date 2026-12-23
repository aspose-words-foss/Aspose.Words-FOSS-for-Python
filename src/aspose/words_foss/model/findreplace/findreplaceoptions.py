from __future__ import annotations

from typing import overload

from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.findreplace.findreplacedirection import FindReplaceDirection
    from aspose.words_foss.model.text.font import Font
    from aspose.words_foss.model.findreplace.ireplacingcallback import IReplacingCallback
    from aspose.words_foss.model.text.paragraphformat import ParagraphFormat
    from aspose.words_foss.model.text.parapr import ParaPr
    from aspose.words_foss.model.text.runpr import RunPr
else:
    FindReplaceDirection = _lazy_import(globals(), 'FindReplaceDirection', 'aspose.words_foss.model.findreplace.findreplacedirection', 'FindReplaceDirection')
    Font = _lazy_import(globals(), 'Font', 'aspose.words_foss.model.text.font', 'Font')
    ParagraphFormat = _lazy_import(globals(), 'ParagraphFormat', 'aspose.words_foss.model.text.paragraphformat', 'ParagraphFormat')
    ParaPr = _lazy_import(globals(), 'ParaPr', 'aspose.words_foss.model.text.parapr', 'ParaPr')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')


class FindReplaceOptions:
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, direction: FindReplaceDirection, /) -> None: ...
    @overload
    def __init__(self, replacingCallback: IReplacingCallback, /) -> None: ...
    @overload
    def __init__(self, direction: FindReplaceDirection, replacingCallback: IReplacingCallback, /) -> None: ...
    def __init__(self, direction: FindReplaceDirection | IReplacingCallback = ..., replacingCallback: IReplacingCallback = ..., /) -> None:
        self.__direction: FindReplaceDirection = FindReplaceDirection.Forward
        self.__apply_run_pr: RunPr = RunPr()
        self.__apply_para_pr: ParaPr = ParaPr()
        self.__apply_font: Font = Font(self.__apply_run_pr, None)
        self.__apply_paragraph_format: ParagraphFormat = ParagraphFormat(self.__apply_para_pr, None)
        self.__match_case: bool = False
        self.__find_whole_words_only: bool = False
        self.__replacing_callback: IReplacingCallback = None
        self.__use_legacy_order: bool = False
        self.__ignore_deleted: bool = False
        self.__ignore_inserted: bool = False
        self.__ignore_fields: bool = False
        self.__ignore_field_codes: bool = False
        self.__ignore_office_math: bool = True
        self.__use_substitutions: bool = False
        self.__legacy_mode: bool = False
        self.__ignore_footnotes: bool = False
        self.__ignore_shapes: bool = False
        self.__ignore_structured_document_tags: bool = False
        self.__smart_paragraph_break_replacement: bool = False

        callback = replacingCallback
        if direction is not ...:
            if isinstance(direction, FindReplaceDirection):
                self.__direction = direction
            else:
                callback = direction
        if callback is not ...:
            self.replacing_callback = callback

    @property
    def apply_font(self) -> Font:
        return self.__apply_font

    @property
    def apply_para_pr(self) -> ParaPr:
        return self.__apply_para_pr

    @property
    def apply_paragraph_format(self) -> ParagraphFormat:
        return self.__apply_paragraph_format

    @property
    def apply_run_pr(self) -> RunPr:
        return self.__apply_run_pr

    @property
    def direction(self) -> FindReplaceDirection:
        return self.__direction

    @direction.setter
    def direction(self, value: FindReplaceDirection) -> None:
        self.__direction = value

    @property
    def find_whole_words_only(self) -> bool:
        return self.__find_whole_words_only

    @find_whole_words_only.setter
    def find_whole_words_only(self, value: bool) -> None:
        self.__find_whole_words_only = value

    @property
    def ignore_deleted(self) -> bool:
        return self.__ignore_deleted

    @ignore_deleted.setter
    def ignore_deleted(self, value: bool) -> None:
        self.__ignore_deleted = value

    @property
    def ignore_field_codes(self) -> bool:
        return self.__ignore_field_codes

    @ignore_field_codes.setter
    def ignore_field_codes(self, value: bool) -> None:
        self.__ignore_field_codes = value

    @property
    def ignore_fields(self) -> bool:
        return self.__ignore_fields

    @ignore_fields.setter
    def ignore_fields(self, value: bool) -> None:
        self.__ignore_fields = value

    @property
    def ignore_footnotes(self) -> bool:
        return self.__ignore_footnotes

    @ignore_footnotes.setter
    def ignore_footnotes(self, value: bool) -> None:
        self.__ignore_footnotes = value

    @property
    def ignore_inserted(self) -> bool:
        return self.__ignore_inserted

    @ignore_inserted.setter
    def ignore_inserted(self, value: bool) -> None:
        self.__ignore_inserted = value

    @property
    def ignore_office_math(self) -> bool:
        return self.__ignore_office_math

    @ignore_office_math.setter
    def ignore_office_math(self, value: bool) -> None:
        self.__ignore_office_math = value

    @property
    def ignore_shapes(self) -> bool:
        return self.__ignore_shapes

    @ignore_shapes.setter
    def ignore_shapes(self, value: bool) -> None:
        self.__ignore_shapes = value

    @property
    def ignore_structured_document_tags(self) -> bool:
        return self.__ignore_structured_document_tags

    @ignore_structured_document_tags.setter
    def ignore_structured_document_tags(self, value: bool) -> None:
        self.__ignore_structured_document_tags = value

    @property
    def legacy_mode(self) -> bool:
        return self.__legacy_mode

    @legacy_mode.setter
    def legacy_mode(self, value: bool) -> None:
        self.__legacy_mode = value

    @property
    def match_case(self) -> bool:
        return self.__match_case

    @match_case.setter
    def match_case(self, value: bool) -> None:
        self.__match_case = value

    @property
    def replacing_callback(self) -> IReplacingCallback:
        return self.__replacing_callback

    @replacing_callback.setter
    def replacing_callback(self, value: IReplacingCallback) -> None:
        self.__replacing_callback = value

    @property
    def smart_paragraph_break_replacement(self) -> bool:
        return self.__smart_paragraph_break_replacement

    @smart_paragraph_break_replacement.setter
    def smart_paragraph_break_replacement(self, value: bool) -> None:
        self.__smart_paragraph_break_replacement = value

    @property
    def use_legacy_order(self) -> bool:
        return self.__use_legacy_order

    @use_legacy_order.setter
    def use_legacy_order(self, value: bool) -> None:
        self.__use_legacy_order = value

    @property
    def use_substitutions(self) -> bool:
        return self.__use_substitutions

    @use_substitutions.setter
    def use_substitutions(self, value: bool) -> None:
        self.__use_substitutions = value


from inspect import getattr_static as _static

FindReplaceOptions.__init__ = _api.keywords(_static(FindReplaceOptions, '__init__'), False, [[], ['direction'], ['replacingCallback'], ['direction', 'replacingCallback']])
