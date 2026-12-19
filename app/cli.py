import sys

from app.config import load_config


def main():
    cfg = load_config(sys.argv[1])
    print(cfg.get("name", "app"))
