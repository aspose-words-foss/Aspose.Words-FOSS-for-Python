class BarcodeParameters:

    def __init__(self) -> None:
        self.__add_start_stop_char = False
        self.__background_color = None
        self.__barcode_type = None
        self.__barcode_value = None
        self.__case_code_style = None
        self.__display_text = False
        self.__error_correction_level = None
        self.__facing_identification_mark = None
        self.__fix_check_digit = False
        self.__foreground_color = None
        self.__is_bookmark = False
        self.__is_us_postal_address = False
        self.__pos_code_style = None
        self.__postal_address = None
        self.__scaling_factor = None
        self.__symbol_height = None
        self.__symbol_rotation = None

    @property
    def add_start_stop_char(self) -> bool:
        return self.__add_start_stop_char

    @add_start_stop_char.setter
    def add_start_stop_char(self, value: bool) -> None:
        self.__add_start_stop_char = value

    @property
    def background_color(self) -> str:
        return self.__background_color

    @background_color.setter
    def background_color(self, value: str) -> None:
        self.__background_color = value

    @property
    def barcode_type(self) -> str:
        return self.__barcode_type

    @barcode_type.setter
    def barcode_type(self, value: str) -> None:
        self.__barcode_type = value

    @property
    def barcode_value(self) -> str:
        return self.__barcode_value

    @barcode_value.setter
    def barcode_value(self, value: str) -> None:
        self.__barcode_value = value

    @property
    def case_code_style(self) -> str:
        return self.__case_code_style

    @case_code_style.setter
    def case_code_style(self, value: str) -> None:
        self.__case_code_style = value

    @property
    def display_text(self) -> bool:
        return self.__display_text

    @display_text.setter
    def display_text(self, value: bool) -> None:
        self.__display_text = value

    @property
    def error_correction_level(self) -> str:
        return self.__error_correction_level

    @error_correction_level.setter
    def error_correction_level(self, value: str) -> None:
        self.__error_correction_level = value

    @property
    def facing_identification_mark(self) -> str:
        return self.__facing_identification_mark

    @facing_identification_mark.setter
    def facing_identification_mark(self, value: str) -> None:
        self.__facing_identification_mark = value

    @property
    def fix_check_digit(self) -> bool:
        return self.__fix_check_digit

    @fix_check_digit.setter
    def fix_check_digit(self, value: bool) -> None:
        self.__fix_check_digit = value

    @property
    def foreground_color(self) -> str:
        return self.__foreground_color

    @foreground_color.setter
    def foreground_color(self, value: str) -> None:
        self.__foreground_color = value

    @property
    def is_bookmark(self) -> bool:
        return self.__is_bookmark

    @is_bookmark.setter
    def is_bookmark(self, value: bool) -> None:
        self.__is_bookmark = value

    @property
    def is_us_postal_address(self) -> bool:
        return self.__is_us_postal_address

    @is_us_postal_address.setter
    def is_us_postal_address(self, value: bool) -> None:
        self.__is_us_postal_address = value

    @property
    def pos_code_style(self) -> str:
        return self.__pos_code_style

    @pos_code_style.setter
    def pos_code_style(self, value: str) -> None:
        self.__pos_code_style = value

    @property
    def postal_address(self) -> str:
        return self.__postal_address

    @postal_address.setter
    def postal_address(self, value: str) -> None:
        self.__postal_address = value

    @property
    def scaling_factor(self) -> str:
        return self.__scaling_factor

    @scaling_factor.setter
    def scaling_factor(self, value: str) -> None:
        self.__scaling_factor = value

    @property
    def symbol_height(self) -> str:
        return self.__symbol_height

    @symbol_height.setter
    def symbol_height(self, value: str) -> None:
        self.__symbol_height = value

    @property
    def symbol_rotation(self) -> str:
        return self.__symbol_rotation

    @symbol_rotation.setter
    def symbol_rotation(self, value: str) -> None:
        self.__symbol_rotation = value