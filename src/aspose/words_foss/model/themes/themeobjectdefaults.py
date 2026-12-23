from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from aspose.words_foss.model.themes.defaultshapedefinition import DefaultShapeDefinition


class ThemeObjectDefaults:
    def __init__(self) -> None:
        self.__shape_defaults: "DefaultShapeDefinition" = None
        self.__line_defaults: "DefaultShapeDefinition" = None
        self.__text_defaults: "DefaultShapeDefinition" = None

    @property
    def line_defaults(self) -> "DefaultShapeDefinition":
        return self.__line_defaults

    @line_defaults.setter
    def line_defaults(self, value: "DefaultShapeDefinition") -> None:
        self.__line_defaults = value

    @property
    def shape_defaults(self) -> "DefaultShapeDefinition":
        return self.__shape_defaults

    @shape_defaults.setter
    def shape_defaults(self, value: "DefaultShapeDefinition") -> None:
        self.__shape_defaults = value

    @property
    def text_defaults(self) -> "DefaultShapeDefinition":
        return self.__text_defaults

    @text_defaults.setter
    def text_defaults(self, value: "DefaultShapeDefinition") -> None:
        self.__text_defaults = value