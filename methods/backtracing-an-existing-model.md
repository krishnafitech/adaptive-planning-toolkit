# Backtracing an Adaptive Planning model you did not build

When you take over a model for support or enhancement, you need to understand it before you change it. This is the order I follow.

## 1. Start from the outputs
List the reports and dashboards people actually use. Note the accounts on each. These are the end points of the model. Everything else exists to feed them, or it is dead logic.

## 2. Export the metadata
Export or copy the account list with types and formulas, the level hierarchy, dimensions, attributes and the version list. Keep them as files. You will search them many times.

## 3. Map formula dependencies
Run `scripts/formula_dependency_map.py` on the account list. It gives you:
- the calculation order from inputs to results
- circular references
- accounts nothing uses
- references to accounts that do not exist

## 4. Trace each output account back to its inputs
For each account on a key report, walk back through the dependency list until you reach data entry, an assumption, a loaded actual or a modeled sheet row. Write the chain down in one line, for example:

`Operating Income <- Revenue (Units x Price) - Personnel Cost (Salaries + Benefits) - Commission`

## 5. Find where data enters
For each input, record whether it is typed by users, loaded by integration, or set by an admin. Loaded data needs its source, schedule and mapping.

## 6. Test with one level
Pick one small level. Change one input, and check the expected change in the output. This confirms your reading of the logic.

## 7. Write the model document
One page per sheet: purpose, owner, inputs, calculated accounts, outputs. This becomes the handover document the model never had.

## Common findings
- Accounts kept for a report that nobody uses anymore.
- The same logic built twice in two sheets.
- Hard-coded numbers inside formulas instead of assumptions.
- Mapping tables that stopped being maintained, so new GL accounts never load.
