class EncodingProvider:

    dotnet_name = "System.Text.EncodingProvider"

    def __init__(self):
        pass

    def get_encoding(self, *args):
        raise NotImplementedError
