<!-- Built by tools/build.py from the jobs folder. Edit those files, not this one. -->

# The 12 jobs

When I name a job by number or name, follow it exactly. If I say "on my computer" or I am using computer use, follow its "Hand it over" part.

## Job 01: Prep tomorrow's calls

**Area:** Sales calls. **For:** founders and salespeople with external calls.

### What ChatGPT needs
- Your calendar connected (Google Calendar or Outlook, in ChatGPT's plugins).
- `my-company.md` filled in.

### The prompt
> Job 01. Look at my calendar for tomorrow. For every meeting with people outside my company: open their company website and find news from the last 90 days, and find each person's role from their company site or public pages. Then write one page per meeting: who they are, what they most likely need from us, 3 questions to ask, one thing to avoid saying, and the best next step to suggest. Put a source link next to every fact. Do not change anything in my calendar.

### Hand it over (computer use)
> Job 01, on my computer. Open my calendar in the browser and list tomorrow's external meetings. Then open my CRM in the browser and, for each company, copy the last 3 emails and any deal notes into the prep page. Read only. Do not change anything in my calendar or CRM.

What it adds: past emails and deal notes from a CRM that has no ChatGPT plugin.
Where it stops: it only reads. It changes nothing.

### What you get back
One page per call:
- **The company:** what they do, size, and anything that just changed (funding, hires, launches), with links
- **The people:** role, how long in the role if public, and what they likely care about
- **Why they might buy now,** tied to the "Who buys" part of `my-company.md`
- **3 questions** to ask, in order
- **One thing to avoid** saying, and why
- **The next step** to suggest at the end of the call

### What to check
- That the person's role is current. Public pages go out of date.
- That the "news" is about the right company and not one with a similar name.
- That every fact has a link before you mention it on the call.

---

## Job 02: Sort replies and draft answers

**Area:** Outbound. **For:** anyone sending outbound email.

### What ChatGPT needs
- Your email connected (Gmail or Outlook plugin).
- The subject lines or label of your campaign, so it reads the right emails.

### The prompt
> Job 02. Read the replies to my campaign [name, label or subject line] from the last [3] days. Sort each one into: interested, question, not now, wrong person, unsubscribe, out of office. For interested and question, draft a reply under 60 words that answers them and suggests 2 times for a call. For wrong person, draft one line asking who owns this. For not now, draft a short note and tell me the date to follow up. Save every reply as a draft. Do not send anything. Give me a table of who said what.

### Hand it over (computer use)
> Job 02, on my computer. After you sort the replies, open my sending tool [Instantly, lemlist or similar] in the browser. Show me the list of people who replied or asked to unsubscribe and are still in a running sequence. When I say yes, pause them, one by one. Do not send, delete or change anything else.

What it adds: it pauses sequences in a sending tool that has no ChatGPT plugin, so nobody who replied gets another automatic email.
Where it stops: it shows you the list and waits for your yes before it clicks pause.

### What you get back
- A table: name, company, group, one-line summary of their reply, suggested next step
- Drafts saved in your email, ready for you to read and send
- A list of people who asked to unsubscribe, to remove from your sending tool
- Follow-up dates for "not now" replies

### What to check
- Read every draft before sending. Change anything that does not sound like you.
- Make sure no unsubscribe request is left in a running sequence.

---

## Job 03: Turn a call into follow-up

**Area:** Sales calls. **For:** anyone who runs sales or discovery calls.

### What ChatGPT needs
- The call transcript or your notes: paste them, upload the file, or connect your notes or recording tool.

### The prompt
> Job 03. Here are the notes from my call with [company]. Write: 1) a follow-up email under 120 words that repeats their problem in their words, what we agreed, and the next step with a date; 2) the CRM updates to make: stage, amount if mentioned, close date if mentioned, the people involved and their roles; 3) open questions we still need answered; 4) any risk to the deal. Only use what is in the notes. Save the email as a draft.

### Hand it over (computer use)
> Job 03, on my computer. I approve these CRM updates: [paste the ones you approve]. Open my CRM in the browser, find the deal for [company] and make only those updates. Show me the deal page when you are done.

