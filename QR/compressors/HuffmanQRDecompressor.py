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
1. Use normal compressor to get the generic data
2. Reconstruct HM codebook with 2nd section
3. Convert base-64 string into bits
4. Convert bits into original string with codebook 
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
        return self.decompressor.decompress(generic_data +
                          schema["section_separator"] +
                          self.convert_bits_to_string(codebook, bit_string)
                          )

    def generic_extract(self, generic_data : str) -> str:
        schema = self.schema

        output = self.decompressor.decode_fields(
            generic_data, schema["generic_fields"], schema["field_separator"]
        )
        if output["schemaVersion"] != schema["schema"]:
            raise ValueError(f"Unsupported QR schema version {output['schemaVersion']}")
        return output

    @staticmethod
    def reconstruct_codebook(codebook_string : str) -> dict[str, str]:
        pass

    @staticmethod
    def convert_b64_to_bits(num_bits : int,
                            b64_string : str) -> str:
        pass

    @staticmethod
    def convert_bits_to_string(codebook : dict[str, str],
                               bit_string : str) -> str:
        pass
