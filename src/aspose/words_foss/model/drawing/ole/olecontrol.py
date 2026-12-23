from __future__ import annotations
import typing
from typing import overload

from aspose.words_foss.model.drawing.ole.core.iembeddedobject import IEmbeddedObject
from typing import TYPE_CHECKING  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.ss.memorystorage import MemoryStorage
    from aspose.words_foss.rw.ole.ole2.clipboardformat import ClipboardFormat
    from aspose.words_foss.rw.ole.ole2.compobjstream import CompObjStream
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter
    from aspose.words_foss.model.formatting.ishapeattrsource import IShapeAttrSource
    from aspose.words_foss.rw.ole.ole2.objinfostream import ObjInfoStream
    from aspose.words_foss.rw.ole.ole2.ocxnamestream import OcxNameStream
    from aspose.words_foss.rw.ole.ole2.odtpersist1 import OdtPersist1
    from aspose.words_foss.model.document.uniqueidmanager import UniqueIdManager
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    MemoryStorage = _lazy_import(globals(), 'MemoryStorage', 'aspose.foundation.ss.memorystorage', 'MemoryStorage')
    CompObjStream = _lazy_import(globals(), 'CompObjStream', 'aspose.words_foss.rw.ole.ole2.compobjstream', 'CompObjStream')
    ObjInfoStream = _lazy_import(globals(), 'ObjInfoStream', 'aspose.words_foss.rw.ole.ole2.objinfostream', 'ObjInfoStream')
    OcxNameStream = _lazy_import(globals(), 'OcxNameStream', 'aspose.words_foss.rw.ole.ole2.ocxnamestream', 'OcxNameStream')
    OdtPersist1 = _lazy_import(globals(), 'OdtPersist1', 'aspose.words_foss.rw.ole.ole2.odtpersist1', 'OdtPersist1')
    UniqueIdManager = _lazy_import(globals(), 'UniqueIdManager', 'aspose.words_foss.model.document.uniqueidmanager', 'UniqueIdManager')
if TYPE_CHECKING:
    from aspose.words_foss.rw.ole.activex.forms2.checkboxcontrol import CheckBoxControl
    from aspose.words_foss.model.drawing.ole.forms2olecontrol import Forms2OleControl
    from aspose.words_foss.rw.ole.activex.forms2.optionbuttoncontrol import OptionButtonControl
    from aspose.words_foss.rw.ole.activex.forms2.textboxcontrol import TextBoxControl


