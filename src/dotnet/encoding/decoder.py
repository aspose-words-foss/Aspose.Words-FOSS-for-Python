class Decoder:

    dotnet_name = "System.Text.Decoder"

    def get_char_count(self, *args):
        raise NotImplementedError

    def get_chars(self, *args):
        raise NotImplementedError

    def reset(self):
        raise NotImplementedError
