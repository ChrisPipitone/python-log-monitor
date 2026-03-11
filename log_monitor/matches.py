import re


def find_matches(line: str, patterns: list[dict]) -> list[dict]:
    matches = []
    for pattern in patterns:
        regex = pattern["regex"]
        if re.search(regex, line):
            matches.append(pattern)

    return matches
