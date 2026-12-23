from __future__ import annotations
from aspose.words_foss.model.lists.list import List
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import paraattr
    from aspose.words_foss.model.document import warningstrings
    from aspose.words_foss.model.warnings import warningutil
    from dotnet.exceptions import ArgumentException
    from aspose.words_foss.model.formatting.iparaattrsource import IParaAttrSource
    from aspose.words_foss.model.formatting.irunattrsource import IRunAttrSource
    from aspose.words_foss.model.lists.listcollection import ListCollection
    from aspose.words_foss.model.lists.listlevel import ListLevel
    from aspose.words_foss.model.lists.listtemplate import ListTemplate
    from aspose.words_foss.model.document.revisionsview import RevisionsView
    from aspose.words_foss.model.document.warningsource import WarningSource
else:
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')
    warningutil = _lazy_import(globals(), 'warningutil', 'aspose.words_foss.model.warnings', 'warningutil')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ListLevel = _lazy_import(globals(), 'ListLevel', 'aspose.words_foss.model.lists.listlevel', 'ListLevel')
    ListTemplate = _lazy_import(globals(), 'ListTemplate', 'aspose.words_foss.model.lists.listtemplate', 'ListTemplate')
    RevisionsView = _lazy_import(globals(), 'RevisionsView', 'aspose.words_foss.model.document.revisionsview', 'RevisionsView')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')


