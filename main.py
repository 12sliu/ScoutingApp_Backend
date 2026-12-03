from QR.input_qr import get_qr, multiple_qr_decompress
from util import schema_load, csv_subj, csv_obj


def run():
    SCHEMA = schema_load()

    while True:
        print("Ready. Scan a QR code...")
        inputQR = get_qr()
        output = multiple_qr_decompress(inputQR, SCHEMA)
        if len(output["sub"]) != 0:
            csv_subj(output["sub"])
        if len(output["obj"]) != 0:
            csv_obj(output["obj"])
        # print(output)

run()