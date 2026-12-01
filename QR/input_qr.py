import sys
from datetime import time

from QR.compressors.BaseQRDecompressor import BaseQRDecompressor
from QR.compressors.HuffmanQRDecompressor import HuffmanQRDecompressor
from QR.compressors.NormalQRDecompressor import NormalQRDecompressor


def get_qr() -> list:
    qr_codes = []
    scanned_data = (sys.stdin.read()) # used because input() terminates on enter
    # stdin.read() terminates on ctrl+D, so multiple QRs can be uploaded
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

def multiple_qr_decompress(qr_codes, schema):

    # two arrays to separate objective from subjective
    output = {"obj" : [], "sub" : []}

    def individual_qr_decompress(string):

        split_string = string.split(schema["section_separator"])

        compressor : BaseQRDecompressor
        compressorTypeIndicator = string.split(schema["field_separator"])[4][1]

        compressor = NormalQRDecompressor(schema)

        # if compressorTypeIndicator == "N":
        #     compressor = NormalQRDecompressor(schema)
        # elif compressorTypeIndicator == "H":
        #     compressor = HuffmanQRDecompressor(schema)
        # else:
        #     raise Exception # FAAH

        return compressor.decompress(string), string.split(schema["field_separator"])[5]

    for code in qr_codes:
        decompressed_whole_qr = individual_qr_decompress(code)
        if decompressed_whole_qr[1] == "O":
            output["obj"].append(decompressed_whole_qr[0])
        elif decompressed_whole_qr[1] == "S":
            output["sub"].append(decompressed_whole_qr[0])
        else:
            raise Exception

    return output
