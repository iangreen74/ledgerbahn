# ledgerbahn

**Autonomous Bookkeeper** — AI agents that categorize, reconcile, and report on finances.

A multi-agent autonomous bookkeeping system. 7 specialized AI agents that continuously process transactions, maintain accurate books, and produce financial reports. Built on the [bahn](https://github.com/iangreen74/bahn) autonomous organization engine.

## Agents

| Agent | Role | Schedule |
|---|---|---|
| Ingester | Pulls bank feeds via Plaid, processes receipts/invoices, normalizes data | Every cycle |
| Categorizer | Classifies transactions against chart of accounts, learns patterns | Every cycle |
| Reconciler | Matches bank statements to book entries, flags discrepancies | Every cycle |
| Tax Strategist | Identifies deductions, estimates quarterly obligations, flags tax events | Every cycle |
| Report Generator | Produces P&L, balance sheet, cash flow, and custom reports | Every cycle |
| Compliance Checker | Verifies books against accounting standards, flags missing docs | Every cycle |
| CFO Advisor | Monthly executive summary with actionable financial recommendations | Every cycle |

## Pipeline

```
Ingester → Categorizer → Reconciler → Tax Strategist → Report Generator → Compliance Checker → CFO Advisor
    ↑                                                                                              |
    └──────────────────────────────── Financial Feedback Loop ───────────────────────────────────┘
```

## Quick Start

```bash
pip install -e ".[dev]"
cp .env.example .env  # configure Plaid keys
python3 -m ledgerbahn
```

## Part of the -bahn Family

Built on [bahn](https://github.com/iangreen74/bahn) | [ortobahn](https://github.com/iangreen74/ortobahn) | [rankbahn](https://github.com/iangreen74/rankbahn) | [pressbahn](https://github.com/iangreen74/pressbahn) | [hirebahn](https://github.com/iangreen74/hirebahn) | [complibahn](https://github.com/iangreen74/complibahn) | [lexbahn](https://github.com/iangreen74/lexbahn)

## License

MIT
