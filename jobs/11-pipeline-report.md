# Job 11: Monday pipeline report

**Area:** CRM. **For:** founders, sales leads and RevOps.

## What ChatGPT needs
- Your CRM connected, or a weekly export of deals as a spreadsheet.

## The prompt
> Job 11. Using my deals, write this week's pipeline report: new deals since last Monday, deals that moved stage, deals won and lost (with the reason if recorded), deals at risk (no activity in 14 days or past close date), and total pipeline by stage compared with last week if you have it. Then give me the 3 things to do this week, each tied to a named deal. Keep it to one screen. Use only the data; say "not recorded" where something is missing.

## Hand it over (computer use)
> Job 11, on my computer. Open my CRM's deals view in the browser, filter it to deals changed since last Monday, and read the deals from the screen. Then write the report. Read only. Do not change anything.

What it adds: it reads your pipeline straight from the CRM screen, with no export and no plugin.
Where it stops: it only reads. It changes nothing.

## What you get back
- A one-screen report you can paste into Slack or email
- Deals at risk, with the reason
- 3 actions for this week, each tied to a deal

## Make it run every week
Ask ChatGPT: "Run job 11 every Monday at 8am and send me the result." ChatGPT sets it up as a scheduled task. The full prompt is in [`scheduled/monday-pipeline-report.md`](../scheduled/monday-pipeline-report.md) on GitHub.

## Example (made-up company)
> **Week of Dec 21:** 3 new deals, 2 moved to Proposal, 1 won (Copperleaf), 1 lost (reason: not recorded).
> **At risk:** Oakbridge, no activity in 19 days.
> **This week:** 1) Send Oakbridge the setup plan. 2) Book the controller call at Fieldline. 3) Ask why the lost deal was lost and record it.

## Watch it
Recording coming soon: `recordings/11-pipeline-report.mp4`.

## What to check
- Totals against your CRM's own dashboard the first time.
- Lost reasons: if they are empty, fix that in the CRM so next week's report is useful.
