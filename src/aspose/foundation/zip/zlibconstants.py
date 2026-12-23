"""Constants of the zlib port (ZlibConstants)."""

WindowBitsMax: int = 15  # 32K LZ77 window
WindowBitsDefault: int = WindowBitsMax
Z_OK: int = 0
Z_STREAM_END: int = 1
Z_NEED_DICT: int = 2
Z_STREAM_ERROR: int = -2
Z_DATA_ERROR: int = -3
Z_BUF_ERROR: int = -5
WorkingBufferSizeDefault: int = 8192
WorkingBufferSizeMin: int = 128