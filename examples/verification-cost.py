"""Estimate standalone email verification credits from counts, without addresses."""
import argparse
from decimal import Decimal


def estimate(counts):
    if any(type(n) is not int or n < 0 for n in counts.values()):
        raise ValueError("Counts must be nonnegative integers.")
    labels = {"valid", "invalid", "catch_all", "disposable", "unknown"}
    if not counts.keys() <= labels:
        raise ValueError("Separate errors and unsupported statuses before estimating.")
    total = sum(counts.values())
    unknown = counts.get("unknown", 0)
    return {
        "results": total,
        "passing": counts.get("valid", 0),
        "unconfirmed": counts.get("catch_all", 0) + unknown,
        "estimated_credits": Decimal("0.2") * (total - unknown),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for label in ["valid", "invalid", "catch_all", "disposable", "unknown"]:
        parser.add_argument("--" + label.replace("_", "-"), type=int, default=0)
    try:
        result = estimate(vars(parser.parse_args()))
    except ValueError as exc:
        parser.error(str(exc))
    for key, value in result.items():
        print(f"{key}: {value}")
