from __future__ import annotations

from typing import TYPE_CHECKING, overload

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.cssdisplaytype import CssDisplayType
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
else:
    CssDeclarationCollection = _lazy_import(globals(), 'CssDeclarationCollection', 'aspose.words_foss.rw.html.css.rules.cssdeclarationcollection', 'CssDeclarationCollection')
    CssDisplayType = _lazy_import(globals(), 'CssDisplayType', 'aspose.words_foss.rw.html.css.cssdisplaytype', 'CssDisplayType')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')

if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.cssclassfactory import CssClassFactory
    from aspose.words_foss.rw.html.css.rules.cssstylerule import CssStyleRule
    from aspose.words_foss.rw.html.ihtmlelementprovider import IHtmlElementProvider


class HtmlElementCategorizer:
    __css_value_to_display_type_map: dict[CssValue, CssDisplayType]

    @classmethod
    def _static_init(cls) -> None:
        cls.__css_value_to_display_type_map = {
            CssValue.inline(): CssDisplayType.Inline,
            CssValue.block(): CssDisplayType.Block,
            CssValue.inline_block(): CssDisplayType.InlineBlock,
            CssValue.list_item(): CssDisplayType.ListItem,
            CssValue.run_in(): CssDisplayType.RunIn,
            CssValue.table(): CssDisplayType.Table,
            CssValue.inline_table(): CssDisplayType.InlineTable,
            CssValue.table_caption(): CssDisplayType.TableCaption,
            CssValue.table_header_group(): CssDisplayType.TableHeaderGroup,
            CssValue.table_column_group(): CssDisplayType.TableColumnGroup,
            CssValue.table_column(): CssDisplayType.TableColumn,
            CssValue.table_row_group(): CssDisplayType.TableRowGroup,
            CssValue.table_row(): CssDisplayType.TableRow,
            CssValue.table_cell(): CssDisplayType.TableCell,
            CssValue.table_footer_group(): CssDisplayType.TableFooterGroup,
            CssValue.none(): CssDisplayType.None_,
        }

    def __init__(self, classFactory: CssClassFactory) -> None:
        self.__class_factory: CssClassFactory = classFactory

    def get_display_type(self, elementDeclarations: CssDeclarationCollection) -> CssDisplayType:

        display_declaration = elementDeclarations["display"]
        if display_declaration is None:
            return CssDisplayType.Inline

        css_map = HtmlElementCategorizer.__css_value_to_display_type_map
        first_value = display_declaration.value.first_value
        if first_value in css_map:
            return css_map[first_value]

        return CssDisplayType.Inline

    @staticmethod
    def is_block_element_by_default(elementName: str) -> bool:
        return elementName in {
            "address",
            "article",
            "aside",
            "audio",
            "blockquote",
            "body",
            "canvas",
            "div",
            "dl",
            "dd",
            "fieldset",
            "figcaption",
            "figure",
            "footer",
            "form",
            "h1",
            "h2",
            "h3",
            "h4",
            "h5",
            "h6",
            "hr",
            "html",
            "header",
            "hgroup",
            "li",
            "noscript",
            "ol",
            "p",
            "pre",
            "table",
            "tfoot",
            "ul",
            "video",
            "xmp",
            "listing",
        }

    @overload
    def is_block_level_element(self, element: IHtmlElementProvider, elementDeclarations: CssDeclarationCollection, /) -> bool: ...
    @overload
    def is_block_level_element(self, element: IHtmlElementProvider, documentStyleRules: list[CssStyleRule], /) -> bool: ...
    def is_block_level_element(self, element: IHtmlElementProvider, elementDeclarations: CssDeclarationCollection | list[CssStyleRule], /) -> bool:

        if isinstance(elementDeclarations, CssDeclarationCollection):
            display_declaration = elementDeclarations["display"]
            if display_declaration is None or display_declaration.value.equals(CssValue.none()):
                is_block = self.is_block_element_by_default(element.element_name)
            else:
                is_block = not (
                    display_declaration.value.equals(CssValue.inline())
                    or display_declaration.value.equals(CssValue.inline_block())
                )
            return is_block

        document_style_rules = elementDeclarations
        element_tree_stack = []
        html_element = element
        while html_element is not None:
            element_tree_stack.append(html_element)
            html_element = html_element.get_parent_element()

        resolver = self.__class_factory.create_css_resolver(document_style_rules)
        while len(element_tree_stack) != 0:
            resolver.push_element(element_tree_stack.pop())

        return self.is_block_level_element(element, resolver.get_declarations())


HtmlElementCategorizer._static_init()