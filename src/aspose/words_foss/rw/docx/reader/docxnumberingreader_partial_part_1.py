from __future__ import annotations
from aspose.foundation import _fast_paths
from aspose.words_foss import _fast_numbering
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.docx import docxnumberingenum
    from aspose.words_foss.model.nrx import nrxxmlutil
    from aspose.words_foss.model.styles import styleindex
    from aspose.foundation.collections import dictionaryextension
    from aspose.words_foss.model.lists.listdef import ListDef
    from aspose.words_foss.model.lists.listlevel import ListLevel
    from aspose.words_foss.model.lists.listtype import ListType
    from aspose.words_foss.model.settings.mswordversioncore import MsWordVersionCore
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle
else:
    docxnumberingenum = _lazy_import(globals(), 'docxnumberingenum', 'aspose.words_foss.rw.docx', 'docxnumberingenum')
    nrxxmlutil = _lazy_import(globals(), 'nrxxmlutil', 'aspose.words_foss.model.nrx', 'nrxxmlutil')
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')
    ListDef = _lazy_import(globals(), 'ListDef', 'aspose.words_foss.model.lists.listdef', 'ListDef')
    ListLevel = _lazy_import(globals(), 'ListLevel', 'aspose.words_foss.model.lists.listlevel', 'ListLevel')
    ListType = _lazy_import(globals(), 'ListType', 'aspose.words_foss.model.lists.listtype', 'ListType')
    MsWordVersionCore = _lazy_import(globals(), 'MsWordVersionCore', 'aspose.words_foss.model.settings.mswordversioncore', 'MsWordVersionCore')
    NumberStyle = _lazy_import(globals(), 'NumberStyle', 'aspose.words_foss.model.numbering.numberstyle', 'NumberStyle')


