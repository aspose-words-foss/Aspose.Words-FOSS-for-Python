import datetime


class CommentReactionInfo:
    def __init__(self) -> None:
        self.__date_time_utc: datetime.datetime = datetime.datetime.min
        self.__user_id: str = None
        self.__user_name: str = None
        self.__user_provider: str = None

    @property
    def date_time_utc(self) -> datetime.datetime:
        return self.__date_time_utc

    @date_time_utc.setter
    def date_time_utc(self, value: datetime.datetime) -> None:
        self.__date_time_utc = value

    @property
    def user_id(self) -> str:
        return self.__user_id

    @user_id.setter
    def user_id(self, value: str) -> None:
        self.__user_id = value

    @property
    def user_name(self) -> str:
        return self.__user_name

    @user_name.setter
    def user_name(self, value: str) -> None:
        self.__user_name = value

    @property
    def user_provider(self) -> str:
        return self.__user_provider

    @user_provider.setter
    def user_provider(self, value: str) -> None:
        self.__user_provider = value