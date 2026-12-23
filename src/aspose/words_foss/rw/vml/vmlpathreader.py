from __future__ import annotations

import unicodedata
from enum import IntEnum

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.model.drawing.core.pathinfo import PathInfo
    from aspose.words_foss.model.drawing.core.pathpoint import PathPoint
    from aspose.words_foss.model.drawing.core.pathtype import PathType
    from aspose.words_foss.model.drawing.core.pathvalue import PathValue
    from aspose.words_foss.rw.vml.vmlenum import vml_to_path_type
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    PathInfo = _lazy_import(globals(), 'PathInfo', 'aspose.words_foss.model.drawing.core.pathinfo', 'PathInfo')
    PathPoint = _lazy_import(globals(), 'PathPoint', 'aspose.words_foss.model.drawing.core.pathpoint', 'PathPoint')
    PathType = _lazy_import(globals(), 'PathType', 'aspose.words_foss.model.drawing.core.pathtype', 'PathType')
    PathValue = _lazy_import(globals(), 'PathValue', 'aspose.words_foss.model.drawing.core.pathvalue', 'PathValue')
    vml_to_path_type = _lazy_import(globals(), 'vml_to_path_type', 'aspose.words_foss.rw.vml.vmlenum', 'vml_to_path_type')


class VmlPathReader:
    class PathParserState(IntEnum):
        Restart = 0
        Command = 1
        Ref = 2
        Number = 3

        @classmethod
        def _missing_(cls, value):
            if not isinstance(value, int):
                return None
            member = int.__new__(cls, value)
            member._name_ = str(value)
            member._value_ = value
            return member

    def __init__(self, path: str) -> None:
        self.__builder: StringBuilder = StringBuilder()
        self.__commands: list[PathInfo] = []
        self.__coords: list[PathValue] = []
        self.__path_infos: list[PathInfo] = []
        self.__points: list[PathPoint] = []
        self.__cur_command_coord_count: int = 0
        self.__is_cur_comment_relative: bool = False
        self.__last_x: int = 0
        self.__last_y: int = 0

        self.parse_path(path.lower())

        # Build final array of path infos.
        self.__path_infos = list(self.__commands)

        # Build final array of points.
        self.__points = [
            PathPoint(self.__coords[2 * i], self.__coords[2 * i + 1])
            for i in range(len(self.__coords) // 2)
        ]

    @staticmethod
    def get_path_type(value: str) -> PathType:
        if value == "r":
            # Relative line to. Both relative and absolute commands get converted to absolute.
            return PathType.LineTo
        if value == "v":
            # Relative curve to. Both relative and absolute commands get converted to absolute.
            return PathType.CurveTo
        if value == "t":
            # Relative move to. Both relative and absolute commands get converted to absolute.
            return PathType.MoveTo
        return vml_to_path_type(value)

    @staticmethod
    def get_segment_count(pathInfo: PathInfo, pointCount: int) -> int:
        if pathInfo.path_type == PathType.Close:
            # This command seems to be a special case. It has no points, but segment count must be 1.
            return 1
        points_per_segment = pathInfo.get_points_per_segment()
        if points_per_segment > 0:
            # C# integer division truncates toward zero.
            quotient = abs(pointCount) // points_per_segment
            return quotient if pointCount >= 0 else -quotient
        return 0

    def handle_path_command(self) -> None:
        # Update the segment count of the previous command
        # according to the accumulated number of coordinates.
        if len(self.__commands) > 0:
            prev_path_info = self.__commands[len(self.__commands) - 1]
            self.__commands[len(self.__commands) - 1] = PathInfo(
                prev_path_info.path_type,
                self.get_segment_count(prev_path_info, self.__cur_command_coord_count // 2),
            )

        value = self.__builder.to_string()
        self.__builder.length = 0

        # Create and add a new path info object. Segment count is not known at this stage yet.
        path_info = PathInfo(self.get_path_type(value), 0)
        self.__commands.append(path_info)

        self.__is_cur_comment_relative = self.is_path_command_relative(value)
        self.__cur_command_coord_count = 0

    def handle_path_end(self, state: VmlPathReader.PathParserState) -> None:
        states = VmlPathReader.PathParserState
        # The path can end without 'e'; then the last number is a path value, not a command.
        if state == states.Ref or state == states.Number:
            self.handle_path_value()
            # WORDSNET-5188(part2): a path ending with a value gets an explicit 'e' at the end.
            self.__builder.append("e")
        elif state == states.Command or state == states.Restart:
            # Do nothing.
            pass
        else:
            pass

        # Flush the last one.
        self.handle_path_command()

    def handle_path_value(self) -> None:
        value = self.__builder.to_string()
        self.__builder.length = 0

        path_value = self.parse_path_value(value)

        # An odd number of coordinates so far means the current value is a Y value.
        is_y_coord = mathutil.is_odd(self.__cur_command_coord_count)

        if self.__is_cur_comment_relative:
            # Relative coordinates are translated to absolute ones.
            # The last point is not updated when processing a relative command.
            if is_y_coord:
                path_value = PathValue(path_value.value + self.__last_y)
            else:
                path_value = PathValue(path_value.value + self.__last_x)
        else:
            if is_y_coord:
                self.__last_y = path_value.value
            else:
                self.__last_x = path_value.value

        self.__coords.append(path_value)
        self.__cur_command_coord_count += 1

    @staticmethod
    def is_path_command(value: str) -> bool:
        return VmlPathReader.get_path_type(value) != PathType.Unknown

    @staticmethod
    def is_path_command_relative(value: str) -> bool:
        if value == "r" or value == "v" or value == "t":
            return True
        return False

    def parse_path(self, path: str) -> None:
        # State machine: the first character must be a command.
        states = VmlPathReader.PathParserState
        state = states.Command

        for c in path:
            if ord(c) > 0xFFFF:
                # C# reads UTF-16 units: a surrogate is neither a digit, a lower-case letter
                # nor a command, so it is ignored like any other unexpected character.
                c = "\ud800"
            category = unicodedata.category(c)

            if category == "Nd" or c == "-":
                # Char.IsDigit(c) or '-'
                if state == states.Restart:
                    state = states.Number
                elif state == states.Command:
                    self.handle_path_command()
                    state = states.Number
                elif state == states.Ref or state == states.Number:
                    # Keep accumulating.
                    pass
                else:
                    pass
                self.__builder.append(c)

            elif category == "Ll":
                # Char.IsLower(c)
                if state == states.Restart:
                    self.handle_path_value()
                elif state == states.Command:
                    if self.is_path_command(self.__builder.to_string()):
                        self.handle_path_command()
                elif state == states.Ref or state == states.Number:
                    self.handle_path_value()
                else:
                    pass
                state = states.Command
                self.__builder.append(c)

            elif c == ",":
                if state == states.Command:
                    self.handle_path_command()
                elif state == states.Ref or state == states.Number:
                    # Do nothing, the value below is handled after the chain.
                    pass
                elif state == states.Restart:
                    # Do nothing.
                    pass
                else:
                    pass
                self.handle_path_value()
                state = states.Restart

            elif c == "@":
                if state == states.Command:
                    self.handle_path_command()
                elif state == states.Ref or state == states.Number:
                    self.handle_path_value()
                elif state == states.Restart:
                    # Do nothing.
                    pass
                else:
                    pass
                state = states.Ref
                self.__builder.append(c)

            elif c == " " or c == "\r" or c == "\n":
                # Whitespace is ignored, as MSWord does.
                pass

            else:
                pass

        self.handle_path_end(state)

    @staticmethod
    def parse_path_value(value: str) -> PathValue:
        if stringutil.has_chars(value):
            is_formula = False
            if value.startswith("@"):
                is_formula = True
                value = value.lstrip("@")
            return PathValue(formatterpal.parse_int(value), is_formula)
        else:
            return PathValue()

    @property
    def path_infos(self) -> list[PathInfo]:
        return self.__path_infos

    @property
    def points(self) -> list[PathPoint]:
        return self.__points