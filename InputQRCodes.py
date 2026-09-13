import sys

def get_qr():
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
        time.sleep(1)
    return qr_codes