class ListFormat:
    __max_list_count: int = 0x7FE

    def __init__(self, parentParaAttrs: IParaAttrSource, parentRunAttrs: IRunAttrSource, lists: ListCollection) -> None:
        self.__parent_para_attrs: IParaAttrSource = parentParaAttrs
        self.__parent_run_attrs: IRunAttrSource = parentRunAttrs
        self.__lists: ListCollection = lists
        self.__cached_list_level: ListLevel = None
        self.__cached_list_level_final: ListLevel = None

    def apply_bullet_default(self) -> None:
        if self.__lists.count > ListFormat.__max_list_count:
            warningutil.warn_data_loss(
                self.__lists.document.warning_callback,
                WarningSource.Validator,
                warningstrings.ListCountExceedLimit)

        # Set current paragraph ilvl and ilfo.
        self.list_id = self.__lists.add(ListTemplate.BulletDefault).list_id
        self.list_level_number = 0
        self.invalidate()

    def apply_number_default(self) -> None:
        if self.__lists.count > ListFormat.__max_list_count:
            warningutil.warn_data_loss(
                self.__lists.document.warning_callback,
                WarningSource.Validator,
                warningstrings.ListCountExceedLimit)

        self.list_id = self.__lists.add(ListTemplate.NumberDefault).list_id
        self.list_level_number = 0
        self.invalidate()

    def invalidate(self) -> None:
        self.__cached_list_level = None

    @property
    def is_list_item(self) -> bool:
        return self.list_id != 0

    @property
    def list(self) -> List:
        list_id = self.list_id
        return self.__lists.fetch_list_by_list_id(list_id) if list_id != 0 else None

    @list.setter
    def list(self, value: List) -> None:
        if value is None:
            self.list_id = 0
            self.list_level_number = 0
        else:
            if value.document is not self.__lists.document:
                raise ArgumentException("The list belongs to a different document.")

            if value.is_list_style_definition:
                raise ArgumentException("The list is a definition of a list style.")

            self.list_id = value.list_id

        self.invalidate()

    @property
    def list_final(self) -> List:
        list_id = self.list_id_final
        return self.__lists.fetch_list_by_list_id(list_id) if list_id != 0 else None

    @property
    def list_id(self) -> int:
        return int(self.__parent_para_attrs.fetch_para_attr(paraattr.ListId))

    @list_id.setter
    def list_id(self, value: int) -> None:
        left_indent_attr_value = self.__parent_para_attrs.get_direct_para_attr(paraattr.LeftIndent)
        left_indent = int(left_indent_attr_value) if left_indent_attr_value is not None else 0

        # Word updates direct left indent when list is applied. We do the same, but if the current paragraph
        # already has applied list, at first let's subtract indent that is related to the old list.
        old_list_left_indent = 0
        if left_indent != 0 and value != 0:
            level = self.list_level
            if level is not None:
                old_list_left_indent = level.para_pr.left_indent + level.para_pr.first_line_indent
                # Do not subtract if paragraph indent is not related to the old list indent.
                if left_indent < old_list_left_indent:
                    old_list_left_indent = 0

        self.__parent_para_attrs.set_para_attr(paraattr.ListId, value)
        self.invalidate()

        # If explicitly no list is set or there is no direct left indent or list level is not specified, exit.
        if value == 0 or left_indent_attr_value is None:
            return
        level = self.list_level
        if level is None:
            return

        # Word updates direct left indent when list is applied.
        if left_indent == 0:
            # It seems that Word always remove zero left indent even if it overrides style.
            self.__parent_para_attrs.remove_para_attr(paraattr.LeftIndent)
        else:
            # Otherwise it updates direct left indent by (LeftIndent + FirstLineIndent) from being applied list.
            new_left_indent = (left_indent - old_list_left_indent
                               + level.para_pr.left_indent + level.para_pr.first_line_indent)
            self.__parent_para_attrs.set_para_attr(paraattr.LeftIndent, new_left_indent)

    @property
    def list_id_final(self) -> int:
        from aspose.words_foss.model.text.paragraph import Paragraph

        paragraph = self.__parent_para_attrs if isinstance(self.__parent_para_attrs, Paragraph) else None
        if paragraph is not None:
            return int(paragraph.fetch_para_attr(paraattr.ListId, RevisionsView.Final))

        return self.list_id

    def list_indent(self) -> None:
        if self.list_level_number_original < ListLevel.MaxLevels - 1:
            self.list_level_number = self.list_level_number_original + 1
            self.invalidate()

    @property
    def list_level(self) -> ListLevel:
        from aspose.words_foss.model.document.document import Document


        document = self.__lists.document
        doc = document if isinstance(document, Document) else None

        if doc is not None and doc.revisions_view == RevisionsView.Final:
            return self.list_level_final

        return self.list_level_original

    @property
    def list_level_final(self) -> ListLevel:
        if self.__cached_list_level_final is None:
            list_ = self.list_final
            list_level = (list_.get_list_level_override_aware(self.list_level_number_final)
                          if list_ is not None else None)

            # AM. Here we have to create inherited copy of ListLevel.
            # This copy gets all ListLevel properties from parent ListLevel and
            # gets formatting missed in parent ListLevel from parent IRunAttrSource.
            self.__cached_list_level_final = (ListLevel(list_level, self.__parent_run_attrs)
                                              if list_level is not None else None)

        return self.__cached_list_level_final

    @property
    def list_level_number(self) -> int:
        from aspose.words_foss.model.document.document import Document

        # WORDSNET-21552 Return "final" value when selected revised version of a document.
        document = self.__lists.document
        doc = document if isinstance(document, Document) else None
        if doc is not None and doc.revisions_view == RevisionsView.Final:
            return self.list_level_number_final

        return self.list_level_number_original

    @list_level_number.setter
    def list_level_number(self, value: int) -> None:
        self.__parent_para_attrs.set_para_attr(paraattr.ListLevel, value)
        self.invalidate()

    @property
    def list_level_number_final(self) -> int:
        from aspose.words_foss.model.text.paragraph import Paragraph

        paragraph = self.__parent_para_attrs if isinstance(self.__parent_para_attrs, Paragraph) else None
        if paragraph is not None:
            return int(paragraph.fetch_para_attr(paraattr.ListLevel, RevisionsView.Final))

        return self.list_level_number_original

    @property
    def list_level_number_original(self) -> int:
        return int(self.__parent_para_attrs.fetch_para_attr(paraattr.ListLevel))

    @property
    def list_level_original(self) -> ListLevel:
        if self.__cached_list_level is None:
            list_ = self.list
            list_level = (list_.get_list_level_override_aware(self.list_level_number_original)
                          if list_ is not None else None)

            # AM. Here we have to create inherited copy of ListLevel.
            # This copy gets all ListLevel properties from parent ListLevel and
            # gets formatting missed in parent ListLevel from parent IRunAttrSource.
            self.__cached_list_level = (ListLevel(list_level, self.__parent_run_attrs)
                                        if list_level is not None else None)

        return self.__cached_list_level

    def list_outdent(self) -> None:
        if self.list_level_number_original > 0:
            self.list_level_number = self.list_level_number_original - 1
            self.invalidate()

    def remove_numbers(self) -> None:
        self.list = None
        self.invalidate()


from inspect import getattr_static as _static

ListFormat.__init__ = _api.keywords(_static(ListFormat, '__init__'), False, [['parentParaAttrs', 'parentRunAttrs', 'lists']])
