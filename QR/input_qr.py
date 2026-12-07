import sys
from datetime import time

from QR.compressors.BaseQRDecompressor import BaseQRDecompressor
from QR.compressors.HuffmanQRDecompressor import HuffmanQRDecompressor
# from QR.compressors.HuffmanQRDecompressor import HuffmanQRDecompressor
from QR.compressors.NormalQRDecompressor import NormalQRDecompressor


def get_qr() -> list:
    qr_codes = []
    scanned_data = input()
    # input() terminates on enter
    # stdin.read() terminates on ctrl+D, so multiple QRs can be uploaded
    # but on testing, stdin.read() was less intuitive to use.
    for qr in scanned_data.strip().split("\n"):
        if not qr:
            continue
        qr = qr.upper()
        if qr[0] == "Q":
            qr = qr[1:]
        qr_codes.append(qr)
        print(f"Uploaded {len(qr_codes)}!")
        # time.sleep(1)
    return qr_codes

"""
Can decompress a list of QR strings. Needs schema fed in!
"""
def multiple_qr_decompress(qr_codes, schema):

    # two arrays to separate objective from subjective
    output = {"obj" : [], "sub" : []}

    """
    Sets up the compressor - done individually as compression types may vary for each string.
    """
    def individual_qr_decompress(string):
        split_string = string.split(schema["section_separator"])
        compressor : BaseQRDecompressor
        compressorTypeIndicator = split_string[0][-3]
        if compressorTypeIndicator == "N":
            compressor = NormalQRDecompressor(schema)
        elif compressorTypeIndicator == "H":
            compressor = HuffmanQRDecompressor(schema)
        else:
            raise ValueError("QR string does not indicate compression type?") # FAAH
        return compressor.decompress(string), split_string[0].split(schema["field_separator"])[5]

    for code in qr_codes:
        decompressed_whole_qr = individual_qr_decompress(code)
        if decompressed_whole_qr[1] == "O":
            output["obj"].append(decompressed_whole_qr[0])
        elif decompressed_whole_qr[1] == "S":
            output["sub"].append(decompressed_whole_qr[0])
        else:
            raise Exception

    return output
