import json


def load_config(path):
    with open(path) as f:
        text = f.read()
    if not text.strip():
        return {}
    return json.loads(text)
