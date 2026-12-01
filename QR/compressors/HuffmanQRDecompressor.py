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


    # Both of these do the same thing - decode the Huffman
    # then feed back into the normal decompressor.
    # Left as this in case it becomes expedient to only Huffman-compress
    # the subjective (as it's the only one with rawtext)
    def objective_decompress(self, qr_string):
        return self.decompressor.generic_decompress(qr_string)

    def subjective_decompress(self, qr_string):
        return self.decompressor.generic_decompress(
            self.huffman_decompress(qr_string)
        )

test = HuffmanQRDecompressor()