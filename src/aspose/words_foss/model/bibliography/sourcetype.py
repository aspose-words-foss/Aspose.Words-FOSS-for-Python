# generated from process group sourcetype
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class SourceType(IntEnum):

    ARTICLE_IN_A_PERIODICAL = 0
    ArticleInAPeriodical = ARTICLE_IN_A_PERIODICAL
    BOOK = 1
    Book = BOOK
    BOOK_SECTION = 2
    BookSection = BOOK_SECTION
    JOURNAL_ARTICLE = 3
    JournalArticle = JOURNAL_ARTICLE
    CONFERENCE_PROCEEDINGS = 4
    ConferenceProceedings = CONFERENCE_PROCEEDINGS
    REPORT = 5
    Report = REPORT
    SOUND_RECORDING = 6
    SoundRecording = SOUND_RECORDING
    PERFORMANCE = 7
    Performance = PERFORMANCE
    ART = 8
    Art = ART
    DOCUMENT_FROM_INTERNET_SITE = 9
    DocumentFromInternetSite = DOCUMENT_FROM_INTERNET_SITE
    INTERNET_SITE = 10
    InternetSite = INTERNET_SITE
    FILM = 11
    Film = FILM
    INTERVIEW = 12
    Interview = INTERVIEW
    PATENT = 13
    Patent = PATENT
    ELECTRONIC = 14
    Electronic = ELECTRONIC
    CASE = 15
    Case = CASE
    MISC = 16
    Misc = MISC

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


SourceType.name = _api.names({'ART': 'Art', 'ARTICLE_IN_A_PERIODICAL': 'ArticleInAPeriodical', 'BOOK': 'Book', 'BOOK_SECTION': 'BookSection', 'CASE': 'Case', 'CONFERENCE_PROCEEDINGS': 'ConferenceProceedings', 'DOCUMENT_FROM_INTERNET_SITE': 'DocumentFromInternetSite', 'ELECTRONIC': 'Electronic', 'FILM': 'Film', 'INTERNET_SITE': 'InternetSite', 'INTERVIEW': 'Interview', 'JOURNAL_ARTICLE': 'JournalArticle', 'MISC': 'Misc', 'PATENT': 'Patent', 'PERFORMANCE': 'Performance', 'REPORT': 'Report', 'SOUND_RECORDING': 'SoundRecording'})
