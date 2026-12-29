from __future__ import annotations

from abc import abstractmethod

from aspose.words_foss.rw.markdown.containerblock import ContainerBlock
from aspose.words_foss.rw.markdown.blocktype import BlockType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from dotnet.globalization import CultureInfo
    from aspose.words_foss.rw.markdown.inlineblock import InlineBlock
    from aspose.words_foss.rw.markdown.linkdefinitionblock import LinkDefinitionBlock
    from aspose.words_foss.rw.markdown.linkdestinationblock import LinkDestinationBlock
    from aspose.words_foss.rw.markdown.linktextclosingdelimiter import LinkTextClosingDelimiter
    from aspose.words_foss.rw.markdown.linktextopeningdelimiter import LinkTextOpeningDelimiter
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    CultureInfo = _lazy_import(globals(), 'CultureInfo', 'dotnet.globalization', 'CultureInfo')
    InlineBlock = _lazy_import(globals(), 'InlineBlock', 'aspose.words_foss.rw.markdown.inlineblock', 'InlineBlock')
    LinkDestinationBlock = _lazy_import(globals(), 'LinkDestinationBlock', 'aspose.words_foss.rw.markdown.linkdestinationblock', 'LinkDestinationBlock')
    LinkTextClosingDelimiter = _lazy_import(globals(), 'LinkTextClosingDelimiter', 'aspose.words_foss.rw.markdown.linktextclosingdelimiter', 'LinkTextClosingDelimiter')
    LinkTextOpeningDelimiter = _lazy_import(globals(), 'LinkTextOpeningDelimiter', 'aspose.words_foss.rw.markdown.linktextopeningdelimiter', 'LinkTextOpeningDelimiter')


class ReferenceBlock(ContainerBlock):
    def __init__(self) -> None:
        super().__init__()
        self.__raw_text: str = None
        self.__link_definition: LinkDefinitionBlock = None

    @property
    def definition_label(self) -> str:
        raw_text = self.__raw_text
        if stringutil.has_chars(raw_text):
            opening = LinkTextOpeningDelimiter.Character
            closing = LinkTextClosingDelimiter.Character
            return f"{opening}{raw_text}{closing}"
        return ""

    def expand_inline_link_text(self) -> None:
        from aspose.words_foss.rw.markdown.linktextblock import LinkTextBlock

        if self.count == 0:
            self.add(InlineBlock(""))

        inline = self[0]
        if isinstance(inline, InlineBlock):
            content = inline.content_line or ""
            inline.try_parse(
                self.opening_string_delimiter + content + LinkTextBlock.ClosingDelimiter,
                0,
            )

    def has_link_destination(self) -> bool:
        return self.link_destination_block is not None

    @property
    def inline_link_destination_block(self) -> LinkDestinationBlock:
        next_block = self.next_sibling
        return next_block if isinstance(next_block, LinkDestinationBlock) else None

    def is_collapsed_reference_text(self) -> bool:
        return self.is_reference_link() and not stringutil.has_chars(self.text)

    def is_full_reference_text(self) -> bool:
        return self.is_reference_link() and stringutil.has_chars(self.text)

    def is_reference_link(self) -> bool:
        from aspose.words_foss.rw.markdown.imagedescriptionblock import ImageDescriptionBlock
        from aspose.words_foss.rw.markdown.linktextblock import LinkTextBlock

        if self.inline_link_destination_block is not None:
            return False

        previous = self.previous_sibling
        has_previous = isinstance(previous, (LinkTextBlock, ImageDescriptionBlock))
        has_next = isinstance(self.next_sibling, LinkTextBlock)
        if (has_previous and has_next) or (not has_previous and not has_next):
            return False

        return has_previous

    @property
    def label(self) -> str:
        raw_text = self.__raw_text
        if stringutil.has_chars(raw_text):
            return CultureInfo.invariant_culture.text_info.to_upper(raw_text)
        return CultureInfo.invariant_culture.text_info.to_upper(self.text)

    @property
    def link_destination_block(self) -> LinkDestinationBlock:
        inline_destination = self.inline_link_destination_block
        if inline_destination is not None:
            return inline_destination
        if self.__link_definition is not None:
            return self.__link_definition.link_destination
        return None

    @property
    @abstractmethod
    def opening_string_delimiter(self) -> str:
        raise NotImplementedError

    def resolve(self, linkDefinitions: dict[str, LinkDefinitionBlock], unresolvedLinks: list[ReferenceBlock]) -> bool:
        # why: only ``[...]`` is a label; in ``[foo]![bar]`` the image is a block of its own.
        previous_waits = (len(unresolvedLinks) > 0 and self.type_ == BlockType.LinkText
                          and unresolvedLinks[-1] is self.previous_sibling)
        if self.resolve_core(self.label, linkDefinitions):
            if previous_waits and self.is_full_reference_text():
                link_label_block = unresolvedLinks.pop()
                # why: ``![foo][bar]`` with both labels defined keeps the address of foo, as .NET does.
                if link_label_block.type_ != BlockType.ImageDescription or not link_label_block.has_link_destination():
                    link_label_block.resolve_core(self.label, linkDefinitions)
                    link_label_block.set_raw_text(self.__raw_text)
                return True
            unresolvedLinks.append(self)
        elif self.is_collapsed_reference_text():
            # why: after ``[foo][]`` the next label is a link of its own.
            if previous_waits and self.previous_sibling.has_link_destination():
                unresolvedLinks.pop()
            return True
        else:
            unresolvedLinks.append(self)
            self.__raw_text = ""

        return False

    def resolve_core(self, label: str, linkDefinitions: dict[str, LinkDefinitionBlock]) -> bool:
        if self.inline_link_destination_block is not None:
            return True
        if label in linkDefinitions:
            self.__link_definition = linkDefinitions[label]
            return True
        self.__link_definition = None
        return False

    def set_raw_text(self, text: str) -> None:
        self.__raw_text = text