What it adds: the approved updates go into your CRM without you clicking through every field.
Where it stops: it makes only the updates you approved, and changes nothing else in your CRM.

### What you get back
- The follow-up email, saved as a draft
- CRM updates as a list for you to approve
- Open questions and who should answer them
- Risks to the deal, quoted from the call

### What to check
- Dates and amounts. If the notes are unclear, ChatGPT should say "not mentioned", not guess.
- That the email does not promise anything you did not agree on the call.

---

## Job 04: Build a lead list from public sites

**Area:** Lead generation. **For:** founders and outbound teams who want companies that match, not a bought list.

### What ChatGPT needs
- The "Who buys" part of `my-company.md` filled in, especially what happens right before people buy.

### The prompt
> Job 04. Find [30] companies that match "Who buys" in my-company.md, using public sources: company websites, job boards, public directories, Google Maps, funding announcements and public registers. For each, give: company, website, country, size estimate, why it fits (one line), the signal that says now is a good time (with the date), and the source link. Remove companies in "Who we never sell to". Score fit and timing from 1 to 5, separately. Put it in a table I can download as a spreadsheet. Do not visit LinkedIn.

### Hand it over (computer use)
> Job 04, on my computer. I am logged in to [paid directory or job board] in my browser. Use its search filters to find companies that match "Who buys", work through the results pages, and add each match to the table with its link. Do not export, buy credits or message anyone. Do not visit LinkedIn.

What it adds: it works through directories and job boards you already pay for and are logged in to, which a cloud browser cannot open.
Where it stops: captchas, paywalls, buying credits and anything on LinkedIn.

### What you get back
- A spreadsheet of companies with fit and timing scores and a source link on every row
- The search steps ChatGPT used, so you can repeat them next month
- The 5 best companies to start with, and why

### What to check
- Open 5 rows at random and check the website and the signal.
- Do not buy emails until you agree with the fit scores. Frontal's rule: score fit before you pay for data.

---

## Job 05: Find podcasts and events your buyers follow

**Area:** Lead generation. **For:** founders and marketers who want to be where buyers already listen.

### What ChatGPT needs
- "Who buys" and "Why they buy" in `my-company.md`.

### The prompt
> Job 05. Find [15] podcasts, newsletters and events that the people in "Who buys" follow. For each: name, link, who it is for, how big it seems (only public numbers, with source), whether it takes guests or speakers, and how to pitch (form, email or host). Rank them by how closely the audience matches my buyers. Then draft a 90-word pitch for the top 5, each with a topic idea only I could talk about, based on my-company.md.

### Hand it over (computer use)
> Job 05, on my computer. For the top 5, open each show's guest form or speaker page in my browser and fill it in with the pitch you wrote. Stop before you click submit on each one and show me the filled form.

What it adds: the forms are filled in for you, ready to send.
Where it stops: before every submit button.

### What you get back
- A ranked list with links and how to pitch each one
- 5 short pitches with a topic for each
- Event dates in the next 6 months, if public

### What to check
- Audience numbers: use only the ones with a source.
- That each show is still running. Look at the date of the last episode.

---

## Job 06: Competitor ad swipe file

**Area:** Ads. **For:** marketers and founders who run or plan LinkedIn or Google ads.

### What ChatGPT needs
- Your competitors in `my-company.md`.

### The prompt
> Job 06. For each competitor in my-company.md, open the public LinkedIn Ad Library (linkedin.com/ad-library) and the Google Ads Transparency Center (adstransparency.google.com) and collect their ads you can see: the text, the format, and the dates shown. Then tell me: their 3 main angles, the offers they repeat, the ads that appear to have run the longest (if dates are shown), and what none of them says that my buyers care about. Finish with 5 ad ideas for me that take a different angle. Link every ad you mention.

### Hand it over (computer use)
> Job 06, on my computer. Open the public LinkedIn Ad Library and the Google Ads Transparency Center in my browser. For each competitor, scroll until every ad has loaded, open each one, and take its text, format and dates. Do not log in to LinkedIn.

What it adds: ad libraries load slowly and need scrolling and clicking. On your own browser it can see every ad, not just the first few that load.
Where it stops: it stays in the public ad libraries and never logs in to LinkedIn.

