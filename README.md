# Governed Customer Transactions Warehouse (Microsoft Fabric)

I wanted one project that covers three things recruiters keep asking about: **SQL, Power BI and data governance**. Microsoft Fabric has all of them under one roof, so I built the whole thing there, start to finish, with a fake bank.

![Report](images/report.jpg)

## What it does
A small banking dataset (16 branches, 5,000 customers, 7,000 accounts, 200,000 transactions) lives in a Fabric Warehouse. A semantic model sits on top, and a Power BI report answers plain business questions:

- Which cities and branches bring in the most spend?
- How do people pay: UPI, card, ATM, NEFT?
- Where does the money go (bills, groceries, rent...)?
- Which channel has the most flagged (suspicious) transactions? About 0.62% of all transactions are flagged.

## The data is made up
All data is synthetic, generated with `scripts/generate_data.py`. No real customer or employer data anywhere. The repo has the small tables in full and a 20k-row sample of transactions (run the script to get all 200k).

## How it's built
1. Generated the CSVs and loaded them into a Fabric **Lakehouse** (`lh_bank`).
2. Copied them into a **Warehouse** (`wh_bank`) with T-SQL, see `sql/`.
3. Built a **Direct Lake semantic model** (`sm_bank`) with relationships branches → customers → accounts → transactions (`images/relationships.png`).
4. Wrote the DAX measures (`dax/measures.dax`).
5. Built the Power BI report with a light theme, clickable slicers for customer segment and region, and a heading on every chart.

## Governance, done with Fabric's own tools (no code)
- **Row-level security:** a `Branch1_Manager` role that only sees branch 1. Honest note: Fabric's "Test as role" isn't supported for Direct Lake models with single sign-on, so I defined the role but couldn't test it that way.
- **Endorsement:** the semantic model is marked **Promoted** so colleagues know it's the one to use.
- **Lineage:** you can see the whole chain, warehouse → semantic model → report, in the workspace lineage view.

![Lineage](images/lineage.jpg)

## Things I'd improve
A monthly trend (needs a date table), orange/pastel accents, and the blank tile in the slicers.

## Tools
Microsoft Fabric (Warehouse, Lakehouse, Direct Lake, Power BI), T-SQL, DAX, Python.
