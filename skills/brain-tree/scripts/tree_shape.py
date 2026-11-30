#!/usr/bin/env python3
"""Count a complete N-ary tree with M splitting levels (root depth is zero)."""

import argparse
import json
import re
import sys


MAX_NODES = 5000
MAX_INPUT_DIGITS = 4000
MAX_COUNT_BITS = 12000
BUDGET_ERROR = (
    "arithmetic budget exceeded (4000 significant input digits; 12000 bits per count). "
    "Use formulas: leaf_count=N^M, internal_count=(N^M-1)/(N-1), "
    "total_count=(N^(M+1)-1)/(N-1)."
)


def integer(value):
    """Accept decimal integers without unbounded string-to-integer conversion."""
    if re.fullmatch(r"[+-]?[0-9]+", value) is None:
        raise argparse.ArgumentTypeError("must be a base-10 integer")
    digits = value.lstrip("+-").lstrip("0") or "0"
    if len(digits) > MAX_INPUT_DIGITS:
        raise argparse.ArgumentTypeError(BUDGET_ERROR)
    return (-1 if value.startswith("-") else 1) * int(digits)


def summary(n, m):
    # This lower bound rejects huge powers before allocation. Surviving powers
    # have fewer than twice MAX_COUNT_BITS bits, even before the exact check.
    if m * (n.bit_length() - 1) >= MAX_COUNT_BITS:
        raise ValueError(BUDGET_ERROR)
    leaves = n ** m
    internal = (leaves - 1) // (n - 1)
    total = leaves + internal
    if total.bit_length() > MAX_COUNT_BITS:
        raise ValueError(BUDGET_ERROR)
    return {
        "n": n, "m": m, "leaf_count": leaves,
        "internal_count": internal, "total_count": total,
    }


def node_list(n, m):
    """Enumerate breadth-first, with numeric sibling order and null root parent."""
    nodes = [{"id": "root", "parent_id": None, "depth": 0, "is_leaf": False}]
    for node in nodes:
        if node["is_leaf"]:
            continue
        depth = node["depth"] + 1
        prefix = "" if node["id"] == "root" else node["id"] + "."
        for child in range(1, n + 1):
            nodes.append({
                "id": prefix + str(child), "parent_id": node["id"],
                "depth": depth, "is_leaf": depth == m,
            })
    return nodes


def main():
    # Keep parsing/JSON conversion predictable on Python versions with a digit
    # limit, while retaining our own finite bounds on every accepted request.
    if hasattr(sys, "set_int_max_str_digits"):
        sys.set_int_max_str_digits(MAX_INPUT_DIGITS)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("N", type=integer, help="children per internal node (>= 2)")
    parser.add_argument("M", type=integer, help="splitting levels below the root (>= 1)")
    parser.add_argument("--nodes", action="store_true", help="list nodes (maximum 5000)")
    args = parser.parse_args()
    n, m = args.N, args.M
    if n < 2:
        parser.error("N must be an integer >= 2")
    if m < 1:
        parser.error("M must be an integer >= 1")

    if args.nodes:
        # At N >= 2 this loop refuses oversized trees within 13 iterations,
        # even when M itself is enormous.
        width = total = 1
        for _ in range(m):
            width *= n
            total += width
            if total > MAX_NODES:
                parser.error("--nodes exceeds 5000 total nodes; omit --nodes for a summary")
    try:
        result = summary(n, m)
    except ValueError as error:
        parser.error(str(error))
    if args.nodes:
        result["nodes"] = node_list(n, m)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
