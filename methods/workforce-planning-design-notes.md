# Workforce planning design notes

Design points that decide whether a workforce model works after go-live.

## Grain
Plan by worker for existing employees, and by position or role for open roles (TBH). Planning only by headcount number hides salary mix and start dates.

## Source of truth
The HR system owns worker data: ID, cost center, job, salary, hire and termination dates. The plan should load this, not retype it. Decide which fields planners may override, for example a planned merit date.

## Load frequency
Reload worker data before each forecast cycle at minimum. Between loads, the plan drifts: new hires missing, leavers still costed, merit not reflected. Check the load with a field-by-field comparison. See the workforce plan check agent in [finance-ai-agents](https://github.com/krishnafitech/finance-ai-agents).

## Cost elements
List every cost element and its rule before building: base salary, merit and its effective month, bonus target, benefits as percent or per head, payroll taxes with any annual caps, allowances, and commissions. Write the rule in plain words first, then build the formula.

## Open roles (TBH)
Every open role needs a start date, cost center, job and salary band. Track start date slippage. Most TBH roles start later than planned, which makes personnel cost forecasts too high.

## Transfers and reorgs
Decide how a worker moving cost center mid-year shows in the plan: split by month, or moved in full from the transfer date. Agree this with finance before build.

## Reporting
Provide headcount and FTE by month, cost by element, open roles by status, and budget vs actual headcount. Keep salary detail visible only to roles that need it.
