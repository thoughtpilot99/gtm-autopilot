"""Builds the jobs file you upload to ChatGPT from the job pages people read on GitHub.

    python tools/build.py

Writes knowledge/jobs.md (all 12 jobs), so a Project needs only 3 files. Edit the files in jobs/, never the built file.
Also checks every file for em dashes, ColdIQ mentions, broken links between files, and the size limit of a custom GPT."""
import glob, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
read = lambda p: open(os.path.join(ROOT, p), encoding="utf-8").read().strip()

def job(path):
    t = read(os.path.relpath(path, ROOT))
    t = re.sub(r"\n## Watch it\n.*?(?=\n## |\Z)", "\n", t, flags=re.S)       # videos are for GitHub readers only
    t = re.sub(r"\n## Example \(made-up company\)\n.*?(?=\n## |\Z)", "\n", t, flags=re.S)  # keep examples out so ChatGPT never copies made-up facts
    t = re.sub(r"\[([^\]]+)\]\([^)]*\.md\)", r"\1", t)                         # file links mean nothing inside ChatGPT
    return re.sub(r"\n{3,}", "\n\n", t.replace("\n## ", "\n### ").replace("# Job", "## Job", 1))

jobs = sorted(glob.glob(os.path.join(ROOT, "jobs", "[0-9][0-9]-*.md")))
open(os.path.join(ROOT, "knowledge", "jobs.md"), "w", encoding="utf-8", newline="\n").write(
    "<!-- Built by tools/build.py from the jobs folder. Edit those files, not this one. -->\n\n"
    "# The 12 jobs\n\nWhen I name a job by number or name, follow it exactly. If I say \"on my computer\" or I am using computer use, follow its \"Hand it over\" part.\n\n"
    + "\n\n---\n\n".join(job(j) for j in jobs) + "\n")

problems = []
for f in glob.glob(os.path.join(ROOT, "**", "*.md"), recursive=True):
    t = open(f, encoding="utf-8").read(); name = os.path.relpath(f, ROOT)
    if "\u2014" in t: problems.append(f"{name}: em dash")
    if re.search(r"coldiq", t, re.I): problems.append(f"{name}: mentions ColdIQ")
    for link in re.findall(r"\]\(([^)#]+\.md)\)", t):
        if not link.startswith("http") and not os.path.exists(os.path.join(os.path.dirname(f), link)):
            problems.append(f"{name}: broken link {link}")
for j in jobs:
    t = read(os.path.relpath(j, ROOT))
    for part in ["## What ChatGPT needs", "## The prompt", "## Hand it over", "## What you get back", "## Example (made-up company)", "## Watch it", "## What to check"]:
        if part not in t: problems.append(f"{os.path.relpath(j, ROOT)}: missing '{part}'")
instr = read("setup/project-instructions.md").split("---", 1)[1]
if len(instr) > 8000: problems.append(f"project instructions are {len(instr)} characters; custom GPTs allow 8,000")
print(f"built knowledge/jobs.md ({len(jobs)} jobs); instructions {len(instr)} characters")
print("\n".join(problems) if problems else "checks passed")
sys.exit(1 if problems else 0)
