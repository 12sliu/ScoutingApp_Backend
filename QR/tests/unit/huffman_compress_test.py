import inspect

from QR.compressors.HuffmanQRDecompressor import HuffmanQRDecompressor


def test_b64_to_bits():
    # original: VFSl8A==
    # encoding: 0101010001010100101001011111 (28 bits)
    expected = "0101010001010100101001011111"
    assert HuffmanQRDecompressor.convert_b64_to_bits(28, "VFSl8A==") == expected
    print(f"{inspect.currentframe().f_code.co_name} Works!")

def test_convert_bits_to_string():
    # aabaccaceeccaacbcceacacaccaaaceaccaeaacbceccecacec
    cb = {"0" : "c", "10" : "a", "110" : "b" , "111" : "e"}
    teststring = "10101101000100111111001010011000111100100100010101001111000101111010011001110011101001110"
    expected = "aabaccaceeccaacbcceacacaccaaaceaccaeaacbceccecacec"

    assert HuffmanQRDecompressor.convert_bits_to_string(cb, teststring) == expected
    print(f"{inspect.currentframe().f_code.co_name} Works!")

def test_reconstruct_codebook():
    cb_string = "c1|a2|b3|e3"
    expected = {"0" : "c", "10" : "a", "110" : "b" , "111" : "e"}
    print(HuffmanQRDecompressor.reconstruct_codebook(cb_string, "|") )
    assert HuffmanQRDecompressor.reconstruct_codebook(cb_string, "|") == expected
    print(f"{inspect.currentframe().f_code.co_name} Works!")


test_b64_to_bits()
test_convert_bits_to_string()
test_reconstruct_codebook()

