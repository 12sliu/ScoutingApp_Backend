from QR.compressors import NormalQRDecompressor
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

    def HuffmanQRDecompressor(self,
                              normal_decompressor: NormalQRDecompressor,
                              schema: dict
                              ):
        self.schema = schema
        self.decompressor = normal_decompressor

    """
    Returns dictionary with key as field name and value as decompressed data.
    """
    def huffman_decompress(self, qr_string: str) -> dict:
        schema = self.schema
        field_separator = schema["field_separator"]

        if field_separator not in qr_string:
            raise ValueError("Missing QR data section.")
        generic_data, codebook_string, num_bits, b64_string = qr_string.split(field_separator)


        # generic_fields, separator, kind = header.rpartition(field_separator)  # rpartition splits at last occurrence
        # if not separator:
        #     raise ValueError("Field separator not found in QR string?")
        #
        # output = self._decode_fields(
        #     generic_fields, schema["generic_fields"], field_separator
        # )
        # if output["schemaVersion"] != schema["schema"]:
        #     raise ValueError(f"Unsupported QR schema version {output['schemaVersion']}")
        #
        # output.update(
        #     self._decode_fields(payload, schema[self.OBJECTIVE_FIELDS if kind == "O" else self.SUBJECTIVE_FIELDS],
        #                         field_separator)
        # )

    def generic_extract(self, qr_string):
        pass

    def reconstruct_codebook(self,
                             codebook_string : str) -> dict[str, str]:
        pass

    def convert_b64_to_bits(self,
                            num_bits : int,
                            b64_string : str) -> str:
        pass

    def convert_bits_to_string(self,
                               codebook : dict[str, str],
                               bit_string : str) -> str:
        pass
