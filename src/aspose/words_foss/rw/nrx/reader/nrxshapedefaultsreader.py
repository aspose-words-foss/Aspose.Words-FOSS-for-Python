from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.drawing.core.connectorrule import ConnectorRule
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningstrings import NotSupportedTag
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    ConnectorRule = _lazy_import(globals(), 'ConnectorRule', 'aspose.words_foss.model.drawing.core.connectorrule', 'ConnectorRule')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    NotSupportedTag = _lazy_import(globals(), 'NotSupportedTag', 'aspose.words_foss.model.document.warningstrings', 'NotSupportedTag')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')


def read(xmlReader: NrxXmlReader, connectors: dict[str, ConnectorRule]) -> None:
    tag_name = xmlReader.local_name

    while xmlReader.read_child(tag_name):
        if xmlReader.local_name == "shapelayout":
            read_shape_layout(xmlReader, connectors)
        else:
            xmlReader.ignore_element()


def read_proxy(xmlReader: NrxXmlReader, rule: ConnectorRule) -> None:
    is_start = False
    while xmlReader.move_to_next_attribute():
        name = xmlReader.local_name
        if name == "start":
            is_start = True
        elif name == "end":
            is_start = False
        elif name == "idref":
            if is_start:
                rule.ShapeAIdRaw = xmlReader.value
            else:
                rule.ShapeBIdRaw = xmlReader.value
        elif name == "connectloc":
            if is_start:
                rule.ShapeASite = xmlReader.value_as_int
            else:
                rule.ShapeBSite = xmlReader.value_as_int
        else:
            warn_not_supported(xmlReader)


def read_rule(xmlReader: NrxXmlReader, connectors: dict[str, ConnectorRule]) -> None:
    rule_id = ""
    rule = ConnectorRule()
    while xmlReader.move_to_next_attribute():
        if xmlReader.local_name == "idref":
            # Get unparsed as we have mShapeNamesMap already that maps shapes by name.
            rule_id = xmlReader.value

    while xmlReader.read_child("r"):
        if xmlReader.local_name == "proxy":
            read_proxy(xmlReader, rule)
        else:
            xmlReader.ignore_element()

    if stringutil.has_chars(rule.ShapeAIdRaw) and stringutil.has_chars(rule.ShapeBIdRaw):
        # WORDSNET-11580 Ignore duplicated connector rules.
        if rule_id not in connectors:
            connectors[rule_id] = rule


def read_rules(xmlReader: NrxXmlReader, connectors: dict[str, ConnectorRule]) -> None:
    while xmlReader.read_child("rules"):
        if xmlReader.local_name == "r":
            read_rule(xmlReader, connectors)
        else:
            xmlReader.ignore_element()


def read_shape_layout(xmlReader: NrxXmlReader, connectors: dict[str, ConnectorRule]) -> None:
    while xmlReader.read_child("shapelayout"):
        name = xmlReader.local_name
        if name == "rules":
            read_rules(xmlReader, connectors)
        elif name == "idmap":
            pass
        else:
            xmlReader.ignore_element()


def warn_not_supported(reader: NrxXmlReader) -> None:
    reader.warn(
        WarningType.MinorFormattingLoss,
        WarningSource.DrawingML,
        NotSupportedTag.format(reader.local_name),
    )