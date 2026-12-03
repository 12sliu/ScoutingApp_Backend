from QR.input_qr import get_qr, multiple_qr_decompress
from util import schema_load, csv_subj, csv_obj


def test_run():
    SCHEMA = schema_load()

    arr = ["A5|B21221|DTest|C1|EH|S/03|12|B5|C5|L4|M5|N4|V4|X4|Z5||2|/64/wejo1H8bfPA=",
           "A5|B21221|DTest|C1|EH|O/.4|02|33|E4|Q5|R5|T5|U4|W4|Y5||2|/69/5HYNx6Ph-OFA",
           "A5|B21221|DTest|C1|EH|O/.6|06|14|23|34|42|64|73|84|96|E5|Q6|R6|T6|U5|W6|Y6||4|/240/7UDLmh58oGXNDzSgZc0PPFAy5oeerP-c2uIGXNa6",
           "A5|B21221|DTest|C1|EH|S/03|14|34|44|54|B5|C4|L4|M4|N5|V4|X5|Z5||2|/72/2SnPQWj6OmHG"
    ]
    output = multiple_qr_decompress(arr, SCHEMA)
    if len(output["sub"]) != 0:
        csv_subj(output["sub"])
    if len(output["obj"]) != 0:
        csv_obj(output["obj"])

test_run()