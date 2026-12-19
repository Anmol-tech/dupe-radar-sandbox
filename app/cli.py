import sys

from app.config import load_config


def main():
    verbose = "--verbose" in sys.argv
    args = [a for a in sys.argv[1:] if a != "--verbose"]
    cfg = load_config(args[0])
    if verbose:
        print(f"loaded {args[0]}: {cfg}")
    print(cfg.get("name", "app"))
