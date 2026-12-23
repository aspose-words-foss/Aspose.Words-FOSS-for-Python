"""Fast paths of the port's readers of the OPC package parts."""
from __future__ import annotations

from aspose.foundation import _fast_paths

_DECLINED = _fast_paths.DECLINED
_next_child = _fast_paths.next_child
_ignore_element = _fast_paths.ignore_element
_plain_inner = _fast_paths.plain_inner

_AnyXmlReader = None
_StringToStringDictionary = None


def _bind() -> None:
    global _AnyXmlReader, _StringToStringDictionary
    from aspose.foundation.collections.auto.stringtostringdictionary import StringToStringDictionary
    from aspose.foundation.xml.anyxmlreader import AnyXmlReader
    _StringToStringDictionary = StringToStringDictionary
    _AnyXmlReader = AnyXmlReader


def _end_on_last(inner, attrs) -> None:
    """The reader where the port's attribute loop leaves it."""
    if attrs:
        inner._at = len(attrs) - 1
        inner._view = attrs[-1]


def read_relationships(part, rels):
    """Fast path of ``OpcPackageBase.read_relationships(part, rels)``."""
    if _AnyXmlReader is None:
        _bind()
    reader = _AnyXmlReader(part.stream)
    inner = _plain_inner(reader)
    if inner is None:
        return _DECLINED
    while _next_child(inner, "Relationships"):
        if inner._local == "Relationship":
            id_ = None
            type_ = None
            target = None
            is_external = False
            attrs = inner._attrs
            for a in attrs:
                if a.prefix == "xmlns":
                    continue
                n = a.local
                if n == "Id":
                    id_ = a.value
                elif n == "Type":
                    type_ = a.value
                elif n == "Target":
                    target = a.value
                elif n == "TargetMode":
                    is_external = a.value == "External"
            _end_on_last(inner, attrs)
            if target is not None and len(target) > 0:
                rels.add(id_, type_, target, is_external)
        else:
            _ignore_element(inner)
    return None


def _content_type(inner, key_name: str, content_types) -> None:
    """Read a ``Default`` or ``Override`` element into *content_types*."""
    content_type = None
    key = None
    attrs = inner._attrs
    for a in attrs:
        if a.prefix == "xmlns":
            continue
        n = a.local
        if n == key_name:
            key = a.value
        elif n == "ContentType":
            content_type = a.value
    _end_on_last(inner, attrs)
    if content_type is not None and len(content_type) > 0 and key is not None and len(key) > 0:
        content_types[key] = content_type


def _leaf_inner(part_reader):
    """The ``XmlTextReader`` of *part_reader* for a leaf."""
    inner = _plain_inner(part_reader)
    if inner is None or inner._at != -1:
        return None
    return inner


def read_default_content_type(partReader, contentTypes):
    """Fast path of ``OpcPackage.read_default_content_type``."""
    inner = _leaf_inner(partReader)
    if inner is None:
        return _DECLINED
    _content_type(inner, "Extension", contentTypes)
    return None


def read_override_content_type(partReader, contentTypes):
    """Fast path of ``OpcPackage.read_override_content_type``."""
    inner = _leaf_inner(partReader)
    if inner is None:
        return _DECLINED
    _content_type(inner, "PartName", contentTypes)
    return None


def read_content_types(package):
    """Fast path of ``OpcPackage.read_content_types(self)``."""
    if _AnyXmlReader is None:
        _bind()
    t = type(package)
    if not _leaves_ok(t):
        return _DECLINED
    content_types = _StringToStringDictionary(False)
    part = package.fetch_part_by_name(package.ContentTypesPartName)
    reader = _AnyXmlReader(part.stream)
    inner = _plain_inner(reader)
    if inner is None:
        return _DECLINED
    while _next_child(inner, "Types"):
        local = inner._local
        if local == "Default":
            if read_default_content_type(reader, content_types) is _DECLINED:
                t._read_default_content_type_port(reader, content_types)
        elif local == "Override":
            if read_override_content_type(reader, content_types) is _DECLINED:
                t._read_override_content_type_port(reader, content_types)
        else:
            _ignore_element(inner)
    return content_types


_package_types: dict = {}


def _leaves_ok(t: type) -> bool:
    """Whether the content type readers of *t* are ``OpcPackage``'s."""
    ok = _package_types.get(t)
    if ok is None:
        from aspose.foundation.opcpackaging.opcpackage import OpcPackage
        ok = _package_types[t] = issubclass(t, OpcPackage) and all(
            getattr(t, n) is getattr(OpcPackage, n) for n in (
                "read_default_content_type", "read_override_content_type", "_read_default_content_type_port",
                "_read_override_content_type_port"))
    return ok