class DocxNumberingReader_partial_part_1:
    @staticmethod
    def contains_abstract_num_id(reader: 'DocxDocumentReaderBase', abstractNumId: int) -> bool:
        return (abstractNumId == 0) and (abstractNumId in reader.abstract_num_id_to_list_def)

    @staticmethod
    def has_overridden_start_at(list: 'List') -> bool:
        for level_override in list.overrides:
            if level_override.IsStartAt:
                return True

        return False

    def read(self, reader: 'DocxDocumentReaderBase') -> None:
        if reader.load_options.skip_formatting:
            return

        xml_reader = reader.switch_to_part_reader_by_rel_type(reader.rel_types.numbering)
        if xml_reader is None:
            return

        while xml_reader.read_child("numbering"):
            tag = xml_reader.local_name
            if tag == "numPicBullet":
                self.read_num_pic_bullet(reader)
            elif tag == "abstractNum":
                self.read_abstract_num(reader)
            elif tag == "num":
                self.read_num(reader)
            elif tag == "numIdMacAtCleanup":
                reader.document.lists.num_id_mac_at_cleanup = xml_reader.read_int_attribute("val", 0)
            else:
                xml_reader.ignore_element()

        reader.restore_part_reader()

    def read_abstract_num(self, reader: 'DocxDocumentReaderBase') -> None:
        if _fast_paths.ENABLED:
            if _fast_numbering.read_abstract_num(self, reader) is not _fast_paths.DECLINED:
                return
        self._read_abstract_num_port(reader)

    def _read_abstract_num_port(self, reader: 'DocxDocumentReaderBase') -> None:
        xml_reader = reader.xml_reader
        doc = reader.document

        abstract_num_id = 0
        lstid_specified = False
        restart_numbering_after_break = False
        lsid = 0
        # Let's default to multiple level for resiliency (in case list type is not specified),
        # but all nine levels are defined.
        list_type = ListType.HybridMultiLevel
        template_code = 0
        name = None
        sti = None

        list_def = None

        while xml_reader.move_to_next_attribute():
            tag = xml_reader.local_name
            if tag == "abstractNumId":
                abstract_num_id = xml_reader.value_as_truncated_int

                # WORDSNET-13607 Very strange MS Word behavior.
                # It ignores list definitions with identical 'abstractNumId',
                # but only when definition with 'abstractNumId = 0' exists.
                if self.contains_abstract_num_id(reader, abstract_num_id):
                    return
            # w15:restartNumberingAfterBreak
            # Element that specifies that list numbering restarts at each section.
            elif tag == "restartNumberingAfterBreak":
                reader.compliance_info.mark_as_has_docx_extensions_of(MsWordVersionCore.Word2013)
                restart_numbering_after_break = xml_reader.value_as_bool

        lvl_order_number = 0
        while xml_reader.read_child("abstractNum"):
            tag = xml_reader.local_name
            if tag == "nsid":
                lstid_specified = True
                lsid = nrxxmlutil.try_hex_to_int(xml_reader.read_val())

                if lsid != -2147483648:
                    # WORDSNET-25569 Handle w:nsid element located at the end of numbering definition.
                    if list_def is not None:
                        list_def.set_list_def_id(lsid)
            elif tag == "multiLevelType":
                list_type = docxnumberingenum.docx_to_list_type(xml_reader.read_val())
            elif tag == "tmpl":
                template_code = nrxxmlutil.hex_8_to_int(xml_reader.read_val())
            elif tag == "name":
                name = xml_reader.read_val()
            elif tag == "styleLink":
                sti = xml_reader.read_val()
            elif tag == "numStyleLink":
                sti = xml_reader.read_val()
            elif tag == "lvl":
                if list_def is None:
                    list_def = ListDef(doc, lsid, list_type, template_code)
                    list_def.name = name

                ilvl = xml_reader.read_int_attribute("ilvl", 0)
                # WORDSNET-12762 Mimic MS Word behavior: if type of numbering definition is 'singleLevel'
                # and numbering XML contains several levels, all levels except a level of index 0 are ignored.
                if not (list_type == ListType.SingleLevel and ilvl > 0):
                    # andrnosk: WORDSNET-7639 Mimic MS Word behavior, if value equals -1 then clear formatting
                    # of the first level numbering and do not read the formatting of the current level.
                    # We should consider refactoring WmlListReader and DocxNumberingReader there are lots of duplications.
                    if ilvl == -1 and lvl_order_number > 0:
                        list_def.levels[0].number_style = NumberStyle.None_
                        list_def.levels[0].number_format = ""
                        list_def.levels[0].para_pr.clear()
                        reader.xml_reader.ignore_element()
                    else:
                        # If ilvl of the first is invalid, just ignore and read first NumLevel as usual.
                        if ilvl == -1 or ilvl >= list_def.levels.count:
                            ilvl = 0

                        self.read_num_level(list_def.levels[ilvl], reader)

                    lvl_order_number += 1
            else:
                xml_reader.ignore_element()

        # If ListDef with this nsid is duplicated in document, then MS Word reuses it.
        existing_list_def = doc.lists.get_list_def_by_list_def_id(lsid)
        if existing_list_def is not None:
            reader.abstract_num_id_to_list_def[abstract_num_id] = existing_list_def
        else:
            if list_def is None:
                list_def = ListDef(doc, lsid, list_type, template_code)
                list_def.name = name

            # WORDSNET-20828 nsid can be omitted in abstractNum definition.
            # In this case we set default lsid, this caused incorrect numbering in the resulting document.
            # To fix the problem added flag that indicates whether nsid is specified, if not we use abstractNumId as lsid.
            # WORDSNET-4174 MS Word generates random nsids. We should do the same to avoid merging lists with missed nsids.
            # See details in ListCollection.ImportList() comments.
            if not lstid_specified:
                lsid = doc.lists.make_unique_list_def_id()
                list_def.set_list_def_id(lsid)

            if sti is not None:
                list_def.list_style_istd = reader.resolve_style_id_to_istd(sti, styleindex.NoList)

            list_def.is_restart_at_each_section = restart_numbering_after_break

            doc.lists.add_list_def(list_def)
            reader.abstract_num_id_to_list_def[abstract_num_id] = list_def

    def read_num(self, reader: 'DocxDocumentReaderBase') -> None:
        if _fast_paths.ENABLED:
            if _fast_numbering.read_num(self, reader) is not _fast_paths.DECLINED:
                return
        self._read_num_port(reader)

    def _read_num_port(self, reader: 'DocxDocumentReaderBase') -> None:
        from aspose.words_foss.model.lists import list as list_mod
        from aspose.words_foss.model.lists.listleveloverride import ListLevelOverride

        xml_reader = reader.xml_reader
        doc = reader.document

        ilfo = xml_reader.read_int_attribute("numId", 0)

        # WORDSNET-28555 If a list with the specified ListId already exists, it shall be used.
        list = doc.lists.get_list_by_list_id(ilfo)
        if list is None:
            list = list_mod.List(doc, ilfo)

        list.durable_id = xml_reader.read_int_attribute("durableId", 0)

        while xml_reader.read_child("num"):
            tag = xml_reader.local_name
            if tag == "abstractNumId":
                list_def = dictionaryextension.get_value_or_null(
                    reader.abstract_num_id_to_list_def, xml_reader.read_int_val())
                if list_def is not None:
                    list.list_def_id = list_def.list_def_id
            elif tag == "lvlOverride":
                ilvl = xml_reader.read_int_attribute("ilvl", 0)
                level_override = ListLevelOverride(doc, ilvl)
                level_override.IsStartAt = False
                level_override.IsFormatting = False
                while xml_reader.read_child("lvlOverride"):
                    override_tag = xml_reader.local_name
                    if override_tag == "startOverride":
                        level_override.IsStartAt = True
                        level_override.StartAtRaw = xml_reader.read_int_val()
                    elif override_tag == "lvl":
                        level_override.IsFormatting = True
                        self.read_num_level(level_override.list_level, reader)
                    else:
                        xml_reader.ignore_element()

                # WORDSNET-21002 Try to set missing level start from the 'lvlOverride' tag.
                # WORDSNET-21125 Do not set value, that is not fit ListLevel.IsStartAtValid.
                if (not self._DocxNumberingReader__is_level_start_read
                        and level_override.IsStartAt
                        and ListLevel.is_start_at_valid(level_override.StartAtRaw)):
                    level_override.list_level.start_at = level_override.StartAtRaw

                list.overrides.add(level_override)
            else:
                xml_reader.ignore_element()

        self.validate_overrides(list)

        doc.lists.add_list(list)

    def read_num_level(self, level: ListLevel, reader: 'DocxDocumentReaderBase') -> None:
        if _fast_paths.ENABLED:
            if _fast_numbering.read_num_level(self, level, reader) is not _fast_paths.DECLINED:
                return
        self._read_num_level_port(level, reader)

    def _read_num_level_port(self, level: ListLevel, reader: 'DocxDocumentReaderBase') -> None:
        xml_reader = reader.xml_reader
        is_tentative = False

        while xml_reader.move_to_next_attribute():
            tag = xml_reader.local_name
            if tag == "tplc":
                # We can extract 'tplc' now without using it as it is not in the model yet.
                nrxxmlutil.hex_8_to_int(xml_reader.value)
            elif tag == "tentative":
                is_tentative = xml_reader.value_as_bool
            # Do nothing.
        xml_reader.move_to_element()

        # TODO 3 w:tplc attribute - not found in DOC
        level.IsTentative = is_tentative
        # We have to set this because default value is 1 in the model, but 0 in the OOXML standard.
        level.start_at = 0

        self.read_level_children(level, reader)

    def read_num_pic_bullet(self, reader: 'DocxDocumentReaderBase') -> None:
        xml_reader = reader.xml_reader

        # RK In DOC and RTF picture bullet ids are simple indexes into an array of picture bullets.
        # In WML and DOCX picture bullet ids can probably be anything and in theory can be
        # out of sequence, with gaps and not sorted. To support this requires extra work.
        # I think we are not likely to get out of sequence picture bullet ids, therefore
        # just throw if we get this. We will support this if required by users later.
        list_pic_bullet_id = xml_reader.read_int_attribute("numPicBulletId", 0)

        reader.picture_bullet_translation.append(list_pic_bullet_id)

        shapes = self.read_shapes(reader)
        for shape in shapes:
            reader.document.lists.add_picture_bullet(shape)

    @staticmethod
    def validate_overrides(list: 'List') -> None:
        if not DocxNumberingReader_partial_part_1.has_overridden_start_at(list):
            return

        for level_override in list.overrides:
            if not level_override.IsStartAt:
                level_override.StartAtRaw = 0
                level_override.IsStartAt = True