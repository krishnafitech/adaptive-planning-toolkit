# Go-live readiness checklist

## Data
- [ ] Actuals loaded for all required history periods and reconciled to the GL.
- [ ] Workforce data loaded and reconciled to the HR headcount report.
- [ ] Opening balances and prior year comparatives checked by finance.
- [ ] Mapping tables reviewed and signed off.

## Model
- [ ] Every calculated account tested with a known input and expected output.
- [ ] Rollups checked at top level against an independent total.
- [ ] Versions set up, the right ones locked.
- [ ] Circular and unused formulas checked (see scripts/formula_dependency_map.py).

## Users
- [ ] Roles and level access tested with a real user from each role.
- [ ] Training done for planners and approvers, with a short guide for each.
- [ ] Planning calendar shared: open date, submission date, review date, lock date.

## Operations
- [ ] Integration schedules set and monitored, with an owner for failures.
- [ ] A support path agreed: who users contact and the response time.
- [ ] A cutover plan for the old tool or spreadsheets.
- [ ] A post go-live review date booked to capture fixes for the next cycle.
