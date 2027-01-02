# Purchase-to-Pay Analytics: Reducing Payment Blocks

**More than 1 in 5 purchase-order items encounter a payment block.** Blocked cases take 85.0 days at the median, against 58.2 for the rest.

This project finds where the blocks are, tests one likely cause, and sets out where to act first.

## Key Finding
In the invoice-before-goods-receipt purchase category (221,010 cases), **29.7% of blocked cases had the invoice recorded before the goods receipt**, against 0.3% of unblocked cases. This explains part of the blocks, not all of them.

Each percentage is a share of the cases in that group that have both dates recorded: the blocked group has 53,634 cases (0.4% lack a date) and the unblocked group 167,376 (12.9% lack a date). It is not the share of invoice-first cases that were blocked. The comparison uses the first recorded goods receipt and invoice receipt in each case.

**Recommendation:** record goods receipts sooner, and investigate the remaining causes, starting with Packaging.

[Read the full case study](CaseStudy/P2P_Case_Study.pdf)

## Business Problem
More than one in five purchase cases is held by a payment block. Each block is an exception that someone has to resolve before the supplier can be paid. Longer cycles may strain supplier relationships and make cash planning harder, although this data does not measure those effects.

**Decision to make:** where should procurement and accounts payable spend their limited time?

## Where to Start
| Spend area | Estimated blocked cases | Block rate | Extra median days | Priority |
|---|---|---|---|---|
| Packaging | 28,870 | 26.4% | +25.8 | 1. Investigate first |
| Sales | 13,700 | 20.8% | +5.0 | 2. Second wave |
| Latex & Monomers | 1,420 | 28.4% | +34.8 | 3. Targeted check |

Packaging and Sales hold about 76% of blocked cases. Latex & Monomers has the highest rate but few cases.

## 90-Day Action Plan
| When | Action | Suggested owner |
|---|---|---|
| Days 1-30 | Record a reason for each block and check why receipts are recorded after invoices | Accounts payable |
| Days 31-60 | Pilot fixes with selected Packaging suppliers and sites | Procurement and warehouse |
| Days 61-90 | Scale what works, then review Sales and sample Latex & Monomers | Process owner |

**Proposed pilot targets (not achieved results):**
- Packaging block rate: from 26.4% to 22% or lower.
- Invoices recorded before goods receipt: from 7.1% to 4% or lower.

The 7.1% baseline is the share of Packaging cases in the invoice-before-goods-receipt category with both dates recorded, blocked and unblocked together, where the invoice was recorded first. The 26.4% block rate covers all Packaging cases.

## Potential Impact
Illustrative scenarios for the invoice-before-goods-receipt flow, not forecasts:

| Reduction in blocked cases | Fewer blocked cases | Overall block rate | Handling hours avoided |
|---|---|---|---|
| 10% | about 5,400 | 20.1% | about 1,800 |
| 25% | about 13,400 | 16.9% | about 4,500 |
| 50% | about 26,800 | 11.6% | about 8,900 |

These scenarios are illustrative. Each reduction applies to the 53,634 blocked cases in this category, while the overall block rate uses all 251,734 cases as its denominator (55,934 blocked today). Handling hours assume 20 minutes per avoided blocked case, which has not been measured. They do not represent measured financial savings.

## Risks and Limits
- Removing blocks without fixing causes could allow wrong or duplicate payments, so matching controls should stay.
- Most blocks are still unexplained.
- Recorded dates cannot show whether goods arrived late or were only posted late.

## Repository Structure

```text
Purchase-to-Pay-Analytics/
├── CaseStudy/       Business case study (PDF)
├── Dashboard/       Power BI file and page images
├── Dataset/         Dataset source and documentation
├── Jira/            90-day operational improvement plan
├── Python/          Data preparation and analysis
└── README.md
```

- [Full case study (PDF)](CaseStudy/P2P_Case_Study.pdf)
- [Power BI file (PBIX)](Dashboard/Pay_TO_Payment.pbix)
- [prepare_cases.py](Python/prepare_cases.py)
- [goods_receipt_test.py](Python/goods_receipt_test.py)

## Business Questions Answered
| Question | Answer |
|---|---|
| How many cases are blocked? | 22.2% of 251,734 |
| Do blocked cases take longer? | Yes, 26.8 days longer at the median (an association) |
| Which area has the most blocked cases? | Packaging (about 28,870) |
| Which area has the highest block rate? | Latex & Monomers (28.4%) |
| What drives some of the blocks? | Invoices recorded before the goods receipt |

## Dashboard Overview
**Overview:** headline measures, spend areas ranked by block rate, and median waits.

![Overview](Dashboard/overview.png)
*Overview*

**Actions:** blocked vs not blocked duration, purchase types, possible causes and recommended actions. The case study adds Sales as the second area to tackle.

![Causes & Actions](Dashboard/actions.png)
*Causes & Actions*

**Process:** process maps for the main flow, 2-way match and consignment.

![Process Map](Dashboard/process.png)
*Process Map*

## Dataset
This project uses the BPI Challenge 2019 purchase-order event log.

| Attribute | Details |
|---|---|
| Events | 1,595,923 |
| Cases | 251,734 |
| Process | Purchase-to-Pay |
| Source | BPI Challenge 2019 |

The original dataset is publicly available through [4TU.ResearchData](https://doi.org/10.4121/uuid:d06aff4b-79f0-45e6-8ec8-e19730c248f1).

For dataset details, source information and citation, see the [Dataset Documentation](Dataset/README.md).

The raw dataset is not included in this repository.

## Data Preparation and Analysis (Python)
- `prepare_cases.py` builds one row per case. A case is **blocked** if it has a *Set Payment Block* or *Remove Payment Block* event.
- `goods_receipt_test.py` compares receipt timing and quantity changes for blocked and unblocked cases.

## Tools Used
Python (pandas, Google Colab), ProM Lite, Power BI (DAX), Jira (90-day operational improvement planning).

## How to Use This Project
1. Read the case study for the conclusions.
2. Download `Dashboard/Pay_TO_Payment.pbix` and open it in Power BI Desktop.
3. To rebuild the data, save the event log as `bpi2019_full.csv` in Google Drive and run the scripts in Colab, in the order above.

## What I Learned
- A high block rate is not the same as a high number of blocked cases.
- A difference between two groups does not prove that one causes the other.
- Testing a likely cause showed it explains only part of the problem.
