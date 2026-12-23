from __future__ import annotations

import typing
from typing import overload

from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.text.run import Run
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fields.linksandreferences import fieldbibliographyutils
    from aspose.foundation.base import nullableboolutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.base.nullablebool import NullableBool
    from aspose.foundation.common.compositedisposable import CompositeDisposable
    from aspose.words_foss.model.fields.fields.linksandreferences.bibliographyxmlbuilder import BibliographyXmlBuilder
    from aspose.words_foss.model.fields.nodes.fieldchar import FieldChar
    from aspose.words_foss.model.fields.fieldcode.fieldswitchtype import FieldSwitchType
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactiondonothing import FieldUpdateActionDoNothing
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactioninserterrormessage import FieldUpdateActionInsertErrorMessage
    from aspose.words_foss.model.loading.htmlloadoptions import HtmlLoadOptions
    from aspose.words_foss.model.importing.importformatmode import ImportFormatMode
    from aspose.words_foss.model.importing.nodeimporter import NodeImporter
else:
    fieldbibliographyutils = _lazy_import(globals(), 'fieldbibliographyutils', 'aspose.words_foss.model.fields.fields.linksandreferences', 'fieldbibliographyutils')
    nullableboolutil = _lazy_import(globals(), 'nullableboolutil', 'aspose.foundation.base', 'nullableboolutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    NullableBool = _lazy_import(globals(), 'NullableBool', 'aspose.foundation.base.nullablebool', 'NullableBool')
    CompositeDisposable = _lazy_import(globals(), 'CompositeDisposable', 'aspose.foundation.common.compositedisposable', 'CompositeDisposable')
    BibliographyXmlBuilder = _lazy_import(globals(), 'BibliographyXmlBuilder', 'aspose.words_foss.model.fields.fields.linksandreferences.bibliographyxmlbuilder', 'BibliographyXmlBuilder')
    FieldChar = _lazy_import(globals(), 'FieldChar', 'aspose.words_foss.model.fields.nodes.fieldchar', 'FieldChar')
    FieldSwitchType = _lazy_import(globals(), 'FieldSwitchType', 'aspose.words_foss.model.fields.fieldcode.fieldswitchtype', 'FieldSwitchType')
    FieldUpdateActionDoNothing = _lazy_import(globals(), 'FieldUpdateActionDoNothing', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactiondonothing', 'FieldUpdateActionDoNothing')
    FieldUpdateActionInsertErrorMessage = _lazy_import(globals(), 'FieldUpdateActionInsertErrorMessage', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactioninserterrormessage', 'FieldUpdateActionInsertErrorMessage')
    HtmlLoadOptions = _lazy_import(globals(), 'HtmlLoadOptions', 'aspose.words_foss.model.loading.htmlloadoptions', 'HtmlLoadOptions')
    ImportFormatMode = _lazy_import(globals(), 'ImportFormatMode', 'aspose.words_foss.model.importing.importformatmode', 'ImportFormatMode')
    NodeImporter = _lazy_import(globals(), 'NodeImporter', 'aspose.words_foss.model.importing.nodeimporter', 'NodeImporter')


class FieldCitation_partial_part_1:
    def append_html(self, html: typing.IO[bytes]) -> None:
        document = Document(html, HtmlLoadOptions())

        section = document.first_section
        if section is None:
            return

        body = section.body
        if body is None:
            return

        paragraph = body.first_paragraph
        if paragraph is None:
            return

        importer = NodeImporter(document, self.document, ImportFormatMode.UseDestinationStyles)
        paragraph = importer.import_node(paragraph, True)

        self.end.insert_previous(paragraph.first_child, None)

    def append_leading_space_if_needed(self) -> None:
        if not self.need_append_leading_space():
            return

        self.end.parent_node.insert_before(Run(self.document, " "), self.end)

    @staticmethod
    def build_citation_xml(citation: FieldCitation.Citation, defaultLcid: int, isFirst: bool, isLast: bool) -> typing.IO[bytes]:
        effective_default_lcid = (
            citation.source.normalized_lcid
            if citation.source.has_normalized_lcid
            else defaultLcid
        )

        return (
            BibliographyXmlBuilder("Citation", effective_default_lcid)
            .with_option_if("FirstAuthor", isFirst)
            .with_option_if("LastAuthor", isLast)
            .with_option_if("RepeatedAuthor", citation.repeated_author)
            .with_option_if("NonUniqueLastName", citation.non_unique_last_name)
            .with_option_if("NoAuthor", citation.suppress_author)
            .with_option_if("NoTitle", citation.suppress_title)
            .with_option_if("NoYear", citation.suppress_year)
            .with_option_if("PagePrefix", citation.prefix)
            .with_option_if("PageSuffix", citation.suffix)
            .with_option_if("Volume", citation.volume_number)
            .with_option_if("Pages", citation.page_number)
            .with_source(citation.source)
            .build_xml()
        )

    def build_citations_xmls(self, sources: list[Source], sourceTag: str) -> list[typing.IO[bytes]]:
        from aspose.words_foss.model.fields.fields.linksandreferences.fieldcitation import FieldCitation

        result: list[typing.IO[bytes]] = []

        repeated_authors = FieldCitation.find_repeated_authors(sources)
        non_unique_last_names = FieldCitation.find_non_unique_last_names(sources)

        citations = self.collect_citations(sources, sourceTag, repeated_authors, non_unique_last_names)
        if citations is None:
            return None

        default_lcid = fieldbibliographyutils.get_effective_lcid(self.format_language_id)

        for i in range(len(citations)):
            is_first = i == 0
            is_last = i == len(citations) - 1

            xml = FieldCitation.build_citation_xml(citations[i], default_lcid, is_first, is_last)

            result.append(xml)

        return result

    def collect_citations(self, sources: list[Source], sourceTag: str, repeatedAuthors: ISetGeneric[Person], nonUniqueLastNames: ISetGeneric[str]) -> list[FieldCitation.Citation]:
        from aspose.words_foss.model.fields.fields.linksandreferences.fieldcitation import FieldCitation

        last_citation = FieldCitation.find_citation(sources, sourceTag, repeatedAuthors, nonUniqueLastNames)
        if last_citation is None:
            return None

        result = [last_citation]

        switches_count = 0
        for field_switch in self.field_code_cache.switches:
            switch_name = field_switch.invariant_name
            if switch_name == FieldCitation._FieldCitation__another_source_tag_switch:
                another_source_tag = field_switch.get_argument_normalized_text()
                last_citation = FieldCitation.find_citation(sources, another_source_tag, repeatedAuthors, nonUniqueLastNames)
                if last_citation is None:
                    return None

                result.append(last_citation)
            elif switch_name == FieldCitation._FieldCitation__suppress_author_switch:
                last_citation.suppress_author = True
            elif switch_name == FieldCitation._FieldCitation__suppress_title_switch:
                last_citation.suppress_title = True
            elif switch_name == FieldCitation._FieldCitation__suppress_year_switch:
                last_citation.suppress_year = True
            elif switch_name == FieldCitation._FieldCitation__prefix_switch:
                last_citation.prefix = field_switch.get_argument_normalized_text()
            elif switch_name == FieldCitation._FieldCitation__suffix_switch:
                last_citation.suffix = field_switch.get_argument_normalized_text()
            elif switch_name == FieldCitation._FieldCitation__volume_number_switch:
                last_citation.volume_number = field_switch.get_argument_normalized_text()
            elif switch_name == FieldCitation._FieldCitation__page_number_switch:
                last_citation.page_number = field_switch.get_argument_normalized_text()

            # MS Word takes into account only first 10 field specific switches.
            if FieldCitation.get_switch_type_internal(switch_name) != FieldSwitchType.Unknown:
                switches_count += 1
                if switches_count == FieldCitation._FieldCitation__max_effective_switches_count:
                    break

        return result

    def get_switch_type(self, switchName: str) -> FieldSwitchType:
        from aspose.words_foss.model.fields.fields.linksandreferences.fieldcitation import FieldCitation

        return FieldCitation.get_switch_type_internal(switchName)

    @staticmethod
    def get_switch_type_internal(switchName: str) -> FieldSwitchType:
        from aspose.words_foss.model.fields.fields.linksandreferences.fieldcitation import FieldCitation

        if switchName in (
            FieldCitation._FieldCitation__suppress_author_switch,
            FieldCitation._FieldCitation__suppress_title_switch,
            FieldCitation._FieldCitation__suppress_year_switch,
        ):
            return FieldSwitchType.Flag

        if switchName in (
            FieldCitation._FieldCitation__format_language_id_switch,
            FieldCitation._FieldCitation__prefix_switch,
            FieldCitation._FieldCitation__suffix_switch,
            FieldCitation._FieldCitation__page_number_switch,
            FieldCitation._FieldCitation__volume_number_switch,
            FieldCitation._FieldCitation__another_source_tag_switch,
        ):
            return FieldSwitchType.HasArgument

        return FieldSwitchType.Unknown

    @overload
    def need_append_leading_space(self) -> bool: ...
    @overload
    def need_append_leading_space(node: Node, appendIfWhitespace: bool, /) -> NullableBool: ...
    def need_append_leading_space(self, node: Node = ..., appendIfWhitespace: bool = ..., /) -> bool | NullableBool:
        from aspose.words_foss.model.fields.fields.linksandreferences.fieldcitation import FieldCitation

        if not isinstance(self, FieldCitation):
            # Static overload NeedAppendLeadingSpace(Node node, bool appendIfWhitespace):
            # the node arrives as self and the flag arrives as node.
            current = self
            append_if_whitespace = node
            while current is not None:
                if isinstance(current, FieldChar):
                    return NullableBool.True_

                if current.get_text_length() != 0:
                    text = current.get_text()
                    is_whitespace = stringutil.is_white_space(ord(text[len(text) - 1]))
                    return nullableboolutil.as_nullable(is_whitespace == append_if_whitespace)

                current = current.previous_non_annotation_sibling

            return NullableBool.NotDefined

        # Instance overload NeedAppendLeadingSpace().
        leading_space = FieldCitation.need_append_leading_space(self.start.previous_non_annotation_sibling, True)
        if leading_space != NullableBool.NotDefined:
            return leading_space == NullableBool.True_

        previous_para = self.start.parent_paragraph.previous_non_annotation_sibling
        if not isinstance(previous_para, Paragraph):
            return False

        leading_space = FieldCitation.need_append_leading_space(previous_para.last_non_annotation_child, False)
        return nullableboolutil.get_value_or_default(leading_space, False)

    @property
    def source_tag(self) -> str:
        from aspose.words_foss.model.fields.fields.linksandreferences.fieldcitation import FieldCitation

        return self.field_code_cache.get_argument_as_string(FieldCitation._FieldCitation__source_tag_argument_index)

    @source_tag.setter
    def source_tag(self, value: str) -> None:
        from aspose.words_foss.model.fields.fields.linksandreferences.fieldcitation import FieldCitation

        self.field_code_cache.set_argument(FieldCitation._FieldCitation__source_tag_argument_index, value)

    @staticmethod
    def transform_citations_xmls(xmls: list[typing.IO[bytes]], bibliography: Bibliography) -> list[typing.IO[bytes]]:
        result: list[typing.IO[bytes]] = []

        for xml in xmls:
            html = bibliography.transform(xml)
            if html is None:
                return None

            result.append(html)

        return result

    def update_core(self) -> FieldUpdateAction:
        from aspose.words_foss.model.fields.fields.linksandreferences.fieldcitation import FieldCitation

        bibliography = self.fetch_document().bibliography

        if not bibliography.ensure_transform():
            return None

        source_tag = self.source_tag
        if not source_tag:
            return FieldUpdateActionInsertErrorMessage(self, FieldCitation._FieldCitation__missed_sources_error_message)

        xmls = self.build_citations_xmls(bibliography.sources, source_tag)
        if xmls is None:
            return FieldUpdateActionInsertErrorMessage(self, FieldCitation._FieldCitation__invalid_sources_error_message)

        with CompositeDisposable(xmls):
            htmls = FieldCitation.transform_citations_xmls(xmls, bibliography)

        if htmls is None:
            return FieldUpdateActionInsertErrorMessage(self, FieldCitation._FieldCitation__invalid_sources_error_message)

        with CompositeDisposable(htmls):
            with self.update_context.remove_old_result_safe():
                self.append_leading_space_if_needed()

                for html in htmls:
                    self.append_html(html)

        return FieldUpdateActionDoNothing(self)