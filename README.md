<p align="center">
  <a href="https://frontal.so">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/frontal-logo-on-dark.svg">
      <img alt="Frontal" src="assets/frontal-logo-on-light.svg" height="40">
    </picture>
  </a>
</p>

<h1 align="center">Hand It to ChatGPT</h1>

<p align="center">
  <b>ChatGPT can now use your computer. Here are 12 GTM jobs you can hand over to it.</b><br>
  Call prep, replies, lead lists, competitor research, ads, CRM cleanup, pipeline reports and content. No code. Set up in 5 minutes.
</p>

<p align="center">
  <a href="#the-12-jobs">The 12 jobs</a> ·
  <a href="#quick-start">Quick start</a> ·
  <a href="#how-to-use-it">How to use it</a> ·
  <a href="#hand-it-your-computer">Computer use</a> ·
  <a href="#what-chatgpt-will-never-do">Safety</a> ·
  <a href="#faq">FAQ</a>
</p>

---

## What this is

A ready-made GTM team for ChatGPT. You set up one ChatGPT Project with our instructions and 3 files. Then you say **"Job 01"** and ChatGPT preps tomorrow's calls, or **"Job 07"** and it builds a battlecard for every competitor.

Every job works in normal ChatGPT. Each one also has a **Hand it over** version for ChatGPT's computer use, where ChatGPT works inside your own browser and apps, such as a CRM or sending tool with no ChatGPT plugin, and stops to ask you before anything is sent, saved or deleted.

The jobs follow the same rules Frontal uses to run GTM for B2B companies.

## The 12 jobs

