import datetime


class RevisionBase:
    def __init__(self, author: str, dateTime: datetime.datetime) -> None:
        self.__author: str = author
        self.__date_time: datetime.datetime = dateTime

    @property
    def author(self) -> str:
        return self.__author

    @author.setter
    def author(self, value: str) -> None:
        self.__author = value

    @property
    def date_time(self) -> datetime.datetime:
        return self.__date_time

    @date_time.setter
    def date_time(self, value: datetime.datetime) -> None:
        self.__date_time = value