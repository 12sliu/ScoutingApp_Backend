import abc

import abstract

class BaseQRDecompressor(abc.ABC):
    @abc.abstractmethod
    def objective_decompress(self, qr_string):
        pass

    @abc.abstractmethod
    def subjective_decompress(self, qr_string):
        pass
