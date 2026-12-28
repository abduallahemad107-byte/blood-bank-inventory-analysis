# Blood Bank Inventory Analysis (Python)

Analysis of 3,000 blood units using **synthetic data** (no real patient or hospital data).

![Dashboard](dashboard.png)

## Questions
- Which blood groups are collected most?
- How many units expire, and in which groups?

## Findings
- Overall wastage (expired units): 3.3%.
- AB groups expire more often (8.1%) than the other groups (2.9%).
- Packed RBCs expire at 6.6%, plasma at 0.0%, as RBCs have a shorter shelf life.

## Recommendations
- Set lower collection targets for AB groups.
- Issue the oldest units first and review units close to expiry every day.

## Tools
Python, pandas, matplotlib

## Run
`pip install pandas matplotlib` then `python analysis.py`

*The data was generated for practice, so these findings show the method and are not real results.*
