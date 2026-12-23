from dotnet.exceptions import Exception


class CancellationException(Exception):
    dotnet_name = "Aspose.Words.Progress.CancellationException"
    def __init__(self, innerException: Exception) -> None:
        super().__init__("Processing was canceled from progress callback.", innerException)