class OleControl(IEmbeddedObject):
    HtmlOptionClsid: str = "5512d118-5cc6-11cf-8d67-00aa00bdce1d"
    _html_select_clsid: str = "5512d122-5cc6-11cf-8d67-00aa00bdce1d"
    _html_submit_button_clsid: str = "5512d110-5cc6-11cf-8d67-00aa00bdce1d"
    _html_hidden_clsid: str = "5512d11c-5cc6-11cf-8d67-00aa00bdce1d"
    _html_text_clsid: str = "5512d11a-5cc6-11cf-8d67-00aa00bdce1d"
    _option_button_control_clsid: str = "8bd21d50-ec42-11ce-9e0d-00aa006002f3"
    _label_control_clsid: str = "978c9e23-d4b0-11ce-bf2d-00aa003f40d0"
    _text_box_control_clsid: str = "8bd21d10-ec42-11ce-9e0d-00aa006002f3"
    _check_box_control_clsid: str = "8bd21d40-ec42-11ce-9e0d-00aa006002f3"
    _toggle_button_control_clsid: str = "8bd21d60-ec42-11ce-9e0d-00aa006002f3"
    _spin_button_control_clsid: str = "79176fb0-b7f2-11ce-97ef-00aa006d2776"
    _combo_box_control_clsid: str = "8bd21d30-ec42-11ce-9e0d-00aa006002f3"
    _command_button_control_clsid: str = "d7053240-ce69-11cd-a777-00dd01143c57"
    _image_control_clsid: str = "4c599241-6926-101b-9992-00000b65c6f9"
    _scroll_bar_control_clsid: str = "dfd181e0-5e2f-11ce-a449-00aa004a803d"
    _tab_strip_control_clsid: str = "eae50eb0-4a62-11ce-bed6-00aa00611080"
    _list_box_control_clsid: str = "8bd21d20-ec42-11ce-9e0d-00aa006002f3"
    _form_control_clsid: str = "c62a69f0-16dc-11ce-9e98-00aa00574a4f"
    _frame_control_clsid: str = "6e182020-f460-11ce-9bcd-00aa00608e01"
    _multi_page_control_clsid: str = "46e31370-3f7a-11ce-bed6-00aa00611080"

    def __init__(self, name: str) -> None:
        self.__name: str = name
        self.__id: int = UniqueIdManager.generate_integer()
        self.__parent_ole_object_data: MemoryStorage | None = None

    def add_comp_obj_stream(self, oleData: MemoryStorage) -> None:
        comp_obj_stream = CompObjStream()
        comp_obj_stream.prog_id = self.prog_id
        comp_obj_stream.clsid = self.clsid_virtual
        comp_obj_stream.user_type = self.user_type
        comp_obj_stream.ansi_clipboard_format = self.clipboard_format
        comp_obj_stream.write(oleData)

    @property
    def clipboard_format(self) -> ClipboardFormat:
        return None

    @property
    def clsid_internal(self) -> str:
        return self.clsid_virtual

    @property
    def clsid_virtual(self) -> str:
        return "00000000-0000-0000-0000-000000000000"

    @staticmethod
    def create(storage: MemoryStorage) -> 'OleControl':
        from aspose.words_foss.model.drawing.ole.core.htmloptionolecontrol import HtmlOptionOleControl
        from aspose.words_foss.model.drawing.ole.core.htmlolecontrol import HtmlOleControl
        from aspose.words_foss.rw.ole.activex.forms2.optionbuttoncontrol import OptionButtonControl
        from aspose.words_foss.rw.ole.activex.forms2.labelcontrol import LabelControl
        from aspose.words_foss.rw.ole.activex.forms2.textboxcontrol import TextBoxControl
        from aspose.words_foss.rw.ole.activex.forms2.checkboxcontrol import CheckBoxControl
        from aspose.words_foss.rw.ole.activex.forms2.togglebuttoncontrol import ToggleButtonControl
        from aspose.words_foss.rw.ole.activex.forms2.spinbuttoncontrol import SpinButtonControl
        from aspose.words_foss.rw.ole.activex.forms2.comboboxcontrol import ComboBoxControl
        from aspose.words_foss.rw.ole.activex.forms2.commandbuttoncontrol import CommandButtonControl
        from aspose.words_foss.rw.ole.activex.forms2.imagecontrol import ImageControl
        from aspose.words_foss.rw.ole.activex.forms2.scrollbarcontrol import ScrollBarControl
        from aspose.words_foss.rw.ole.activex.forms2.tabstripcontrol import TabStripControl
        from aspose.words_foss.rw.ole.activex.forms2.listboxcontrol import ListBoxControl
        from aspose.words_foss.rw.ole.activex.forms2.formcontrol import FormControl
        from aspose.words_foss.rw.ole.activex.forms2.framecontrol import FrameControl
        from aspose.words_foss.rw.ole.activex.forms2.multipagecontrol import MultiPageControl

        if not OleControl.is_ole_control(storage):
            return None

        name = OleControl.get_name(storage)
        clsid = storage.clsid.lower()
        factories = {
            OleControl.HtmlOptionClsid: HtmlOptionOleControl,
            OleControl._html_select_clsid: HtmlOleControl,
            OleControl._html_submit_button_clsid: HtmlOleControl,
            OleControl._html_hidden_clsid: HtmlOleControl,
            OleControl._html_text_clsid: HtmlOleControl,
            OleControl._option_button_control_clsid: OptionButtonControl,
            OleControl._label_control_clsid: LabelControl,
            OleControl._text_box_control_clsid: TextBoxControl,
            OleControl._check_box_control_clsid: CheckBoxControl,
            OleControl._toggle_button_control_clsid: ToggleButtonControl,
            OleControl._spin_button_control_clsid: SpinButtonControl,
            OleControl._combo_box_control_clsid: ComboBoxControl,
            OleControl._command_button_control_clsid: CommandButtonControl,
            OleControl._image_control_clsid: ImageControl,
            OleControl._scroll_bar_control_clsid: ScrollBarControl,
            OleControl._tab_strip_control_clsid: TabStripControl,
            OleControl._list_box_control_clsid: ListBoxControl,
            OleControl._form_control_clsid: FormControl,
            OleControl._frame_control_clsid: FrameControl,
            OleControl._multi_page_control_clsid: MultiPageControl,
        }
        ole_control = factories.get(clsid, OleControl)(name)
        ole_control.read(storage)
        return ole_control

    def get_extension_for_user(self, progId: str) -> str:
        return ""

    def get_file_name_for_user(self) -> str:
        return ""

    # A static overload and an instance one share this def: `self` is the
    # instance in x.get_name(), the first argument in OleControl.get_name(arg).
    @overload
    @staticmethod
    def get_name(storage: MemoryStorage, /) -> str: ...
    @overload
    @staticmethod
    def get_name(self) -> str: ...
    def get_name(storage: MemoryStorage = ..., /) -> str:
        if isinstance(storage, OleControl):
            return storage.__name
        ocx_name = OcxNameStream.read(storage)
        return ocx_name.value if ocx_name is not None else ""

    def get_ole_object(self) -> 'OleObject':
        from aspose.words_foss.model.drawing.ole.core.oleobject import OleObject

        if self.__parent_ole_object_data is not None:
            # As there exists memory storage of the parent OleObject, then this is unparsed OleControl.
            # For the moment, only Name can be changed in such controls.
            ocx_name = OcxNameStream(self.name)
            ocx_name.write(self.__parent_ole_object_data)
            return OleObject(self.__parent_ole_object_data)

        storage = MemoryStorage(self.clsid_virtual)
        self.add_comp_obj_stream(storage)

        # ObjInfo and OcxName streams are written for every format here.
        obj_info = ObjInfoStream.default_control()
        obj_info.write(storage)

        ocx_name = OcxNameStream(self.name)
        ocx_name.write(storage)

        self.write(storage)

        return OleObject(storage)

    @property
    def id(self) -> int:
        return self.__id

    @id.setter
    def id(self, value: int) -> None:
        self.__id = value

    @property
    def is_empty(self) -> bool:
        return False

    @staticmethod
    def is_forms_2_ole_clsid(clsid: str) -> bool:
        upper = clsid.upper()
        return any(
            upper == known.upper()
            for known in (
                OleControl._option_button_control_clsid,
                OleControl._label_control_clsid,
                OleControl._text_box_control_clsid,
                OleControl._check_box_control_clsid,
                OleControl._toggle_button_control_clsid,
                OleControl._spin_button_control_clsid,
                OleControl._combo_box_control_clsid,
                OleControl._command_button_control_clsid,
                OleControl._image_control_clsid,
                OleControl._scroll_bar_control_clsid,
                OleControl._tab_strip_control_clsid,
                OleControl._list_box_control_clsid,
                OleControl._form_control_clsid,
                OleControl._frame_control_clsid,
                OleControl._multi_page_control_clsid,
            )
        )

    @property
    def is_forms_2_ole_control(self) -> bool:
        return OleControl.is_forms_2_ole_clsid(self.clsid_virtual)

    @property
    def is_forms_2_ole_control_internal(self) -> bool:
        return self.is_forms_2_ole_control

    @staticmethod
    def is_ole_control(storage: MemoryStorage) -> bool:
        obj_info = ObjInfoStream.read(storage)
        return (obj_info is not None) and ((obj_info.flags_1 & OdtPersist1.Ocx) != 0)

    @property
    def name(self) -> str:
        return self.__name

    @name.setter
    def name(self, value: str) -> None:
        argumentutil.check_has_chars(value, "Name")
        self.__name = value

    @property
    def prog_id(self) -> str:
        return ""

    @overload
    def read(self, storage: MemoryStorage, /) -> None: ...
    @overload
    def read(self, reader: BinaryReader, /) -> None: ...
    def read(self, storage: MemoryStorage | BinaryReader, /) -> None:
        if isinstance(storage, MemoryStorage):
            self.__parent_ole_object_data = storage

    def save_for_user(self, stream: typing.IO[bytes], attrSource: IShapeAttrSource) -> None:
        # Nothing to do.
        pass

    @property
    def user_type(self) -> str:
        return ""

    @overload
    def write(self, writer: BinaryWriter, /) -> int: ...
    @overload
    def write(self, storage: MemoryStorage, /) -> None: ...
    def write(self, writer: BinaryWriter | MemoryStorage, /) -> int | None:
        if isinstance(writer, MemoryStorage):
            return None
        return 0

    is_forms2_ole_control = is_forms_2_ole_control

    def as_check_box_control(self) -> 'CheckBoxControl':
        """This object as CheckBoxControl, None if it is not one."""
        from aspose.words_foss.rw.ole.activex.forms2.checkboxcontrol import CheckBoxControl
        return self if isinstance(self, CheckBoxControl) else None

    def as_forms2_ole_control(self) -> 'Forms2OleControl':
        """This object as Forms2OleControl, None if it is not one."""
        from aspose.words_foss.model.drawing.ole.forms2olecontrol import Forms2OleControl
        return self if isinstance(self, Forms2OleControl) else None

    def as_option_button_control(self) -> 'OptionButtonControl':
        """This object as OptionButtonControl, None if it is not one."""
        from aspose.words_foss.rw.ole.activex.forms2.optionbuttoncontrol import OptionButtonControl
        return self if isinstance(self, OptionButtonControl) else None

    def as_text_box_control(self) -> 'TextBoxControl':
        """This object as TextBoxControl, None if it is not one."""
        from aspose.words_foss.rw.ole.activex.forms2.textboxcontrol import TextBoxControl
        return self if isinstance(self, TextBoxControl) else None
