import json
import csv
import pathlib
import os

PROJECT_ROOT = pathlib.Path(__file__).resolve().parent

"""
Loads the schema in from scout_schema.json
"""
def schema_load():
    schema_path = PROJECT_ROOT / "scout_schema.json"
    with schema_path.open(encoding="utf-8") as f:
        return json.load(f)

"""
Writes objective data to obj_data.csv file
"""
def csv_obj(data: list[dict]):
    # path = "csv/obj_data.csv"
    path = pathlib.Path(PROJECT_ROOT / "csv/obj_data.csv")
    _csv_write_qrs(path, data)

"""
Writes subjective data to subj_data.csv file
"""
def csv_subj(data: list[dict]):
    path = pathlib.Path(PROJECT_ROOT / "csv/subj_data.csv")
    _csv_write_qrs(path, data)

def _csv_write_qrs(path: str, data: list[dict]):
    # checks csv file is not empty and exists
    if not os.path.isfile(path) or os.path.getsize(path) == 0:
        _csv_write_line(list(data[0].keys()), path)
    for report in data:
        _csv_write_line(list(report.values()), path)

def _csv_write_line(values: list, file_name: str):
    with open(file_name, 'a', newline='') as csvfile:
        spamwriter = csv.writer(csvfile, delimiter='/',
                                quotechar='|', quoting=csv.QUOTE_MINIMAL)
        spamwriter.writerow(values)
# test_csv_obj()