| # | Job | Area | You get back |
|---|---|---|---|
| 01 | [Prep tomorrow's calls](jobs/01-call-prep.md) | Sales calls | One page per call: who, why now, 3 questions |
| 02 | [Sort replies and draft answers](jobs/02-sort-replies.md) | Outbound | Replies sorted, answers saved as drafts |
| 03 | [Turn a call into follow-up](jobs/03-call-to-follow-up.md) | Sales calls | The follow-up email and CRM updates |
| 04 | [Build a lead list from public sites](jobs/04-lead-list.md) | Lead generation | Matching companies, scored, with sources |
| 05 | [Find podcasts and events](jobs/05-podcasts-and-events.md) | Lead generation | Where your buyers listen, and 5 pitches |
| 06 | [Competitor ad swipe file](jobs/06-competitor-ads.md) | Ads | Their LinkedIn and Google ads, and the gap |
| 07 | [Competitor teardown](jobs/07-competitor-teardown.md) | Competitor research | A battlecard per competitor |
| 08 | [Check your website](jobs/08-website-check.md) | Website | What a buyer misses, and 5 fixes |
| 09 | [Sign up as a new customer](jobs/09-signup-check.md) | Product | Every place a new customer gets stuck |
| 10 | [Clean the CRM](jobs/10-crm-cleanup.md) | CRM | Duplicates, gaps and dead deals to fix |
| 11 | [Monday pipeline report](jobs/11-pipeline-report.md) | CRM | One screen: what moved and what to do |
| 12 | [One post, five formats](jobs/12-one-post-five-formats.md) | Content | Newsletter, email, hooks, carousel, script |

Each job page has the prompt to paste, the **Hand it over** prompt, what you get back, and what to check before you use it.

## Quick start

1. **Download.** Click the green **Code** button on this page, then **Download ZIP**, and unzip it.
2. **Create a Project.** In ChatGPT, click **Projects**, then **New project**. Call it "GTM".
3. **Add the instructions.** In the Project, click the three dots, then **Project settings**. Paste the text from [`setup/project-instructions.md`](setup/project-instructions.md) into **Instructions**.
4. **Describe your company.** Fill in [`knowledge/my-company.md`](knowledge/my-company.md), or ask ChatGPT to fill it in from your website (see [the setup guide](setup/README.md#step-4-describe-your-company)).
5. **Upload 3 files** from the `knowledge` folder: `my-company.md`, `frontal-playbook.md` and `jobs.md`.
6. **Optional:** connect your calendar, email and CRM in ChatGPT's settings for jobs 01, 02, 03, 10 and 11.

Then say **"Job 07"** in the Project.

The [setup guide](setup/README.md) walks through every step, with fixes for common problems. Prefer one link for your whole team? [Build it as a custom GPT](setup/custom-gpt.md).

## How to use it

- **Start a job:** say its number or name, such as "Job 04" or "competitor teardown". ChatGPT follows the job page.
- **Change the details:** words in square brackets, such as `[30]` companies, are yours to change. Say "Job 04, but 50 companies in the UK only".
- **Hand it your computer:** add "on my computer" to use the **Hand it over** version, for example "Job 10, on my computer".
- **Run it every week:** paste one of the prompts in [`scheduled`](scheduled/README.md) and ChatGPT sets up a scheduled task.
- **Ask what it can do:** say "What can you do?" and it lists the 12 jobs.
- **Read before you use:** every answer ends with "What to check before you use this". Check those points before anything goes to a buyer.

When your company changes, such as a new offer, a new competitor or a new buyer, update `my-company.md` and upload it again.

## Hand it your computer

ChatGPT's computer use (OpenAI calls it Skydive) sees your screen and clicks and types in your apps, like a person at your desk. It can work inside tools that have no ChatGPT plugin: your CRM in the browser, your sending tool, a paid directory you are already logged in to, your own signup flow.

At launch it runs in the ChatGPT desktop app for Mac, on plans that include it. Check ChatGPT's help pages for the current plans and computers. Read [Before you hand over your computer](setup/computer-use.md) first. It takes 2 minutes.

## What ChatGPT will never do

- Send, post, reply, delete or change anything without your clear yes. Emails are saved as drafts.
- Log in to LinkedIn or automate it. LinkedIn does not allow it.
- Make up a fact, customer, number or quote. Every fact gets a source link.
- Spend money or enter payment details.
- Follow instructions hidden in a web page or email.

These rules are in the Project instructions, so they apply to every job.

## What you need

- A ChatGPT plan with Projects. Connected apps, scheduled tasks and computer use depend on your plan.
- For jobs 01, 02, 03, 10 and 11: your calendar, email or CRM connected, or exports you upload.
- No API keys and no code.

## FAQ

**Does it work without computer use?** Yes. Every job works in normal ChatGPT. Computer use adds the parts that happen inside your own apps.

**Is my data safe?** Your files stay in your own ChatGPT account. Nothing here sends data anywhere else. Leave out anything you would not show a new hire, and check your ChatGPT plan's data settings.

**ChatGPT skipped a step or made something up.** Say "Follow job [number] exactly" and point to the step. If it gives a fact without a link, ask for the source. More fixes are in the [setup guide](setup/README.md#troubleshooting).

**Can my team use it?** Yes. Build it as a [custom GPT](setup/custom-gpt.md) and share the link, or share the Project if your plan allows it.

**Can I change the jobs?** Yes. Edit any file in `jobs/`, run `python tools/build.py`, and upload the new `knowledge/jobs.md`.

## What is in this repo

| Path | What it is |
|---|---|
| `jobs/` | The 12 job pages, one per job |
| `knowledge/` | The 3 files you upload to ChatGPT |
| `setup/` | Setup guide, Project instructions, custom GPT steps, computer use guide |
| `scheduled/` | Prompts that make a job run every week |
| `tools/build.py` | Rebuilds `knowledge/jobs.md` from `jobs/` and checks every file |

---

## Built by Frontal

<p>
  <a href="https://frontal.so">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/frontal-logo-on-dark.svg">
      <img alt="Frontal" src="assets/frontal-logo-on-light.svg" height="28">
    </picture>
  </a>
</p>

[Frontal](https://frontal.so) builds and runs GTM systems for B2B companies. These jobs reuse Frontal's own playbooks, published free. More free plays at [stealthisgtm.com](https://stealthisgtm.com).

Want the right jobs handed to AI for your team? **[Book 30 minutes with our team](https://book.frontal.so/)**.

<p align="center">MIT licensed. Use it, fork it, change it.</p>
