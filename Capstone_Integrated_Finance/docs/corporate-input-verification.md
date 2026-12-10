# Corporate input verification — December 10, 2026

Every `OPENING` field and the share proxy match the [July 26 10-Q](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000075/nvda-20260726.htm), with annual revenue from the [fiscal 2026 10-K](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000021/nvda-20260125.htm). Filing millions become model billions. Aggregations:

| Model field | Filing values, millions |
|---|---:|
| Securities | 34,143 + 42,783 |
| Other assets | 5,390 + 21,125 + 12,159 + 51,157 + 15,746 |
| Debt | 1,000 + 32,366 |
| Other liabilities | 4,985 + 10,918 |
| Trailing revenue | 215,938 + 177,837 - 90,805 |
| Diluted quarterly share proxy | 24,285 |

Remaining opening fields match directly. `decision_checks.py` checks the mapping; `evidence/decision-checks-dec10.json` stores all values. Historical transcription is verified; forecast assumptions remain judgments. This is not an audit opinion or a refresh to December. The unused `HISTORY` reporting array is outside the live calculation path.

The bridge includes cash and marketable securities less debt, excludes non-marketable investments as a separate addition, and uses debt carrying value. Quarterly weighted-average shares are a proxy for outstanding diluted shares. These conventions remain explicit modeling choices.
