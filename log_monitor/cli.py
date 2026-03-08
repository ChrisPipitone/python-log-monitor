import argparse
from log_monitor.config import load_config

def run_cli():
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["run", "metrics"])
    parser.add_argument("--config", default="configs/config.yaml")
    args = parser.parse_args()

    if args.command == "run":
        config = load_config(args.config)
        print("Loaded config:")
        print(config)
    elif args.command == "metrics":
        print("Metrics not implemented yet")
