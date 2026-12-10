"""Map formula dependencies in a planning model you did not build.

Problem: when you inherit an Adaptive Planning model, the first question is
"what feeds what?". Reading formulas one account at a time is slow, and
circular or dead logic is easy to miss.

Input: a CSV of accounts and their formulas, for example copied from the
account settings or a metadata export:
  Account_Code, Account_Type, Formula

The script finds account references in each formula, then reports:
  - calculation order (inputs first, final results last)
  - circular references
  - accounts that nothing uses (possible dead logic)
  - accounts referenced in formulas that do not exist in the list
  - the most connected accounts (where a change has the widest effect)

Reference pattern: Adaptive formulas reference accounts as ACCT.Code,
cube and modeled accounts as ACCT.Sheet_Prefix.Code, and global assumptions
as ASSUM.Code (see "Reference: Formula Syntax for Account References and
Modifiers" in the Adaptive Planning documentation). ACCT.this (the current
account) and ROW references (modeled sheet columns) are ignored here.

Run:  python formula_dependency_map.py            (uses sample_data/formulas.csv)
      python formula_dependency_map.py my_formulas.csv
"""
import os
import re
import sys
from collections import defaultdict

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
REF_PATTERN = re.compile(r"\b(?:ACCT|ASSUM)\.([A-Za-z0-9_]+(?:\.[A-Za-z0-9_]+)*)", re.IGNORECASE)
SKIP = {"this"}

SAMPLE = """Account_Code,Account_Type,Formula
Headcount,Metric,
Salary_Rate,Assumption,
Benefits_Pct,Assumption,
Salaries,Calculated,ACCT.Headcount * ASSUM.Salary_Rate / 12
Benefits,Calculated,ACCT.Salaries * ASSUM.Benefits_Pct
Personnel_Cost,Calculated,ACCT.Salaries + ACCT.Benefits
Units,Metric,
Price,Assumption,
Revenue,Calculated,ACCT.Units * ASSUM.Price
Commission,Calculated,ACCT.Revenue * ASSUM.Commission_Rate
Bonus_Pool,Calculated,ACCT.Operating_Income * 0.05
Operating_Income,Calculated,ACCT.Revenue - ACCT.Personnel_Cost - ACCT.Commission - ACCT.Bonus_Pool
Old_Allocation,Calculated,ACCT.Personnel_Cost * 0.1
Personnel.Headcount,Modeled,
Recruiting_Cost,Calculated,ACCT.Personnel.Headcount[time=this-1] * 5000 + ACCT.this[time=this-1] * 0
"""


def load(path):
    if path is None:
        os.makedirs(os.path.join(HERE, "sample_data"), exist_ok=True)
        path = os.path.join(HERE, "sample_data", "formulas.csv")
        with open(path, "w") as f:
            f.write(SAMPLE)
    return pd.read_csv(path).fillna("")


def build_graph(df):
    deps = {r.Account_Code: sorted({m for m in REF_PATTERN.findall(str(r.Formula)) if m.lower() not in SKIP})
            for r in df.itertuples()}
    users = defaultdict(set)
    for acct, refs in deps.items():
        for ref in refs:
            users[ref].add(acct)
    return deps, users


def find_cycles(deps):
    cycles, state, stack = [], {}, []

    def visit(n):
        state[n] = "open"; stack.append(n)
        for m in deps.get(n, []):
            if state.get(m) == "open":
                cycles.append(stack[stack.index(m):] + [m])
            elif m not in state:
                visit(m)
        stack.pop(); state[n] = "done"

    for n in deps:
        if n not in state:
            visit(n)
    return cycles


def calc_order(deps):
    order, done = [], set()
    remaining = dict(deps)
    while remaining:
        ready = [a for a, refs in remaining.items() if all(r in done or r not in deps for r in refs)]
        if not ready:  # what is left is part of a cycle
            order.append(("CYCLE", sorted(remaining)))
            break
        for a in sorted(ready):
            order.append((len(order) + 1, a)); done.add(a); remaining.pop(a)
    return order


def main(path=None):
    df = load(path)
    deps, users = build_graph(df)
    known = set(deps)
    missing = sorted({r for refs in deps.values() for r in refs} - known)
    has_formula = {a for a, refs in deps.items() if refs}
    unused = sorted(a for a in has_formula if not users.get(a))
    cycles = find_cycles(deps)
    reach = {a: len(users.get(a, ())) for a in known}

    print("Calculation order:")
    for step, acct in calc_order(deps):
        print(f"  {step}: {acct}")
    print("\nCircular references:", cycles or "none")
    print("Referenced but not defined:", missing or "none")
    print("Calculated accounts nothing uses (check if they are final results or dead logic):", unused or "none")
    print("Most used accounts:", sorted(reach.items(), key=lambda x: -x[1])[:5])


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
