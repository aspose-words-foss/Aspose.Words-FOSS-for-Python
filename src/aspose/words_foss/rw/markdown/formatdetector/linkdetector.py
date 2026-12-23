from __future__ import annotations
import re

from aspose.words_foss.rw.markdown.formatdetector.markdowndetectorbase import MarkdownDetectorBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.stringtointdictionary import StringToIntDictionary
    from aspose.foundation.collections.generic.hashsetgeneric import HashSetGeneric
    from aspose.words_foss.rw.markdown.formatdetector.markdowndetectorcontext import MarkdownDetectorContext
    from aspose.words_foss.rw.markdown.formatdetector.markdownfeaturesignificance import MarkdownFeatureSignificance
    from aspose.words_foss.rw.markdown.formatdetector.markdownfeaturetype import MarkdownFeatureType
else:
    StringToIntDictionary = _lazy_import(globals(), 'StringToIntDictionary', 'aspose.foundation.collections.auto.stringtointdictionary', 'StringToIntDictionary')
    HashSetGeneric = _lazy_import(globals(), 'HashSetGeneric', 'aspose.foundation.collections.generic.hashsetgeneric', 'HashSetGeneric')
    MarkdownFeatureSignificance = _lazy_import(globals(), 'MarkdownFeatureSignificance', 'aspose.words_foss.rw.markdown.formatdetector.markdownfeaturesignificance', 'MarkdownFeatureSignificance')
    MarkdownFeatureType = _lazy_import(globals(), 'MarkdownFeatureType', 'aspose.words_foss.rw.markdown.formatdetector.markdownfeaturetype', 'MarkdownFeatureType')


class LinkDetector(MarkdownDetectorBase):
    def __init__(self) -> None:
        super().__init__()
        self.__link_regex: re.Pattern[str] = re.compile(
            r"\[[^\[\]]+\]\([^\(\)]+\)|(\[[^\[\]]+\]){1,2}(?!:)|(\[[^\[\]]+\]):\<.*\>"
        )
        self.__link_labels: StringToIntDictionary = StringToIntDictionary()
        self.__link_defs: HashSetGeneric[str] = HashSetGeneric()

    def detect(self, context: MarkdownDetectorContext) -> bool:
        links_count = 0
        for match in self.__link_regex.finditer(context.line):
            value = match.group(0)
            if value.endswith(")"):
                # This is Inline Link, so just count it.
                links_count += 1
            else:
                link_destination = self.get_link_destination(value)

                count = self.__link_labels[link_destination]

                if value.endswith(">"):
                    # If we encounter a link definition, then add it and check accumulated link labels.
                    self.__link_defs.add(link_destination)

                    if not StringToIntDictionary.is_null_substitute(count):
                        # Now we have a corresponding link definition.
                        # So, if there are link labels with such destination, then count them.
                        links_count += count
                        self.__link_labels[link_destination] = 0
                else:
                    # If we encounter a link label, then count it if we have a corresponding link definition.
                    # Otherwise accumulate it for further proceeding.
                    if self.__link_defs.contains(link_destination):
                        links_count += 1
                    else:
                        self.__link_labels[link_destination] = (
                            1 if StringToIntDictionary.is_null_substitute(count) else count + 1
                        )

        self.count += links_count

        return links_count > 0

    @staticmethod
    def get_link_destination(link: str) -> str:
        # Link destination should be inside a last [].
        start_idx = link.rfind("[")
        end_idx = link.rfind("]")


        # Strip '[' and ']' characters.
        length = end_idx - start_idx - 1
        if length < 0:
            # .NET's Substring throws here.
            raise ValueError("length must be non-negative")
        link_destination = link[start_idx + 1 : start_idx + 1 + length]

        # Normalize by trimming whitespace characters and converting it to a lower case.
        return link_destination.strip().lower()

    @property
    def significance(self) -> MarkdownFeatureSignificance:
        return MarkdownFeatureSignificance.Big

    @property
    def type_(self) -> MarkdownFeatureType:
        return MarkdownFeatureType.Link