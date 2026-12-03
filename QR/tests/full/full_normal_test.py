from QR.input_qr import get_qr, multiple_qr_decompress
from util import schema_load, csv_subj, csv_obj


def test_run():
    SCHEMA = schema_load()

    arr = [
        "A5|B7221|DTest|C1|EN|S/V5|C3|X4|L0|Z0|N|M|B1",
        "A5|B2521|DTest|C1|EN|S/V1|C1|X1|L0|Z0|N|M|B1",
        "A5|B9543|DTest|C1|EN|O/Q3|W30|E3|R0|T0|Y0|U0.0",
        "A5|B1321|DTest|C1|EN|O/Q2|W33|E2|R1|T0|Y1|U34.2"
    ]
    output = multiple_qr_decompress(arr, SCHEMA)
    if len(output["sub"]) != 0:
        csv_subj(output["sub"])
    if len(output["obj"]) != 0:
        csv_obj(output["obj"])

test_run()