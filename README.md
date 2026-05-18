# Vendor Performance Scorecard

**Domain:** Supply Chain Analytics  
**Tools:** Python, Pandas, Matplotlib  


## What I Built
A weighted vendor scoring system that evaluates 12 vendors across 5 dimensions and classifies them into actionable tiers.

## Scoring Weights
| Dimension | Weight | Rationale |
|---|---|---|
| Quality Score | 30% | Directly impacts end product |
| On-Time Delivery | 25% | Supply chain continuity |
| Cost Variance | 20% | Budget predictability |
| Compliance Score | 15% | Regulatory & audit risk |
| Responsiveness | 10% | Operational agility |

## Vendor Classifications
| Tier | Score Range | Action |
|---|---|---|
| Preferred Vendor | ≥80 | Increase share of business |
| Approved Vendor | 65–79 | Maintain current volumes |
| Conditional | 50–64 | Performance improvement plan |
| Under Review | <50 | Consider replacement |

## Key Outputs
- Risk matrix: spend vs defect rate (prioritise high-spend, high-defect vendors)
- Metric breakdown comparison for top 4 vendors
- Classification distribution across the portfolio


## How to Run
```bash
pip install pandas numpy matplotlib
python vendor_scorecard.py
```

## Output Files
- `vendor_scorecard.csv` — all vendors with scores and classifications
- `vendor_scorecard_analysis.png` — 4-chart scorecard dashboard
