import base64
from filecmp import cmp
from functools import cmp_to_key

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
        section_separator = schema["section_separator"]

        if field_separator not in qr_string or section_separator not in qr_string:
            raise ValueError("Missing QR data section.")

        generic_data, codebook_string, num_bits, b64_string = qr_string.split(section_separator)
        codebook = self.reconstruct_codebook(codebook_string, field_separator)
        bit_string = self.convert_b64_to_bits(int(num_bits), b64_string)
        original_string = self.convert_bits_to_string(codebook, bit_string)

        print(generic_data +
                          section_separator +
                          original_string)

        return self.decompressor.decompress(generic_data +
                          section_separator +
                          original_string
                          )

    @staticmethod
    def reconstruct_codebook(codebook_string : str, field_separator: str) -> dict[str, str]:
        ans = {}
        code = 0
        cb_array : list[str] = codebook_string.split(field_separator)
        del cb_array[-1]
        count = -99
        temp = ""
        for i, charbit in enumerate(cb_array):
            if charbit == "":
                temp = field_separator + str(cb_array[i+1])
                count = i
        if count != -99:
            del cb_array[count:count+2]
            cb_array.insert(count, temp)
        cb_array = sorted(map(lambda i: (i[0], int(i[1:])), cb_array),
               key=cmp_to_key(lambda item1, item2:
               (item1[1] - item2[1] if item1[1] - item2[1] != 0 else item1[0] > item2[0])))
        for i, charbit in enumerate(cb_array):
            char, bitlength = charbit[0], int(charbit[1])
            try:
                nextBitlength = int(cb_array[i+1][1]) # the bit length of the next character
            except IndexError:
                nextBitlength = bitlength
            binary_code = "{0:b}".format(code)
            binary_code = "0" * max((bitlength - len(binary_code)), 0) + binary_code
            ans[binary_code] = char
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