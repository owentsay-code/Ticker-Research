# Corporate source spot-check — December 8, 2026

This supplements the inherited-source limitation; it does not refresh the frozen model or independently audit every input.

NVIDIA’s [July 26, 2026 Form 10-Q](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000075/nvda-20260726.htm) supports these reused inputs (filing USD millions → model USD billions):

| Input | Filing | Model |
|---|---:|---:|
| Cash | 22,443 | 22.443 |
| Marketable debt + equity securities | 34,143 + 42,783 | 76.926 |
| Accounts receivable | 63,059 | 63.059 |
| Inventory | 31,575 | 31.575 |
| Property/equipment | 14,285 | 14.285 |
| Debt carrying amount | 33,366 | 33.366 |
| Quarterly diluted weighted-average shares, millions → billions | 24,285 | 24.285 |
| Current/prior first-half revenue | 177,837 / 90,805 | 177.837 / 90.805 |

NVIDIA’s [fiscal 2026 results](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Fourth-Quarter-and-Fiscal-2026/) report $215.938 billion annual revenue. The inherited trailing-revenue calculation is therefore 215.938 + 177.837 − 90.805 = 302.970 billion.

These matches support scale and historical input transcription. Using all marketable equity securities in the equity bridge, holding shares constant, and choosing forecast growth, margins, WACC and terminal growth remain modeling judgments. A historical-input match does not validate those judgments or the NVIDIA-to-ACWI transmission assumption. No forecast or locked result was changed by this check.

December 10 update: the remaining live opening fields and aggregations were verified in [corporate-input-verification.md](corporate-input-verification.md). This earlier spot-check remains as dated history.
