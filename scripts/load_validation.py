"""Validate an actuals load from the ERP into Adaptive Planning.

Problem: after every actuals load someone asks "does Adaptive match the GL?"
The check is usually done by hand in Excel, one account at a time.

This script compares two exports:
  1. ERP trial balance (for example a Workday Financials report export)
  2. Adaptive Planning actuals export (for example a sheet or report export)
using a mapping file from ERP ledger account / cost center to Adaptive account / level.

It reports:
  - breaks by Adaptive account x level x period, above a tolerance
  - ERP rows that have no mapping (the most common cause of breaks)
  - Adaptive rows with no ERP source (manual or stale data)

Run:  python load_validation.py                 (creates and uses sample files)
      python load_validation.py erp.csv adaptive.csv mapping.csv

Columns
  erp.csv:      Ledger_Account, Cost_Center, Period, Amount
  adaptive.csv: Account, Level, Period, Amount
  mapping.csv:  Ledger_Account, Cost_Center, Account, Level
                (Cost_Center may be * to map all cost centers of a ledger account)
"""
import os
import sys

import numpy as np
import pandas as pd

TOLERANCE = 1.0  # currency units
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "outputs")


def make_samples(folder):
    rng = np.random.default_rng(1)
    os.makedirs(folder, exist_ok=True)
    gl = ["6100", "6200", "6300", "6400", "4000"]
    ccs = ["100", "200", "300"]
    periods = ["2026-04", "2026-05", "2026-06"]
    erp = pd.DataFrame([[a, c, p, round(rng.uniform(1e4, 9e4), 2)] for a in gl for c in ccs for p in periods],
                       columns=["Ledger_Account", "Cost_Center", "Period", "Amount"])
    erp = pd.concat([erp, pd.DataFrame([["6500", "200", "2026-06", 18250.0]], columns=erp.columns)])  # new GL, unmapped
    names = {"6100": "Salaries", "6200": "Travel", "6300": "Software", "6400": "Rent", "4000": "Revenue"}
    lv = {"100": "Sales", "200": "Engineering", "300": "Finance"}
    mapping = pd.DataFrame([[a, "*", names[a], None] for a in gl], columns=["Ledger_Account", "Cost_Center", "Account", "Level"])
    mapping = pd.concat([mapping.assign(Cost_Center=c, Level=lv[c]) for c in ccs])
    m = erp.merge(mapping, on=["Ledger_Account", "Cost_Center"])
    ad = m.groupby(["Account", "Level", "Period"], as_index=False).Amount.sum()
    ad.loc[(ad.Account == "Travel") & (ad.Level == "Sales") & (ad.Period == "2026-06"), "Amount"] -= 4200  # late journal
    ad = pd.concat([ad, pd.DataFrame([["Consulting", "Finance", "2026-05", 7000.0]], columns=ad.columns)])  # manual entry
    erp.to_csv(f"{folder}/erp_trial_balance.csv", index=False)
    ad.to_csv(f"{folder}/adaptive_actuals.csv", index=False)
    mapping.to_csv(f"{folder}/mapping.csv", index=False)
    return [f"{folder}/{n}" for n in ("erp_trial_balance.csv", "adaptive_actuals.csv", "mapping.csv")]


def apply_mapping(erp, mapping):
    exact = mapping[mapping.Cost_Center != "*"]
    wild = mapping[mapping.Cost_Center == "*"].drop(columns="Cost_Center")
    m = erp.merge(exact, on=["Ledger_Account", "Cost_Center"], how="left")
    miss = m.Account.isna()
    if miss.any() and not wild.empty:
        filled = m.loc[miss, erp.columns].merge(wild, on="Ledger_Account", how="left")
        filled.index = m.index[miss]
        m.loc[miss, ["Account", "Level"]] = filled[["Account", "Level"]]
    return m


def validate(erp, adaptive, mapping):
    for df in (erp, adaptive, mapping):
        for c in df.columns:
            if c != "Amount":
                df[c] = df[c].astype(str)
    m = apply_mapping(erp, mapping)
    unmapped = m[m.Account.isna() | m.Account.eq("nan")]
    src = m.drop(unmapped.index).groupby(["Account", "Level", "Period"]).Amount.sum().rename("ERP")
    tgt = adaptive.groupby(["Account", "Level", "Period"]).Amount.sum().rename("Adaptive")
    rec = pd.concat([src, tgt], axis=1).fillna(0).reset_index()
    rec["Difference"] = (rec.Adaptive - rec.ERP).round(2)
    rec["Status"] = np.select(
        [rec.Difference.abs() <= TOLERANCE, rec.ERP.eq(0), rec.Adaptive.eq(0)],
        ["OK", "In Adaptive only", "In ERP only"], "Amount break")
    return rec, unmapped


def main(paths):
    os.makedirs(OUT, exist_ok=True)
    erp, adaptive, mapping = (pd.read_csv(p, dtype=str) for p in paths)
    erp["Amount"] = erp.Amount.astype(float)
    adaptive["Amount"] = adaptive.Amount.astype(float)
    rec, unmapped = validate(erp, adaptive, mapping)
    rec.to_csv(f"{OUT}/reconciliation.csv", index=False)
    unmapped.to_csv(f"{OUT}/unmapped_erp_rows.csv", index=False)
    breaks = rec[rec.Status != "OK"]
    print(f"Checked {len(rec)} account x level x period cells. OK: {(rec.Status == 'OK').sum()}. "
          f"Breaks: {len(breaks)}. Unmapped ERP rows: {len(unmapped)} "
          f"(amount {unmapped.Amount.sum():,.2f}).")
    if len(breaks):
        print(breaks.to_string(index=False))
    if len(unmapped):
        print("\nUnmapped ERP rows (add these to the mapping):")
        print(unmapped[["Ledger_Account", "Cost_Center", "Period", "Amount"]].to_string(index=False))
    print(f"\nFiles in {OUT}")


if __name__ == "__main__":
    main(sys.argv[1:4] if len(sys.argv) == 4 else make_samples(os.path.join(HERE, "sample_data")))
