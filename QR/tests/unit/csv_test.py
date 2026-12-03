from util import _csv_write_line, csv_obj


def test_csv():
    _csv_write_line([3, 4, "amogus is TUFF"], "what.csv")

def test_csv_loop():
    for i in range(10):
        _csv_write_line([i**3, i-1, "amogus is TUFF"], "what.csv")

def test_csv_obj():
    for i in range(10):
        csv_obj([{'schemaVersion': 5, 'teamNumber': 21221, 'scoutName': 'TEST', 'matchNumber': 1, 'compressionType': 'N', 'fieldAwareness': 1, 'defense': 1, 'reliability': 1, 'defendedOn': False, 'deadRobot': False, 'matchNotes': '', 'teamNotes': '', 'agility': 1}])
