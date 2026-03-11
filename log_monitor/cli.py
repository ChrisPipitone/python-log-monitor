import argparse

from log_monitor.config import load_config
from log_monitor.matches import find_matches


def run_cli():
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["run", "metrics"])
    parser.add_argument("--config", default="configs/config.yaml")
    args = parser.parse_args()

    if args.command == "run":
        config = load_config(args.config)
        print("Loaded config:")
        print(config)

        # Search each configured log file
        for log_file in config["logs"]:
            print(f"Scanning {log_file} ...")
            # open the file
            with open(log_file, encoding="utf-8") as f:
                # find matches
                for line in f:
                    line = line.strip("\n")
                    matches = find_matches(line, config["patterns"])
                    # output results
                    for match in matches:
                        print(
                            f"[ALERT] pattern={match['name']} "
                            f"severity={match.get('severity', 'unknown')} "
                            f"line={line}"
                        )
    elif args.command == "metrics":
        print("Metrics not implemented yet")
