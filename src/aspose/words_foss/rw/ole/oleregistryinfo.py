from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections.auto.stringtoobjdictionary import StringToObjDictionary
    from aspose.words_foss.rw.ole.oleembeddingtype import OleEmbeddingType
    from aspose.words_foss.rw.ole import oleutil
else:
    StringToObjDictionary = _lazy_import(globals(), 'StringToObjDictionary', 'aspose.foundation.collections.auto.stringtoobjdictionary', 'StringToObjDictionary')
    OleEmbeddingType = _lazy_import(globals(), 'OleEmbeddingType', 'aspose.words_foss.rw.ole.oleembeddingtype', 'OleEmbeddingType')
    oleutil = _lazy_import(globals(), 'oleutil', 'aspose.words_foss.rw.ole', 'oleutil')


class OleRegistryInfo:
    PackageClsId: str = "0003000c-0000-0000-c000-000000000046"
    __ole_infos: list[OleRegistryInfo]
    __map_by_file_ext: StringToObjDictionary[OleRegistryInfo]
    __map_by_prog_id: StringToObjDictionary[OleRegistryInfo]
    __map_by_cls_id: StringToObjDictionary[OleRegistryInfo]
    __map_ext_by_cls_id: dict[str, str]
    __package: OleRegistryInfo

    @classmethod
    def _static_init(cls) -> None:
        cls.__ole_infos = []
        cls.__map_by_file_ext = StringToObjDictionary()
        cls.__map_by_prog_id = StringToObjDictionary()
        cls.__map_by_cls_id = StringToObjDictionary()
        cls.__map_ext_by_cls_id = {}

        # Word.12
        cls.add(".docx", "{F4754C9B-64F5-4B40-8AF4-679732AC0607}", "Word.Document.12", "Microsoft Word Document", "docx", OleEmbeddingType.Ole2StreamPackage)
        cls.add(".dotx", "{912ABC52-36E2-4714-8E62-A8B73CA5E390}", "Word.Template.12", "Microsoft Word Template", "dotx", OleEmbeddingType.Ole2StreamPackage)
        cls.add(".docm", "{18A06B6B-2F3F-4E2B-A611-52BE631B2D22}", "Word.DocumentMacroEnabled.12", "Microsoft Word Macro-Enabled Document", "docm", OleEmbeddingType.Ole2StreamPackage)
        cls.add(".dotm", "{8A624388-AA27-43E0-89F8-2A12BFF7BCCD}", "Word.TemplateMacroEnabled.12", "Microsoft Word Macro-Enabled Template", "dotm", OleEmbeddingType.Ole2StreamPackage)

        # Word.8
        cls.add(".doc", "{00020906-0000-0000-C000-000000000046}", "Word.Document.8", "Microsoft Word 97 - 2003 Document", "doc", OleEmbeddingType.Ole2Storage)
        cls.add(".dot", "{00020906-0000-0000-C000-000000000046}", "Word.Template.8", "Microsoft Word 97 - 2003 Template", "dot", OleEmbeddingType.Ole2Storage)

        # Excel.12
        cls.add(".xlsx", "{00020830-0000-0000-C000-000000000046}", "Excel.Sheet.12", "Microsoft Excel Worksheet", "xlsx", OleEmbeddingType.Ole2StreamPackage)
        cls.add(".xlsb", "{00020833-0000-0000-C000-000000000046}", "Excel.SheetBinaryMacroEnabled.12", "Microsoft Excel Binary Worksheet", "xlsb", OleEmbeddingType.Ole2StreamPackage)
        cls.add(".xlsm", "{00020832-0000-0000-C000-000000000046}", "Excel.SheetMacroEnabled.12", "Microsoft Excel Macro-Enabled Worksheet", "xlsm", OleEmbeddingType.Ole2StreamPackage)
        cls.add(".xltx", "{00020830-0000-0000-C000-000000000046}", "Excel.Template", "Microsoft Excel Template", "xltx", OleEmbeddingType.Ole2StreamPackage)
        cls.add(".xltm", "{00020832-0000-0000-C000-000000000046}", "Excel.TemplateMacroEnabled", "Microsoft Excel Macro-Enabled Template", "xltm", OleEmbeddingType.Ole2StreamPackage)

        # Excel.8
        cls.add(".xls", "{00020820-0000-0000-C000-000000000046}", "Excel.Sheet.8", "Microsoft Excel 97-2003 Worksheet", "xls", OleEmbeddingType.Ole2Storage)
        cls.add(".xlt", "{00020820-0000-0000-C000-000000000046}", "Excel.Template.8", "Microsoft Excel Template", "xlt", OleEmbeddingType.Ole2Storage)

        # OpenDocument
        cls.add(".odp", "{C282417B-2662-44B8-8A94-3BFF61C50900}", "PowerPoint.OpenDocumentPresentation.12", "OpenDocument Presentation", "odp", OleEmbeddingType.Ole2StreamEmbeddedOdf)
        cls.add(".ods", "{EABCECDB-CC1C-4A6F-B4E3-7F888A5ADFC8}", "Excel.OpenDocumentSpreadsheet.12", "OpenDocument Spreadsheet", "ods", OleEmbeddingType.Ole2StreamEmbeddedOdf)
        cls.add(".odt", "{1B261B22-AC6A-4E68-A870-AB5080E8687B}", "Word.OpenDocumentText.12", "OpenDocument Text", "odt", OleEmbeddingType.Ole2StreamEmbeddedOdf)

        # PowerPoint.12
        cls.add(".potx", "{75D01070-1234-44E9-82F6-DB5B39A47C13}", "PowerPoint.Template.12", "Microsoft PowerPoint Template", "potx", OleEmbeddingType.Ole2StreamPackage)
        cls.add(".potm", "{AA14F9C9-62B5-4637-8AC4-8F25BF29D5A7}", "PowerPoint.TemplateMacroEnabled.12", "Microsoft PowerPoint Macro-Enabled Design Template", "potm", OleEmbeddingType.Ole2StreamPackage)
        cls.add(".pptx", "{CF4F55F4-8F87-4D47-80BB-5808164BB3F8}", "PowerPoint.Show.12", "Microsoft PowerPoint Presentation", "pptx", OleEmbeddingType.Ole2StreamPackage)
        cls.add(".pptm", "{DC020317-E6E2-4A62-B9FA-B3EFE16626F4}", "PowerPoint.ShowMacroEnabled.12", "Microsoft PowerPoint Macro-Enabled Presentation", "pptm", OleEmbeddingType.Ole2StreamPackage)
        cls.add(".ppsx", "{CF4F55F4-8F87-4D47-80BB-5808164BB3F8}", "PowerPoint.SlideShow.12", "Microsoft PowerPoint Slide Show", "ppsx", OleEmbeddingType.Ole2StreamPackage)
        cls.add(".ppsm", "{DC020317-E6E2-4A62-B9FA-B3EFE16626F4}", "PowerPoint.SlideShowMacroEnabled.12", "Microsoft PowerPoint Macro-Enabled Slide Show", "ppsm", OleEmbeddingType.Ole2StreamPackage)

        # AM Couldn't find how to get this file so use OLE Packager embedding mode for a while.
        cls.add(".sldx", "{048EB43E-2059-422F-95E0-557DA96038AF}", "PowerPoint.Slide.12", "Microsoft PowerPoint Slide", "sldx", OleEmbeddingType.Ole1Package)
        cls.add(".sldm", "{3C18EAE4-BC25-4134-B7DF-1ECA1337DDDC}", "PowerPoint.SlideMacroEnabled.12", "Microsoft PowerPoint Macro-Enabled Slide", "sldx", OleEmbeddingType.Ole1Package)

        # PowerPoint.8
        cls.add(".ppt", "{64818D10-4F9B-11CF-86EA-00AA00B929E8}", "PowerPoint.Show.8", "Microsoft PowerPoint 97-2003 Presentation", "ppt", OleEmbeddingType.Ole2Storage)
        cls.add(".pot", "{64818D11-4F9B-11CF-86EA-00AA00B929E8}", "PowerPoint.Template.8", "Microsoft PowerPoint 97-2003 Template", "pot", OleEmbeddingType.Ole2Storage)
        cls.add(".pps", "{64818D10-4F9B-11CF-86EA-00AA00B929E8}", "PowerPoint.SlideShow.8", "Microsoft PowerPoint 97-2003 Slide Show", "pps", OleEmbeddingType.Ole2Storage)

        # PDF
        cls.add(".pdf", "{B801CA65-A1FC-11D0-85AD-444553540000}", "AcroExch.Document.7", "Adobe Acrobat Document", "pdf", OleEmbeddingType.Ole2StreamContents)

        # AutoCad
        cls.add(".dwg", "{6a221957-2d85-42a7-8e19-be33950d1deb}", "AutoCAD.Drawing.19", "Autodesk AutoCAD Document", None, OleEmbeddingType.Ole2StreamContents)

        # BMP
        cls.add(".bmp", "{0003000A-0000-0000-C000-000000000046}", "PBrush", "Bitmap Image", "bmp", OleEmbeddingType.Ole1NativeStream)

        # Visio
        cls.add(".vsd", "{00021A14-0000-0000-C000-000000000046}", "Visio.Drawing.11", "Microsoft Visio Document", "vsd", OleEmbeddingType.Ole2Storage)
        cls.add(".vsdx", "{00021a15-0000-0000-c000-000000000046}", "Visio.Drawing.15", "Microsoft Visio Document", "vsd", OleEmbeddingType.Ole2StreamPackage)

        # MS Project
        cls.add(".mpp", "{74b78f3a-c8c8-11d1-be11-00c04fb6faf1}", "MSProject.Project.9", "Microsoft Project 9.0", "mpp", OleEmbeddingType.Ole2Storage)

        cls.add(".html", "{25336920-03F9-11CF-8FD0-00AA00686F13}", "htmlfile", "HTML Document", "html", OleEmbeddingType.Ole1Package)

        # Equation.3
        cls.add(None, "{0002ce02-0000-0000-c000-000000000046}", "Equation.3", "Microsoft Equation 3.0", None, OleEmbeddingType.Ole2StreamEquationNative)

        cls.add(None, "{e4c18d40-1cd5-101c-b325-00aa001f3168}", "OrgPlusWOPX.4", "Organization Chart Add-in for Microsoft Office", "xls", OleEmbeddingType.Ole2Storage)

        # Below object either can't be saved to file or suspicious to be inserted from file.
        # Still they can be inserted from stream using progId.
        cls.add(None, "{64818D11-4F9B-11CF-86EA-00AA00B929E8}", "PowerPoint.Slide.8", "Microsoft PowerPoint 97-2003 Slide", "ppt", OleEmbeddingType.Ole2Storage)
        cls.add("{00030007-0000-0000-C000-000000000046}", "MSDraw", "Microsoft Word Picture")
        cls.add("{0003000B-0000-0000-C000-000000000046}", "Equation", "Microsoft Equation 2.0")
        cls.add("{0003000D-0000-0000-C000-000000000046}", "SoundRec", "")
        cls.add("{0003000E-0000-0000-C000-000000000046}", "MPlayer", "")
        cls.add("{0004c8d8-0000-0000-c000-000000000046}", "WPGraphic21", "")
        cls.add("{EA7BAE70-FB3B-11CD-A903-00AA00510EA3}", "PowerPoint.Show.7", "")
        cls.add("{EA7BAE71-FB3B-11CD-A903-00AA00510EA3}", "PowerPoint.Slide.7", "")
        cls.add("{64818D10-4F9B-11CF-86EA-00AA00B929E8}", "PowerPoint.Wizard.8", "")
        cls.add("{00020900-0000-0000-C000-000000000046}", "Word.Document.6", "")
        cls.add("{00020901-0000-0000-C000-000000000046}", "Word.Picture.6", "")
        cls.add(None, "{00020907-0000-0000-C000-000000000046}", "Word.Picture.8", "Image Microsoft Office Word", None, OleEmbeddingType.Ole2Storage)
        cls.add("{00020906-0000-0000-C000-000000000046}", "Word.RTF.8", "")
        cls.add("{00024500-0000-0000-C000-000000000046}", "Excel.Application.12", "")
        cls.add("{00020811-0000-0000-C000-000000000046}", "Excel.Chart.5", "")
        cls.add(None, "{00020821-0000-0000-C000-000000000046}", "Excel.Chart.8", "Microsoft Excel Chart", "xls", OleEmbeddingType.Ole2Storage)
        cls.add("{00020832-0000-0000-C000-000000000046}", "Excel.CSV", "")
        cls.add("{00020810-0000-0000-C000-000000000046}", "Excel.Sheet.5", "")
        cls.add("{D3E34B21-9D75-101A-8C3D-00AA001A1652}", "Paint.Picture", "")
        cls.add("{448BB771-CFE2-47C4-BCDF-1FBF378E202C}", "opendocument.DrawDocument.1", "")
        cls.add("{73fddc80-aea9-101a-98a7-00aa00374959}", "WordPad.Document.1", "Document WordPad")

        # Special record. It returned if OLE object is unknown.
        cls.__package = OleRegistryInfo(None, cls.PackageClsId, "Package", "OLE Package", oleutil.Packager, OleEmbeddingType.Ole1Package)
        cls.add(cls.__package.FileExt, cls.__package.ClsId, cls.__package.ProgId, cls.__package.UserType, cls.__package.IconName, OleEmbeddingType.Ole1Package)

    def __init__(self, fileExt: str, clsId: str, progId: str, userType: str, iconName: str, embeddingType: OleEmbeddingType) -> None:
        self.ProgId: str = progId
        self.ClsId: str = clsId
        self.UserType: str = userType
        self.FileExt: str = fileExt
        self.IconName: str = iconName
        self.EmbeddingType: OleEmbeddingType = embeddingType

    @overload
    @staticmethod
    def add(clsId: str, progId: str, userType: str, /) -> None: ...
    @overload
    @staticmethod
    def add(fileExt: str, clsId: str, progId: str, userType: str, iconName: str, type: OleEmbeddingType, /) -> None: ...
    @staticmethod
    def add(clsId: str, progId: str, userType: str, userType_4: str = ..., iconName: str = ..., type: OleEmbeddingType = ..., /) -> None:
        if userType_4 is ...:
            file_ext = None
            cls_id = clsId
            prog_id = progId
            user_type = userType
            icon_name = None
            embedding_type = OleEmbeddingType.Ole1Package
        else:
            file_ext = clsId
            cls_id = progId
            prog_id = userType
            user_type = userType_4
            icon_name = iconName
            embedding_type = type

        ole_info = OleRegistryInfo(file_ext, cls_id, prog_id, user_type, icon_name, embedding_type)
        OleRegistryInfo.__ole_infos.append(ole_info)

        # File extension can be null for certain entries.
        if file_ext is not None:
            OleRegistryInfo.__map_by_file_ext.add(file_ext, ole_info)

            # One ClsId can be used for different extensions so we use only the first one.
            cls_id_lower = cls_id.lower()
            if cls_id_lower not in OleRegistryInfo.__map_ext_by_cls_id:
                OleRegistryInfo.__map_ext_by_cls_id[cls_id_lower] = file_ext

        OleRegistryInfo.__map_by_prog_id.add(prog_id, ole_info)
        if not OleRegistryInfo.__map_by_cls_id.contains_key(cls_id):
            OleRegistryInfo.__map_by_cls_id.add(cls_id, ole_info)

    @staticmethod
    def get_by_cls_id(clsId: str) -> OleRegistryInfo:
        formatted_cls_id = "{" + clsId.upper() + "}"
        ole_info = OleRegistryInfo.__map_by_cls_id[formatted_cls_id]
        if ole_info is None:
            return OleRegistryInfo.get_ole_package()
        return ole_info

    @staticmethod
    def get_by_file_ext(fileExt: str) -> OleRegistryInfo:
        ole_info = OleRegistryInfo.__map_by_file_ext[fileExt]
        if ole_info is None:
            ole_info = OleRegistryInfo.get_ole_package()
        return ole_info

    @staticmethod
    def get_by_prog_id(progId: str) -> OleRegistryInfo:
        ole_info = OleRegistryInfo.__map_by_prog_id[progId]
        if ole_info is None:
            ole_info = OleRegistryInfo.get_ole_package()
        return ole_info

    @staticmethod
    def get_cls_id(progId: str) -> str:
        ole_info = OleRegistryInfo.__map_by_prog_id[progId]
        if ole_info is not None:
            return ole_info.ClsId
        return "00000000-0000-0000-0000-000000000000"

    @staticmethod
    def get_extension_by_cls_id(guid: str) -> str:
        cls_id = "{" + guid.lower() + "}"
        if cls_id in OleRegistryInfo.__map_ext_by_cls_id:
            return OleRegistryInfo.__map_ext_by_cls_id[cls_id]
        return ".bin"

    @staticmethod
    def get_ole_package() -> OleRegistryInfo:
        return OleRegistryInfo.__package


OleRegistryInfo._static_init()