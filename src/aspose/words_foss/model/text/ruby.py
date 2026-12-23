from __future__ import annotations
import copy

from aspose.foundation.base.language import Language
from aspose.words_foss.model.formatting.icomplexattr import IComplexAttr
from aspose.words_foss.model.text.run import Run
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.text.rubyalignment import RubyAlignment
    from aspose.words_foss.model.text.rubychunk import RubyChunk
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    RubyAlignment = _lazy_import(globals(), 'RubyAlignment', 'aspose.words_foss.model.text.rubyalignment', 'RubyAlignment')
    RubyChunk = _lazy_import(globals(), 'RubyChunk', 'aspose.words_foss.model.text.rubychunk', 'RubyChunk')


def _wrap32(value: int) -> int:
    return ((value + 0x80000000) & 0xFFFFFFFF) - 0x80000000


def _mix(hash_code: int, value: int) -> int:
    return _wrap32(_wrap32(hash_code * 397) ^ value)


def _u16_len(text: str) -> int:
    return len(text.encode("utf-16-le", "surrogatepass")) // 2


def _u16_substring(text: str, start: int, length: int) -> str:
    units = text.encode("utf-16-le", "surrogatepass")
    return units[2 * start:2 * (start + length)].decode("utf-16-le", "surrogatepass")


class Ruby(IComplexAttr):
    __max_length: int = 30

    def __init__(self) -> None:
        from aspose.words_foss.model.text.rubychunkcollection import RubyChunkCollection

        self.Alignment: RubyAlignment = RubyAlignment(0)
        self.TopSize: int = 0
        self.BaseSize: int = 0
        self.Distance: int = 0
        self.Language: Language = Language(0)
        self.__top: "RubyChunkCollection" = RubyChunkCollection()
        self.__base: "RubyChunkCollection" = RubyChunkCollection()

    @property
    def base(self) -> "RubyChunkCollection":
        return self.__base

    @property
    def top(self) -> "RubyChunkCollection":
        return self.__top

    @property
    def is_inherited_complex_attr(self) -> bool:
        return False

    def clone(self) -> "Ruby":
        cloned_ruby = copy.copy(self)
        cloned_ruby.__top = self.top.clone()
        cloned_ruby.__base = self.base.clone()
        return cloned_ruby

    def cut_to_max_length(self) -> str:
        max_length = self.__max_length
        base_text = self.__base.text
        top_text = self.__top.text
        if _u16_len(base_text) <= max_length and _u16_len(top_text) <= max_length:
            return ""

        new_top = top_text
        new_base = base_text
        count = 0
        if _u16_len(base_text) > max_length:
            count = _u16_len(base_text) - max_length
            # Move extra characters to the end of Top string.
            new_top = new_top + _u16_substring(base_text, 0, count)
            new_base = _u16_substring(base_text, count, _u16_len(base_text) - count)

        if _u16_len(new_top) > max_length:
            count = _u16_len(new_top) - max_length

        extra_run = _u16_substring(new_top, 0, count)
        new_top = _u16_substring(new_top, count, _u16_len(new_top) - count)

        new_top_chunk = RubyChunk()
        new_top_chunk.Text = new_top
        new_top_chunk.RunPr = self.__top[0].RunPr

        new_base_chunk = RubyChunk()
        new_base_chunk.Text = new_base
        new_base_chunk.RunPr = self.__base[0].RunPr

        self.__top.clear()
        self.__base.clear()

        self.__top.add(new_top_chunk)
        self.__base.add(new_base_chunk)

        return extra_run

    def deep_clone_complex_attr(self) -> IComplexAttr:
        return self.clone()

    def get_hash_code(self) -> int:
        hash_code = int(self.Alignment)
        hash_code = _mix(hash_code, self.TopSize)
        hash_code = _mix(hash_code, self.BaseSize)
        hash_code = _mix(hash_code, self.Distance)
        hash_code = _mix(hash_code, int(self.Language))

        for chunk in self.__top:
            hash_code = _mix(hash_code, chunk.get_hash_code())

        for chunk in self.__base:
            hash_code = _mix(hash_code, chunk.get_hash_code())

        return hash_code

    def __hash__(self) -> int:
        return self.get_hash_code()

    def get_text(self) -> str:
        return f"{self.__base.text}({self.__top.text})"

    def validate(self, rubyRun: Run) -> None:
        from aspose.words_foss.model.validation.rubyconverter import RubyConverter

        extra_run = self.cut_to_max_length()

        # Create extra run if needed.
        if len(extra_run) > 0:
            new_run = Run(
                rubyRun.document,
                extra_run,
                attrcollectionextension.clone(rubyRun.run_pr),
            )
            new_run.run_pr.remove(fontattr.Ruby)
            rubyRun.insert_previous(new_run)

        # Word converts ruby back to an equation field under some conditions;
        # guard the EQ keyword as the C# does.
        if "EQ" in self.top.text:
            field_nodes = RubyConverter.convert_to_field_nodes(rubyRun)
            for field_node in field_nodes:
                rubyRun.insert_previous(field_node)

            rubyRun.remove()