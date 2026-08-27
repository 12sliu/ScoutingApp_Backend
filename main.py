print("Ready. Scan a QR code...")

while True:
    scanned_data = input()

    if scanned_data.strip():
        print("QR code contents:", scanned_data)