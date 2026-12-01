from QR.compressors import NormalQRDecompressor
from QR.compressors.BaseQRDecompressor import BaseQRDecompressor


class HuffmanQRDecompressor(BaseQRDecompressor):

    def HuffmanQRDecompressor(self,
                              normal_decompressor: NormalQRDecompressor,
                              schema: dict
                              ):
        self.SCHEMA = dict
        self.decompressor = normal_decompressor

    def huffman_decompress(self, qr_string):
        pass



test = HuffmanQRDecompressor()