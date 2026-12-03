import inspect

from QR.compressors.HuffmanQRDecompressor import HuffmanQRDecompressor


def test_b64_to_bits():
    # original: VFSl8A==
    # encoding: 0101010001010100101001011111 (28 bits)
    assert HuffmanQRDecompressor.convert_b64_to_bits(28, "VFSl8A==") == "0101010001010100101001011111"
    print(f"{inspect.currentframe().f_code.co_name} Works!")

test_b64_to_bits()