import abc

import abstract

class BaseQRDecompressor(abc.ABC):
    @abc.abstractmethod
    def decompress(self, qr_string : str):
        pass