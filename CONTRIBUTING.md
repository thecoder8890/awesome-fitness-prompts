# Contributing to Awesome Fitness Prompts

Thanks for helping make this the highest-signal collection of fitness prompts on GitHub!

## Quality Bar

We value **curated utility over raw volume**. Every prompt should produce a noticeably better result than a casual one-line question.

### What Gets Merged
- **Parameterized prompts** using clear `[bracketed placeholders]` (e.g., `[days per week]`, `[equipment]`, `[5 km time]`, `[injury history]`).
- **Clear role & constraints** (e.g., progression rules, volume caps, safety guardrails, or asking clarifying questions before prescribing).
- **Specific use cases** with a concise **Best for:** line explaining who gets the most value from it.
- **Tested prompts** that work well across major LLMs (ChatGPT, Claude, Gemini).

### What Gets Rejected
- Generic one-liners (e.g., *"Create a 12-week workout plan for beginners"*).
- Unedited AI-generated lists or near-duplicate variations of existing prompts.
- Promotional links, affiliate spam, or medical/diagnostic claims.

---

## Required Prompt Format

Add new prompts to the matching category file in `prompts/` using this exact template:

```markdown
### Prompt Title
**Best for:** One sentence describing the ideal user or scenario.

```text
Act as a [coach/specialist role]. My goal is [goal], I train [X] days per week, and I have access to [equipment]. Build a [deliverable] with [specific constraints, progression rules, and output format]. Flag any assumptions about equipment or injury history before finalizing.
```
```

---

## Submitting via Pull Request

1. Fork the repository and create a branch (`git checkout -b add-<topic>-prompts`).
2. Add your prompt(s) to the appropriate file under `prompts/` (or propose a new category if 3+ prompts warrant it).
3. Update the prompt count in `README.md` if needed.
4. Run the local validator and site builder if you have Python 3 installed:
   ```bash
   python3 scripts/validate_prompts.py
   python3 scripts/build_site_data.py
   ```
5. Open a Pull Request and fill out the PR checklist.

## Submitting Without Git

Prefer not to open a PR? Use the **[Prompt Submission Issue Form](.github/ISSUE_TEMPLATE/prompt-submission.yml)** and a maintainer will review and add it with credit.
