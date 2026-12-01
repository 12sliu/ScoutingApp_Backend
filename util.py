import json

def schema_load():
    with open('scout_schema.json', 'r') as f:
        return json.load(f)