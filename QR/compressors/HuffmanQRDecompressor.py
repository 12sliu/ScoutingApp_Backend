import base64

from QR.compressors.NormalQRDecompressor import NormalQRDecompressor
from QR.compressors.BaseQRDecompressor import BaseQRDecompressor

"""
The Huffman decompressor.

There are 4 sections to each Huffman QR string: 
1. Generic, uncompressed data 
2. Codebook (in letter + bit length form)
3. Number of bits encoded in base-64 string
4. Base-64 string encoding the original message 

Therefore, steps to be taken:
1. Reconstruct HM codebook with 2nd section
2. Convert base-64 string into bits
3. Convert bits into original string with codebook 
4. Feed generic data + original string into normal compressor
"""
class HuffmanQRDecompressor(BaseQRDecompressor):

    def __init__(self, schema: dict):
        self.schema = schema
        self.decompressor = NormalQRDecompressor(schema)

    """
    Returns dictionary with key as field name and value as decompressed data.
    """
    def decompress(self, qr_string: str):
        schema = self.schema
        field_separator = schema["field_separator"]

        if field_separator not in qr_string:
            raise ValueError("Missing QR data section.")

        generic_data, codebook_string, num_bits, b64_string = qr_string.split(field_separator)
        codebook = self.reconstruct_codebook(codebook_string)
        bit_string = self.convert_b64_to_bits(int(num_bits), b64_string)
        original_string = self.convert_bits_to_string(codebook, bit_string)

        print(generic_data +
                          schema["section_separator"] +
                          original_string)

        return self.decompressor.decompress(generic_data +
                          schema["section_separator"] +
                          original_string
                          )

    @staticmethod
    def reconstruct_codebook(codebook_string : str, field_separator: str) -> dict[str, str]:
        ans = {}
        code = 0
        cb_array : list[str] = codebook_string.split(field_separator)
        for i, charbit in enumerate(cb_array):
            char, bitlength = charbit[0], int(charbit[1:])
            try:
                nextBitlength = int(cb_array[i+1][1:]) # the bit length of the next character
            except IndexError:
                nextBitlength = bitlength
            ans["{0:b}".format(code)] = char
            code = (code + 1) << (nextBitlength - bitlength)
        return ans


    @staticmethod
    def convert_b64_to_bits(num_bits : int,
                            b64_string : str) -> str:
        decoded = base64.urlsafe_b64decode(b64_string)
        return "".join(["{:08b}".format(x) for x in decoded])[:num_bits]

    @staticmethod
    def convert_bits_to_string(codebook : dict[str, str],
                               bit_string : str) -> str:
        length = 0
        ans = ""
        while len(bit_string) > 0:
            if len(bit_string) < length:
                raise ValueError(f"Bit string {bit_string!r} failed to decompress")
            while len(bit_string) >= length:
                length += 1
                if bit_string[:length] in codebook:
                   ans += codebook[bit_string[:length]]
                   bit_string = bit_string[length:]
                   length = 0
        return ans