### What you get back
- A table of each competitor's ads with links and dates
- Their main angles and offers, side by side
- The gap: what your buyers care about that nobody is saying
- 5 ad ideas for you, each with a headline and main text

### What to check
- Long-running ads are a hint, not proof, that an ad works.
- Your ideas should never copy a competitor's words.

---

## Job 07: Competitor teardown

**Area:** Competitor research. **For:** founders, marketers and salespeople who get asked "how are you different from X?"

### What ChatGPT needs
- Your competitors and "how we are different" in `my-company.md`.

### The prompt
> Job 07. For each competitor in my-company.md, read their homepage, pricing page, 2 customer stories and their newest blog posts or changelog. Build a one-page battlecard per competitor: who they sell to, their main promise, pricing (as shown, with the date you saw it), proof they use, what they recently changed, where they are strong, where they are weak for my buyers, and 3 lines my team can say on a call. Link every fact. Then give me one table comparing all of them with us.

### Hand it over (computer use)
> Job 07, on my computer. Open each competitor's site in my browser and go through their product the way a buyer would: pricing page, demo or tour pages, and their free trial if it needs no card. Note what each step shows and add it to the battlecard. Do not book a demo, enter payment details or give my details to anyone.

What it adds: it clicks through product tours and pricing calculators that only show content after you interact with them.
Where it stops: demo booking forms, payment details, and any form that sends your contact details.

### What you get back
- One battlecard per competitor
- A comparison table: buyer, promise, price, proof, strengths, gaps
- 3 talk tracks per competitor for sales calls
- Anything they changed recently that you should react to

### What to check
- Pricing changes often. Check the date next to it.
- Keep talk tracks honest. Never say something about a competitor you cannot link to.

---

## Job 08: Check your website through a buyer's eyes

**Area:** Website. **For:** founders and marketers.

### What ChatGPT needs
- Your website link and "Who buys" in `my-company.md`.

### The prompt
> Job 08. Visit my website as the buyer in "Who buys", arriving for the first time from a LinkedIn post. Read the homepage, pricing page and one product page. Tell me: what you understood in the first 5 seconds, what you still do not know, what made you trust it or doubt it, and what would make you leave. Then list the 5 changes that would help most, ranked, each with the exact new wording. Quote the words on my site that you are talking about.

### Hand it over (computer use)
> Job 08, on my computer. Open my site in my browser, then make the window phone-sized and go through the same pages again. Tell me what changes on a phone: what gets cut off, what is hard to tap, and where the main button ends up. Do not submit any form.

What it adds: it checks your site at phone size on a real screen, where most first visits from LinkedIn happen.
Where it stops: it never submits a form on your site.

### What you get back
- What a first-time buyer understands, and what they miss
- Trust and doubt points, quoted from your pages
- 5 changes, ranked, with new wording ready to paste
- With computer use: what breaks or hides on a phone

### What to check
- This is one reader's view. Test big changes before you make them for good.

---

## Job 09: Sign up for your own product as a new customer

**Area:** Product. **For:** founders of software products with a free trial or self-serve signup.

