# Hand It to ChatGPT

**ChatGPT can now use your computer. Here are 12 GTM jobs you can hand over to it.**

By Alex Vacca and [Frontal](https://frontal.so). More free GTM plays at [stealthisgtm.com](https://stealthisgtm.com).

Call prep, reply sorting, lead lists, competitor teardowns, ad research, CRM cleanup, pipeline reports and content. Each job comes with the prompt to paste, what you get back, an example, and a screen recording of ChatGPT doing it.

No code. No terminal. Set up in about 5 minutes.

---

## The 12 jobs

| # | Job | Area | You get back | Watch it |
|---|---|---|---|---|
| 01 | [Prep tomorrow's calls](jobs/01-call-prep.md) | Sales calls | One page per call: who, why now, 3 questions | Coming soon |
| 02 | [Sort replies and draft answers](jobs/02-sort-replies.md) | Outbound | Replies sorted, answers saved as drafts | Coming soon |
| 03 | [Turn a call into follow-up](jobs/03-call-to-follow-up.md) | Sales calls | The follow-up email and CRM updates | Coming soon |
| 04 | [Build a lead list from public sites](jobs/04-lead-list.md) | Lead generation | Matching companies, scored, with sources | Coming soon |
| 05 | [Find podcasts and events](jobs/05-podcasts-and-events.md) | Lead generation | Where your buyers listen, and 5 pitches | Coming soon |
| 06 | [Competitor ad swipe file](jobs/06-competitor-ads.md) | Ads | Their LinkedIn and Google ads, and the gap | Coming soon |
| 07 | [Competitor teardown](jobs/07-competitor-teardown.md) | Competitor research | A battlecard per competitor | Coming soon |
| 08 | [Check your website](jobs/08-website-check.md) | Website | What a buyer misses, and 5 fixes | Coming soon |
| 09 | [Sign up as a new customer](jobs/09-signup-check.md) | Product | Every place a new customer gets stuck | Coming soon |
| 10 | [Clean the CRM](jobs/10-crm-cleanup.md) | CRM | Duplicates, gaps and dead deals to fix | Coming soon |
| 11 | [Monday pipeline report](jobs/11-pipeline-report.md) | CRM | One screen: what moved and what to do | Coming soon |
| 12 | [One post, five formats](jobs/12-one-post-five-formats.md) | Content | Newsletter, email, hooks, carousel, script | Coming soon |

Every job works in normal ChatGPT. Each one also says what changes when you hand ChatGPT your computer.

Want any of them every week? [Make it a scheduled task](scheduled/README.md).

---

## Set it up (5 minutes)

1. **Get the files.** Click the green **Code** button on this page, then **Download ZIP**, and unzip it. (Or `git clone` this repo.)
2. **Create a Project in ChatGPT.** In the sidebar, click **Projects**, then **New project**, and call it "GTM".
3. **Paste the instructions.** Open the Project, click the three dots, choose **Project settings**, and paste the text from [`setup/project-instructions.md`](setup/project-instructions.md) into **Instructions**.
4. **Fill in your company.** Open [`knowledge/my-company.md`](knowledge/my-company.md) and fill it in, or paste your website link into the Project and say *"Fill in my-company.md from my website. Ask me what you cannot find."*
5. **Upload 3 files** from the `knowledge` folder to the Project: `my-company.md`, `frontal-playbook.md` and `jobs.md`.
6. **Connect your apps (optional).** In ChatGPT's settings, connect your calendar, email and CRM if you want jobs 01, 02, 03, 10 and 11 to read them.

Now try it: in the Project, say **"Job 07"**.

Rather have one link to share with your team? [Build it as a custom GPT](setup/custom-gpt.md).

## Hand it your computer

ChatGPT's computer use (OpenAI calls it Skydive) can see your screen and click and type in your apps, like a person sitting at your desk. That means it can work inside tools that have no ChatGPT plugin: your CRM in the browser, your sending tool, a paid directory you are already logged in to, your own signup flow.

Each job has a **Hand it over** section with the prompt to use and where ChatGPT stops and asks you first.

At launch, Skydive runs in the ChatGPT desktop app for Mac on plans that include it. Check ChatGPT's settings to see if you have it. Before you use it, read [Before you hand over your computer](setup/computer-use.md). It takes 2 minutes.

## What ChatGPT will never do

- Send, post, reply, delete or change anything without your clear yes. Emails are saved as drafts.
- Log in to LinkedIn or automate it. LinkedIn does not allow it.
- Make up a fact, customer, number or quote. Every fact gets a source link.
- Spend money or enter payment details.

These rules are in the Project instructions, so they apply to every job. Still read what it gives you before you use it.

## What you need

- A paid ChatGPT plan for Projects, connected apps and scheduled tasks. Jobs 04 to 09 and 12 work on any plan that can browse the web.
- For the **Hand it over** parts: ChatGPT's computer use, on a plan that includes it.
- Nothing else: no API keys and no code.

## Try it on a made-up company first

[`examples/sample-company.md`](examples/sample-company.md) is a made-up finance software company. Upload it in place of your own `my-company.md` to see how the jobs work before you add your data. See [examples](examples/README.md).

---

## Want this built around your company?

The prompts are free. Knowing which jobs to hand over first, and wiring them into your tools, is the hard part. That is what we do at Frontal for 300+ B2B companies.

**[Book 30 minutes with my team](https://book.frontal.so/)**: show us your pipeline, your tools and what you have tried, and we will tell you the first jobs we would hand to AI for your team.

Alex Vacca, Founder and CEO of Frontal. [X](https://x.com/itsalexvacca) · [LinkedIn](https://www.linkedin.com/in/alex-vacca) · [More free GTM plays](https://stealthisgtm.com)

---

## For contributors

`knowledge/jobs.md` is built from the `jobs/` folder. Edit the job files, then run `python tools/build.py`, which also checks every file. Recordings go in [`recordings/`](recordings/README.md).

MIT licensed.
