class Encoder:

    dotnet_name = "System.Text.Encoder"

    def get_byte_count(self, *args):
        raise NotImplementedError

    def get_bytes(self, *args):
        raise NotImplementedError

    def reset(self):
        raise NotImplementedError
