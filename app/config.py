import json
import os


def load_config(path):
    if os.path.getsize(path) == 0:
        return {}
    with open(path) as f:
        return json.load(f)
