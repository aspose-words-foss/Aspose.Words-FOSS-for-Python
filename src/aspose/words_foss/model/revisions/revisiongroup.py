from __future__ import annotations

from typing import overload

from aspose.words_foss.model.formatting import fontattr
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.styles.styletype import StyleType
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.revisions import formatrevisiontext
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.model.revisions.editrevision import EditRevision
    from aspose.words_foss.model.revisions.editrevisiontype import EditRevisionType
    from aspose.words_foss.model.revisions.formatrevision import FormatRevision
    from aspose.words_foss.model.revisions.moverevision.moverevision import MoveRevision
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.revisions.revisionbase import RevisionBase
    from aspose.words_foss.model.revisions.revisiontype import RevisionType
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.styles.style import Style
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    formatrevisiontext = _lazy_import(globals(), 'formatrevisiontext', 'aspose.words_foss.model.revisions', 'formatrevisiontext')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    EditRevision = _lazy_import(globals(), 'EditRevision', 'aspose.words_foss.model.revisions.editrevision', 'EditRevision')
    EditRevisionType = _lazy_import(globals(), 'EditRevisionType', 'aspose.words_foss.model.revisions.editrevisiontype', 'EditRevisionType')
    FormatRevision = _lazy_import(globals(), 'FormatRevision', 'aspose.words_foss.model.revisions.formatrevision', 'FormatRevision')
    MoveRevision = _lazy_import(globals(), 'MoveRevision', 'aspose.words_foss.model.revisions.moverevision.moverevision', 'MoveRevision')
    RevisionType = _lazy_import(globals(), 'RevisionType', 'aspose.words_foss.model.revisions.revisiontype', 'RevisionType')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')
    Style = _lazy_import(globals(), 'Style', 'aspose.words_foss.model.styles.style', 'Style')


