class CommentEx:
    ParentParaId: int
    Done: bool

    def __init__(self, parentParaId: int, done: bool) -> None:
        self.ParentParaId = parentParaId
        self.Done = done