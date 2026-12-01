from QR.input_qr import get_qr, multiple_qr_decompress
from util import schema_load


def run():
    SCHEMA = schema_load()

    while True:
        print("Ready. Scan a QR code...")
        inputQR = get_qr()
        print(multiple_qr_decompress(inputQR, SCHEMA))

run()