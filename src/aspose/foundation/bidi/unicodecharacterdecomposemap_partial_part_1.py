

def get() -> dict[str, str]:
    from aspose.foundation.bidi import unicodecharacterdecomposemap
    decompose_map: dict[str, str] = {}
    # C# counts and indexes a string in UTF-16 code units, so the keys are split into those units.
    key_bytes = unicodecharacterdecomposemap.__keys.encode("utf-16-le", "surrogatepass")
    keys = [chr(key_bytes[i] | (key_bytes[i + 1] << 8)) for i in range(0, len(key_bytes), 2)]
    values = unicodecharacterdecomposemap.__values.split("\t")
    for i in range(len(keys)):
        decompose_map[keys[i]] = values[i]
    return decompose_map