### What ChatGPT needs
- A fresh test email address that you own (not a real customer's).
- Your signup page link.

### The prompt
> Job 09. Use this test email [address] to sign up on [signup link] as a brand new customer. Try to reach the first useful result a customer would want, as described in "What a customer gets in the first 30 days" in my-company.md. Note every step: what you clicked, what was unclear, where you got stuck, and how long each step seemed to take. Do not enter payment details. Stop if you need a card, a phone number or a real person's data, and tell me. Then give me every friction point ranked, with a fix for each.

### Hand it over (computer use)
> Job 09, on my computer. Do the signup in my browser. When the confirmation email arrives, open it in the test inbox I am logged in to, click the link, and carry on until you reach the first useful result. Take a screenshot at each step where you got stuck.

What it adds: this is the job computer use is best at. It can open the confirmation email and keep going, like a real new customer. In normal mode ChatGPT stops at the email link and asks you to paste it.
Where it stops: payment details, phone verification and anything that needs a real person's data.

### What you get back
- The path a new customer takes, step by step
- Every place it was confusing or got stuck, with screenshots when ChatGPT can take them
- Fixes, ranked by how many new customers each one probably affects

### What to check
- Delete the test account afterwards so it does not count as a real signup.
- Watch for steps ChatGPT found easy that a real person might not.

---

## Job 10: Clean the CRM

**Area:** CRM. **For:** founders, sales leads and RevOps.

### What ChatGPT needs
- Your CRM connected (a CRM plugin), or an export of companies, contacts and deals as spreadsheets.

### The prompt
> Job 10. Look through my CRM [or the files I uploaded]. Find: duplicate companies and contacts, contacts with no email or company, deals with no activity in 30 days, deals past their close date, deals with no amount or stage, and companies that match "Who we never sell to". Give me one list per problem with the records and the fix you suggest. Do not change anything. I will tell you which fixes to make.

### Hand it over (computer use)
> Job 10, on my computer. I approve these fixes: [paste the lists you approve]. Open my CRM in the browser and make them, one list at a time. After each list, show me what you changed. Never delete a record: tag it "to delete" instead.

What it adds: the approved fixes get made in your CRM, even if it has no ChatGPT plugin.
Where it stops: it makes only the fixes you approved, one list at a time, and never deletes a record.

### What you get back
- One list per problem, with record names and links
- A suggested fix for each record
- A short summary: how many records have each problem

### What to check
- Duplicates: make sure two similar names are really the same company before merging.
- Old deals: some are slow, not dead. Ask the deal owner before closing them.

---

## Job 11: Monday pipeline report

**Area:** CRM. **For:** founders, sales leads and RevOps.

### What ChatGPT needs
- Your CRM connected, or a weekly export of deals as a spreadsheet.

### The prompt
> Job 11. Using my deals, write this week's pipeline report: new deals since last Monday, deals that moved stage, deals won and lost (with the reason if recorded), deals at risk (no activity in 14 days or past close date), and total pipeline by stage compared with last week if you have it. Then give me the 3 things to do this week, each tied to a named deal. Keep it to one screen. Use only the data; say "not recorded" where something is missing.

### Hand it over (computer use)
> Job 11, on my computer. Open my CRM's deals view in the browser, filter it to deals changed since last Monday, and read the deals from the screen. Then write the report. Read only. Do not change anything.

What it adds: it reads your pipeline straight from the CRM screen, with no export and no plugin.
Where it stops: it only reads. It changes nothing.

### What you get back
- A one-screen report you can paste into Slack or email
- Deals at risk, with the reason
- 3 actions for this week, each tied to a deal

### Make it run every week
Ask ChatGPT: "Run job 11 every Monday at 8am and send me the result." ChatGPT sets it up as a scheduled task. The full prompt is in `scheduled/monday-pipeline-report.md` on GitHub.

### What to check
- Totals against your CRM's own dashboard the first time.
- Lost reasons: if they are empty, fix that in the CRM so next week's report is useful.

---

## Job 12: One post, five formats

**Area:** Content. **For:** founders and marketers who post on LinkedIn.

### What ChatGPT needs
- One of your posts that did well: paste it, or share a screenshot.
- "How we write" in `my-company.md`.

### The prompt
> Job 12. Here is one of my posts that did well. Turn it into: 1) a newsletter section of about 300 words with one new example, 2) a short email to my list under 120 words, 3) 5 new opening lines for future posts on the same idea, 4) a 6-slide carousel outline with the words for each slide, 5) a 30-second video script. Keep my voice. Do not add facts or numbers that are not in my post or my-company.md. Save everything as drafts.

### Hand it over (computer use)
> Job 12, on my computer. Open my newsletter tool and my email tool in the browser and paste the newsletter section and the email in as drafts. Do not schedule or send anything.

What it adds: the drafts land in the tools you publish from, ready to review.
Where it stops: it never schedules, sends or publishes.

### What you get back
- Five ready drafts from one post
- Each one written for where it will be read
- Nothing posted or sent

### What to check
- Read every draft out loud. Cut anything you would not say.
- Spread them out over a few weeks so you are not repeating yourself.
