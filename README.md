# Workday Adaptive Planning Toolkit

Checklists, templates, methods and Python scripts for designing, building, validating and supporting Workday Adaptive Planning models. Written from implementation and support work on FP&A, workforce planning and integration.

## What is inside

### Checklists
- [Model design checklist](checklists/model-design-checklist.md): scope, levels, accounts, dimensions, sheets, versions, integration, security and performance questions to settle before build
- [Go-live readiness checklist](checklists/go-live-readiness.md): data, model, users and operations

### Templates
- [Level design template](templates/level-design-template.csv): hierarchy, owners, approvers, currency, eliminations, source cost centers
- [Dimension design template](templates/dimension-design-template.csv): purpose, planned or reported, source, owner, volume

### Methods
- [Backtracing a model you did not build](methods/backtracing-an-existing-model.md)
- [Workforce planning design notes](methods/workforce-planning-design-notes.md)

### Scripts
| Script | What it does |
|---|---|
| [load_validation.py](scripts/load_validation.py) | Reconciles an ERP trial balance export with an Adaptive actuals export through a mapping file. Reports breaks by account, level and period, unmapped ERP rows, and Adaptive-only data. |
| [formula_dependency_map.py](scripts/formula_dependency_map.py) | Reads accounts and formulas, then gives calculation order, circular references, undefined references and unused calculated accounts. |

Both scripts create sample data when run with no arguments:

```
pip install -r requirements.txt
python scripts/load_validation.py
python scripts/formula_dependency_map.py
```

To use your own exports, see the column list at the top of each script.

## Notes
- No client models, data or configurations are included. All samples are made up.
- Check product behaviour against the official [Adaptive Planning documentation](https://doc.workday.com/adaptive-planning/en-us/), because features change with each release.
- Workday and Adaptive Planning are trademarks of Workday, Inc. This repo is not affiliated with Workday.

## Related
- [financeaidata](https://github.com/krishnafitech/financeaidata): 40 Python ML labs for ERP, EPM and FP&A
- [finance-ai-agents](https://github.com/krishnafitech/finance-ai-agents)
- [workday-integration-patterns](https://github.com/krishnafitech/workday-integration-patterns)
- [finance-data-architecture](https://github.com/krishnafitech/finance-data-architecture)

## License

MIT. Copyright (c) 2026 Krishna Singh. You may use, change and share this code if you keep the copyright notice. See [LICENSE](LICENSE).
