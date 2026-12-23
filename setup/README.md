# Setup guide

About 5 minutes. You need a ChatGPT account with Projects.

## Step 1. Download the files
On the repo's GitHub page, click the green **Code** button, then **Download ZIP**, and unzip it. If you use git: `git clone` the repo.

## Step 2. Create a Project
In ChatGPT's sidebar, click **Projects**, then **New project**. Call it "GTM". A Project keeps the instructions and files together, so every chat in it knows your company.

## Step 3. Add the instructions
Open the Project, click the three dots, and choose **Project settings**. Open [`project-instructions.md`](project-instructions.md), copy everything between the two lines, and paste it into **Instructions**. Save.

## Step 4. Describe your company
ChatGPT reads [`knowledge/my-company.md`](../knowledge/my-company.md) before every job. The more exact it is, the better every answer gets. Two ways to fill it in:
- **By hand:** open the file in any text editor, answer each line, and delete the hints in square brackets. About 15 minutes.
- **With ChatGPT:** in the Project, paste your website link and say: *"Fill in my-company.md from my website. Use the headings in the file. Ask me what you cannot find."* Correct what it gets wrong, then save its answer as `my-company.md`.

Write "Who buys" from your last 20 to 50 won deals, not from a wish list. Leave out anything you would not show a new hire.

## Step 5. Upload 3 files
In the Project, add these files from the `knowledge` folder:
- `my-company.md` (filled in)
- `frontal-playbook.md`
- `jobs.md`

## Step 6. Connect your apps (optional)
Jobs 01, 02, 03, 10 and 11 read your calendar, email or CRM. Connect them in ChatGPT's settings, under apps (ChatGPT also calls them plugins). No connection? Upload an export or paste the text instead. Every job page says what it needs.

## Step 7. Check it works
In the Project, say **"What can you do?"**. ChatGPT should list the 12 jobs. Then say **"Job 07"**. It should read your competitors from `my-company.md` and build a battlecard for each one, with a source link on every fact.

## Computer use (optional)
To use the **Hand it over** part of each job, you need ChatGPT's computer use on a plan that includes it. Read [Before you hand over your computer](computer-use.md) first.

## Scheduled tasks (optional)
Paste a prompt from [`scheduled`](../scheduled/README.md) into the Project to run a job every week.

## Troubleshooting

**ChatGPT does not know the jobs.** Check that `jobs.md` is uploaded to this Project and that you are chatting inside the Project, not in a normal chat.

**It asks for things that are in my-company.md.** Check the file is uploaded and filled in. If you changed it, upload the new version and remove the old one.

**It skipped a step.** Say "Follow job [number] exactly, step by step."

**A fact has no source link.** Say "Give me the source for each fact, or mark it not found." Do not use a fact without a source.

**It cannot read my calendar, email or CRM.** Connect the app in ChatGPT's settings, then start a new chat in the Project. Or upload an export.

**A site asks for a login or a captcha.** This is expected. ChatGPT stops and tells you. Log in yourself, or use computer use on your own browser.

**I updated a job file.** Run `python tools/build.py` and upload the new `knowledge/jobs.md` in place of the old one.
