"""Helper of the DOCX writer (DOC gateway): the canonical names of built-in styles (taken from the removed FOSS
DOCX reader).
"""

# Built-in Word style names: OOXML w:name → canonical display name.
# Built-in styles are resolved by their styleIdentifier to canonical
# English names, which may differ in casing or wording from the OOXML w:name.
# Built-in Word style names that we map to non-obvious canonical
# forms.  Entries whose canonical name can be derived by _canonicalize_style_name
# (title-case / acronym rules) are intentionally omitted.
_BUILTIN_STYLE_NAME_MAP: dict[str, str] = {
    "Normal Table": "Table Normal",
    "annotation reference": "Comment Reference",
    "annotation text": "Comment Text",
    "annotation subject": "Comment Subject",
    "Outline List 1": "1 / a / i",
    "Outline List 2": "1 / 1.1 / 1.1.1",
    "Outline List 3": "Article / Section",
    "macro": "Macro Text",
}

# Prefixes that are acronyms in canonical style names.
_ACRONYM_PREFIXES = ("toc", "toa")

# Words that stay lowercase in title-cased style names.
_LOWERCASE_WORDS = {"of", "and", "or", "the", "a", "an", "in", "on", "for", "to"}

def _canonicalize_style_name(raw_name: str) -> str:
    """Resolve a built-in OOXML style name to its canonical form.

    Rules applied in order:
    1. Explicit overrides (word renames, outline lists, etc.)
    2. Acronym prefixes: "toc 1" → "TOC 1", "toa heading" → "TOA Heading"
    3. Title-case with preserved lowercase words: "table of figures" → "Table of Figures"
    4. If the name is already mixed/upper case, return as-is (custom style).
    """
    # 1. Explicit override
    canonical = _BUILTIN_STYLE_NAME_MAP.get(raw_name)
    if canonical is not None:
        return canonical

    # Only transform names that are fully lowercase (built-in convention).
    # Mixed-case names (e.g. "MyCustomStyle") are custom and returned as-is.
    if raw_name != raw_name.lower():
        return raw_name

    parts = raw_name.split()
    if not parts:
        return raw_name

    # 2. Acronym prefix
    if parts[0] in _ACRONYM_PREFIXES:
        rest = [w.title() for w in parts[1:]]
        return " ".join([parts[0].upper()] + rest)

    # 3. Title-case with lowercase words preserved (first word always capitalised)
    result = [parts[0].title()]
    for w in parts[1:]:
        result.append(w if w in _LOWERCASE_WORDS else w.title())
    return " ".join(result)

