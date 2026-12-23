import json
import zlib
from functools import cache
from pathlib import Path

RESOURCES = Path(__file__).with_name("Resources")


@cache
def info():
    return json.loads((RESOURCES / "encodings.json").read_bytes())


@cache
def table(code_page):
    name = info()["tables"].get(str(code_page))
    return json.loads(zlib.decompress((RESOURCES / name).read_bytes())) if name else None


def page(code_page):
    return info()["pages"].get(str(code_page))
