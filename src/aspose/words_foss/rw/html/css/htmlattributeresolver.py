from __future__ import annotations
from aspose.foundation.base.language import Language
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections import stackextension
    from aspose.foundation.collections.auto.intstack import IntStack
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.cssdirection import CssDirection
    from aspose.words_foss.rw.html.css.cssutil import get_direction
    from aspose.words_foss.model.revisions.editrevision import EditRevision
    from aspose.words_foss.model.revisions.editrevisiontype import EditRevisionType
    from aspose.words_foss.rw.htmlcommon.htmllocaleconverter import tag_to_locale
    from aspose.words_foss.rw.html.ihtmlelementprovider import IHtmlElementProvider
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    stackextension = _lazy_import(globals(), 'stackextension', 'aspose.foundation.collections', 'stackextension')
    IntStack = _lazy_import(globals(), 'IntStack', 'aspose.foundation.collections.auto.intstack', 'IntStack')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    CssDirection = _lazy_import(globals(), 'CssDirection', 'aspose.words_foss.rw.html.css.cssdirection', 'CssDirection')
    get_direction = _lazy_import(globals(), 'get_direction', 'aspose.words_foss.rw.html.css.cssutil', 'get_direction')
    EditRevision = _lazy_import(globals(), 'EditRevision', 'aspose.words_foss.model.revisions.editrevision', 'EditRevision')
    EditRevisionType = _lazy_import(globals(), 'EditRevisionType', 'aspose.words_foss.model.revisions.editrevisiontype', 'EditRevisionType')
    tag_to_locale = _lazy_import(globals(), 'tag_to_locale', 'aspose.words_foss.rw.htmlcommon.htmllocaleconverter', 'tag_to_locale')


class HtmlAttributeResolver:
    def __init__(self) -> None:
        self.__locale_id_stack: IntStack = IntStack()
        self.__locale_id_bi_stack: IntStack = IntStack()
        self.__locale_id_far_east_stack: IntStack = IntStack()
        self.__insertion_revisions: list[EditRevision] = []
        self.__deletion_revisions: list[EditRevision] = []

    @property
    def deletion_revision(self) -> EditRevision:
        return stackextension.top(self.__deletion_revisions)

    @staticmethod
    def get_current_revision(revisions: list[EditRevision]) -> EditRevision:
        return stackextension.top(revisions)

    @staticmethod
    def get_revision(element: IHtmlElementProvider, revisionType: EditRevisionType) -> EditRevision:
        author = element.get_attribute_value("cite", "")
        date_time = formatterpal.xml_to_date_time(element.get_attribute_value("datetime", ""))
        return EditRevision(revisionType, author, date_time)

    @property
    def insertion_revision(self) -> EditRevision:
        return stackextension.top(self.__insertion_revisions)

    @property
    def locale_id(self) -> int:
        if self.__locale_id_stack.count != 0:
            return self.__locale_id_stack.peek()
        return int(Language.NoProof)

    @property
    def locale_id_bi(self) -> int:
        if self.__locale_id_bi_stack.count != 0:
            return self.__locale_id_bi_stack.peek()
        return int(Language.NoProof)

    @property
    def locale_id_far_east(self) -> int:
        if self.__locale_id_far_east_stack.count != 0:
            return self.__locale_id_far_east_stack.peek()
        return int(Language.NoProof)

    def pop_element(self) -> None:
        self.__insertion_revisions.pop()
        self.__deletion_revisions.pop()
        self.__locale_id_stack.pop()
        self.__locale_id_bi_stack.pop()
        self.__locale_id_far_east_stack.pop()

    def process_lang_attribute(self, element: IHtmlElementProvider, elementDeclarations: CssDeclarationCollection) -> None:
        # Language information is inherited by elements inside the one where the declaration was made.
        locale_id = self.locale_id
        locale_id_bi = self.locale_id_bi
        locale_id_far_east = self.locale_id_far_east

        lang = element.get_attribute_value("lang")
        if stringutil.has_chars(lang):
            lang_locale_id = tag_to_locale(lang)
            if lang_locale_id != int(Language.InvariantCulture):
                if get_direction(elementDeclarations) == CssDirection.Rtl:
                    locale_id_bi = lang_locale_id
                else:
                    locale_id = lang_locale_id
                    locale_id_far_east = lang_locale_id

        self.__locale_id_stack.push(locale_id)
        self.__locale_id_bi_stack.push(locale_id_bi)
        self.__locale_id_far_east_stack.push(locale_id_far_east)

    def process_revisions(self, element: IHtmlElementProvider) -> None:
        insertion_revision = (self.get_revision(element, EditRevisionType.Insertion)
                              if element.element_name == "ins"
                              else self.get_current_revision(self.__insertion_revisions))
        self.__insertion_revisions.append(insertion_revision)

        deletion_revision = (self.get_revision(element, EditRevisionType.Deletion)
                             if element.element_name == "del"
                             else self.get_current_revision(self.__deletion_revisions))
        self.__deletion_revisions.append(deletion_revision)

    def push_element(self, element: IHtmlElementProvider, elementDeclarations: CssDeclarationCollection) -> None:
        self.process_lang_attribute(element, elementDeclarations)
        self.process_revisions(element)