class RevisionGroup:
    HasFontAttr: int = 1 << 0
    __has_para_attr: int = 1 << 1
    __has_sect_attr: int = 1 << 2
    __has_cell_attr: int = 1 << 3
    __has_table_attr: int = 1 << 4
    __font_name_keys: list[int] = [
        fontattr.NameAscii,
        fontattr.NameBi,
        fontattr.NameFarEast,
        fontattr.NameOther,
    ]

    @overload
    def __init__(self, nodes: list[Node], revision: EditRevision, /) -> None: ...
    @overload
    def __init__(self, nodes: list[Node], revision: FormatRevision, /) -> None: ...
    @overload
    def __init__(self, style: Style, /) -> None: ...
    @overload
    def __init__(self, nodes: list[Node], revision: MoveRevision, moveRangeName: str, /) -> None: ...
    def __init__(self, nodes: list[Node] | Style, revision: EditRevision | FormatRevision | MoveRevision = ..., moveRangeName: str = ..., /) -> None:
        self.__style = None
        self.__revision = None
        self.__nodes = None
        self.__visible_nodes = None
        self.__move_range_name = None
        if isinstance(nodes, Style):
            style = nodes
            # Look for any format revision in style.
            if style.run_pr.has_revisions:
                found = style.run_pr.format_revision
            else:
                found = style.para_pr.format_revision
            # Use mRevision to hold revision details.
            self.__revision = FormatRevision(RunPr(), found.author, found.date_time)
            self.__style = style
            self.__nodes = [style.document]
        elif isinstance(revision, EditRevision):
            self.__revision = EditRevision(revision.type_, revision.author, revision.date_time)
            self.__nodes = nodes
        elif isinstance(revision, FormatRevision):
            self.__revision = FormatRevision(
                attrcollectionextension.clone(revision.rev_pr),
                revision.author,
                revision.date_time,
            )
            self.__nodes = nodes
        elif isinstance(revision, MoveRevision):
            self.__revision = MoveRevision(revision.type_, revision.author, revision.date_time)
            self.__nodes = nodes
            self.__move_range_name = moveRangeName
        else:
            raise TypeError("No matching RevisionGroup constructor.")

    @property
    def author(self) -> str:
        return self.__revision.author

    @property
    def edit_revision(self) -> EditRevision:
        return self.__revision if isinstance(self.__revision, EditRevision) else None

    @property
    def format_revision(self) -> FormatRevision:
        return self.__revision if isinstance(self.__revision, FormatRevision) else None

    def get_format_revision_attribute_affiliations(self) -> int:
        result = 0
        if self.format_revision is not None:
            keys = self.format_revision.rev_pr.get_keys()
            for key in keys:
                if result == (self.__has_table_attr | self.__has_cell_attr | self.__has_sect_attr | self.__has_para_attr | self.HasFontAttr):
                    break
                if key < 1000:
                    result |= self.HasFontAttr
                elif key < 2000:
                    result |= self.__has_para_attr
                elif key < 3000:
                    result |= self.__has_sect_attr
                elif key < 4000:
                    result |= self.__has_cell_attr
                elif key < 5000:
                    result |= self.__has_table_attr
        return result

    @property
    def is_font_name_revision(self) -> bool:
        return (self.format_revision is not None) and self.format_revision.rev_pr.contains_any_key(*self.__font_name_keys)

    @property
    def move_range_name(self) -> str:
        return self.__move_range_name

    @property
    def move_revision(self) -> MoveRevision:
        return self.__revision if isinstance(self.__revision, MoveRevision) else None

    @property
    def nodes(self) -> list[Node]:
        return self.__nodes

    @property
    def revision(self) -> RevisionBase:
        return self.__revision

    @property
    def revision_type(self) -> RevisionType:
        if self.__style is not None:
            return RevisionType.StyleDefinitionChange

        if isinstance(self.__revision, EditRevision):
            edit_type = self.__revision.type_
            if edit_type == EditRevisionType.Insertion:
                return RevisionType.Insertion
            elif edit_type == EditRevisionType.Deletion:
                return RevisionType.Deletion
            else:
                return RevisionType.Insertion

        if isinstance(self.__revision, FormatRevision):
            return RevisionType.FormatChange

        if isinstance(self.__revision, MoveRevision):
            return RevisionType.Moving

        return RevisionType.FormatChange

    @property
    def start(self) -> Node:
        return self.__nodes[0]

    @property
    def symbolic_revision_type(self) -> str:
        if self.__style is not None:
            return "#"

        if isinstance(self.__revision, FormatRevision):
            return "*"

        if isinstance(self.__revision, EditRevision):
            return "-" if self.__revision.type_ == EditRevisionType.Deletion else "+"

        return "?"

    @property
    def text(self) -> str:
        # Table formatted
        if len(self.__nodes) == 1 and self.__nodes[0].node_type == NodeType.Table:
            return "Table"

        if self.__style is not None:
            style = self.__style
            run_text = (
                formatrevisiontext.get_text(style.run_pr.format_revision, style.document)
                if style.run_pr.has_revisions
                else ""
            )
            para_text = (
                formatrevisiontext.get_text(style.para_pr.format_revision, style.document)
                if style.para_pr.has_revisions
                else ""
            )
            name = style.name or ""
            run_text = run_text or ""
            para_text = para_text or ""
            if style.type_ == StyleType.Paragraph:
                separator = ", " if para_text else ""
                return f"{name}: {run_text}{separator}{para_text}"
            if style.type_ == StyleType.Character:
                return f"{name}: {run_text}"
            # Return empty text for other style types for a while.
            return ""

        if self.format_revision is not None:
            return formatrevisiontext.get_text(self.format_revision, self.start.document)
        return self.visible_text

    def to_string(self) -> str:
        return f"{self.symbolic_revision_type} '{self.text}'"

    def __str__(self) -> str:
        return self.to_string()

    @property
    def visible_nodes(self) -> list[Node]:
        if self.__visible_nodes is None:
            self.__visible_nodes = []

            for node in self.__nodes:
                if node.node_type == NodeType.Paragraph:
                    # Special handling for tables. Word stops collecting nodes at end of first cell.
                    if node.is_end_of_cell:
                        # If cell is empty collect cell break node.
                        if self.__nodes[0] is node:
                            self.__visible_nodes.append(node)
                        break

                # WORDSNET-16209 Skip SDTs.
                if node.node_type != NodeType.StructuredDocumentTag:
                    self.__visible_nodes.append(node)

        return self.__visible_nodes

    @property
    def visible_text(self) -> str:
        sb = StringBuilder()
        for node in self.visible_nodes:
            sb.append(node.get_end_text() if node.is_composite else node.get_text())
        return sb.to_string()


from inspect import getattr_static as _static

RevisionGroup.__init__ = _api.keywords(_static(RevisionGroup, '__init__'), False, [['nodes', 'revision'], ['nodes', 'revision'], ['style'], ['nodes', 'revision', 'moveRangeName']])
