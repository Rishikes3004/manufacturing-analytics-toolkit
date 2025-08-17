# Manufacturing Analytics Toolkit

Utilities for fast, repeatable manufacturing analysis: **Pareto**, **Control Charts**, **Capability (Cp/Cpk)**, and **Root Cause** helpers. Clean, interview-ready examples with sample data.

## Highlights
- `notebooks/01_pareto_and_rca.ipynb` – Identify top defects & suggest countermeasures
- `notebooks/02_spc_control_charts.ipynb` – Individuals/Xbar-R charts & basic rules
- `scripts/pareto_analysis.py` – Pareto computation & plot
- `scripts/spc_control_chart.py` – Simple I-MR chart generator

## Getting Started
```bash
pip install -r requirements.txt
python scripts/pareto_analysis.py --csv data/sample/defects.csv --category defect_type --value count
python scripts/spc_control_chart.py --csv data/sample/cycle_time.csv --value cycle_time
```

## Example Impact Statement
*Reduced rework by 20% by using Pareto + 5 Whys to focus on the top 2 defect modes; used control charts to detect drift early and prevent 3 hours/week of downtime.*

---
**Author**: Rishikes Ramachandran • 2025-08-17
