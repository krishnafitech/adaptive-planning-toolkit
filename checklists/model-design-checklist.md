# Adaptive Planning model design checklist

Use this before you build, and again before user testing. Each line is a question that causes rework when nobody asks it early.

## Scope and outcomes
- [ ] Which decisions does this model support (budget, rolling forecast, workforce, capex, revenue)?
- [ ] Which reports must the CFO and the business see on day one? Design backwards from them.
- [ ] Planning frequency: annual budget only, monthly forecast, or both?
- [ ] Planning grain: monthly or quarterly? Detail by cost center, by project, by product?
- [ ] What stays in Excel or another tool, on purpose?

## Organization levels
- [ ] Does the level hierarchy match how people own a budget, not only the legal entity chart?
- [ ] Who owns each level, and who approves it?
- [ ] Are there elimination levels for intercompany?
- [ ] Is each level's currency defined?
- [ ] How do reorgs during the year get handled (new levels, moved levels, history)?

## Accounts
- [ ] GL accounts match the ERP chart of accounts at the agreed rollup, not every natural account.
- [ ] Clear split between GL accounts, metric accounts and assumptions.
- [ ] Every calculated account has one owner and a written formula purpose.
- [ ] Sign convention agreed (revenue and expense) and the same in ERP, Adaptive and reports.
- [ ] No account exists only for one report. Use report formatting instead.

## Dimensions and attributes
- [ ] Each dimension answers a real reporting or planning question.
- [ ] Dimension values come from a source system where possible, not typed by hand.
- [ ] Planned at the dimension, or reported only? Planning on many dimensions makes sheets heavy.
- [ ] Attributes used for grouping instead of new dimensions where possible.

## Sheets
- [ ] Standard sheets for simple account-by-time entry.
- [ ] Modeled sheets for row-based planning (workers, projects, assets, contracts).
- [ ] Cube sheets for multi-dimensional entry (product by region by channel).
- [ ] Each sheet has one clear purpose and a named owner.
- [ ] Data entry cells are limited to what users must enter. Everything else is calculated.

## Versions and time
- [ ] Version list agreed: actuals, budget, forecast versions, scenarios.
- [ ] How forecasts roll: which months come from actuals, which are planned.
- [ ] When versions get locked, and who can unlock.
- [ ] Fiscal calendar and any quarter or year that differs from the calendar year.

## Integration
- [ ] Actuals source, load frequency, grain and owner.
- [ ] Mapping tables for accounts, levels and dimensions, and who maintains them.
- [ ] Workforce data source and fields (worker, position, salary, cost center, dates).
- [ ] A reconciliation check after every load (see scripts/load_validation.py).
- [ ] What happens when a new GL account or cost center appears in the ERP.

## Security
- [ ] Roles defined by job, not by person.
- [ ] Level access matches budget ownership.
- [ ] Sensitive data (salaries) limited to the right roles.

## Performance and maintenance
- [ ] Formula count and modeled sheet row counts estimated for the largest level.
- [ ] Avoid long chains of calculated accounts that reference each other across sheets.
- [ ] A model document that lists every calculated account and its purpose.
- [ ] Admin handover plan: who maintains the model after go-live.
