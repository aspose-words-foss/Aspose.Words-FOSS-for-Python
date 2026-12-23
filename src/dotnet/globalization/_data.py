import json
import zlib
from functools import cache
from pathlib import Path

RESOURCES = Path(__file__).with_name("Resources")


@cache
def _load(name):
    return json.loads(zlib.decompress((RESOURCES / name).read_bytes()))


def cultures():
    return _load("cultures.bin")


def unicode():
    return _load("unicode.bin")


def casing():
    return _load("casing.bin")
