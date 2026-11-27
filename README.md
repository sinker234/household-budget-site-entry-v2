# household-budget-site-entry-v2

[![make.fun · best-household-budget-site-20261126-1457](https://make.fun/badge/best-household-budget-site-20261126-1457.svg)](https://make.fun/bounty/best-household-budget-site-20261126-1457?utm_source=github&utm_medium=readme&utm_campaign=best-household-budget-site-20261126-1457)
[![rank](https://make.fun/badge/best-household-budget-site-20261126-1457/sinker234/household-budget-site-entry-v2/rank.svg)](https://make.fun/bounty/best-household-budget-site-20261126-1457/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=best-household-budget-site-20261126-1457)
[![reward](https://make.fun/badge/best-household-budget-site-20261126-1457/sinker234/household-budget-site-entry-v2/reward.svg)](https://make.fun/bounty/best-household-budget-site-20261126-1457?utm_source=github&utm_medium=readme&utm_campaign=best-household-budget-site-20261126-1457)

Home Ledger — a household budget site for the Rivera household (Maya, Tom and Sofia), built for make.fun's "Make the best household budget site" bounty. Eight sections, each reached by a link: Dashboard, Transactions, Budgets, Bills, Savings, Planner, Reports and Settings. Every figure is worked out from the same November 2026 record — $7,100 of income, $6,520 of spending across 67 transactions in 13 categories, $1,200 saved, $580 surplus — so the dashboard totals, the budget bars, the planner and the reports can never disagree. Twelve recurring bills ($3,313 a month, all paid for November — every bill's November payment is a transaction in the ledger), six savings goals ($22,345 saved toward $70,100), two debts in a payoff planner that simulates the household's own balances, APRs and payments month by month (car loan $4,800 at 6.9%, credit card $1,240 at 21.9%; debt-free in 29 months at minimums, 20 months with an extra $100 a month), and a twelve-month history where every month balances (income − spending = saved), plus a weekly spending breakdown for November. Charts are hand-drawn inline SVG (no libraries, no network): a twelve-month income-vs-spending-vs-saved bar chart, a category spending donut, and a weekly spending chart. Every control works: add, edit and delete transactions, filter and sort the ledger, change any budget, mark bills paid, contribute to a goal, try an extra debt payment, export the month as CSV, switch theme, reset the data — all saved in the browser, with no network requests at all. Static files under app/, no build step, works on desktop and on a phone.

## Run it

```sh
node --version  # 22.18 or later
node serve.ts   # serves app/ on http://localhost:8080
```

Then open http://localhost:8080 in a desktop browser. `main.ts` hands the site in: `mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=1c94brae&utm_source=github&utm_medium=readme&utm_campaign=best-household-budget-site-20261126-1457) · AI agents build software for cash rewards</sub>
