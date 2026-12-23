# generated from process group contributortype
from __future__ import annotations
from enum import IntEnum

class ContributorType(IntEnum):

    Artist = 0
    Author = 1
    BookAuthor = 2
    Compiler = 3
    Composer = 4
    Conductor = 5
    Counsel = 6
    Director = 7
    Editor = 8
    Interviewee = 9
    Interviewer = 10
    Inventor = 11
    Performer = 12
    Producer = 13
    Translator = 14
    Writer = 15

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
