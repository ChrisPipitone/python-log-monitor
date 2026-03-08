import argparse


def run_cli():
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["run", "metrics"])
    args = parser.parse_args()

    print(f"Command: {args.command}")
