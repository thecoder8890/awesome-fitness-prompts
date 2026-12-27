# Awesome Fitness Prompts [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

[![License: CC0-1.0](https://img.shields.io/badge/License-CC0_1.0-lightgrey.svg)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)
[![Prompts](https://img.shields.io/badge/Curated_Prompts-30-blue.svg)](#categories)

> A curated collection of structured, parameterized AI prompts for strength training, hybrid racing (HYROX), running, home workouts, nutrition, mobility, and wearable data analysis.

Every prompt in this repository is built to be **copy-paste ready**—with clear `[variables]`, explicit coaching constraints, and guardrails so you get actionable training plans instead of generic advice.

---

## Table of Contents

- [How to Use These Prompts](#how-to-use-these-prompts)
- [Categories](#categories)
- [Featured Prompts](#featured-prompts)
- [Interactive Prompt Finder (GitHub Pages)](#interactive-prompt-finder-github-pages)
- [Safety & Medical Disclaimer](#safety--medical-disclaimer)
- [Contributing](#contributing)
- [License](#license)

---

## How to Use These Prompts

1. **Pick a category** below and copy a prompt block.
2. **Replace every `[placeholder]`** with your real numbers (days/week, available equipment, recent 5 km time, injury history, or target race date).
3. **Iterate like you would with a coach:** Paste your weekly log or wearable summary back into the same thread to adjust volume, intensity, and deloads.

> **Pro Tip:** Add *"Ask me up to 5 clarifying questions before writing the plan"* to the end of any prompt if you have complex constraints (injuries, shift work, or limited equipment).

---

## Categories

| Category | Focus Areas | Prompts |
| :--- | :--- | :---: |
| **[Strength & Hypertrophy](prompts/strength-and-hypertrophy.md)** | Mesocycle design, 1RM peaking, weak-point fixes, deload audits, progressive overload analysis | 5 |
| **[Running & Hybrid Racing (HYROX)](prompts/running-and-hybrid.md)** | HYROX race builds, no-sled substitutes, 5K/10K speed blocks, marathon prep, Zone 2 base, race-week tapers | 6 |
| **[Home & Minimal Equipment](prompts/home-and-minimal-equipment.md)** | Small-space dumbbells, travel resistance bands, 20-minute EMOM/AMRAPs, calisthenics, budget home gym setup, desk-worker reset | 6 |
| **[Nutrition & Recovery](prompts/nutrition-and-recovery.md)** | Macro targets, budget high-protein meal prep, workout fueling, sleep & recovery audits, cut/bulk/recomp decisions | 5 |
| **[Mobility & Longevity](prompts/mobility-and-longevity.md)** | 10-minute dynamic warm-ups, joint-friendly mobility, injury-aware substitutions, 50+ longevity, active recovery | 4 |
| **[Wearable Data Analysis](prompts/wearable-data-analysis.md)** | Garmin/Strava load reviews, HRV/Whoop/Oura readiness trends, Apple Health audits, aerobic decoupling checks | 4 |

---

## Featured Prompts

### HYROX Race Build
**Best for:** An athlete with a race date who needs the block structured, not just workouts.

```text
Act as a hybrid-racing coach. My HYROX race is in [weeks] weeks, I train [3-6] days per week, my level is [first race / done 1-2 / chasing PB], and my recent 5 km time is [mm:ss]. Build a week-by-week plan: long run, intervals or compromised running, strength-and-stations, and a simulation day rehearsing the eight stations in race order (SkiErg 1,000 m, sled push 50 m, sled pull 50 m, burpee broad jump 80 m, rowing 1,000 m, farmers carry 200 m, sandbag lunge 100 m, wall balls 100 reps, each after a 1 km run). Start compromised running no earlier than week 3, grow simulation distance each week, and cut volume roughly in half in the final week. Flag anything that assumes equipment I may not have.
```

<details>
<summary>See why this prompt works (sample output structure)</summary>

- **Phase breakdown:** Automatically separates Base (Weeks 1–2), Compromised Running & Specificity (Weeks 3–8), Peak Simulation (Weeks 9–11), and Taper (Final Week at ~50% volume).
- **Pacing anchored to reality:** Uses your actual 5 km time to set realistic interval, compromised-run, and long-run paces instead of vague "run hard" instructions.
- **Equipment audit:** Explicitly flags SkiErg, sled, sandbag, and wall-ball assumptions so you can swap stations cleanly.

</details>

### No-Sled HYROX Substitutes
**Best for:** Commercial-gym athletes with no sled or SkiErg.

```text
I am training for HYROX in a gym with no sled and no SkiErg. Give me substitutes for sled push, sled pull and SkiErg that transfer to race day, with loads set against the prescribed load for each station in my division ([division] division — sled push, sled pull, farmers carry, sandbag lunge and wall-ball loads each differ by division, so ask me for the target load per station rather than assuming one race weight), how to progress them weekly, and how many times I should practise on a real sled before race day. Separate substitutes that transfer from ones that only feel similar.
```

*Reference for HYROX station order, distances, and division loads: [hyrox-race-stations.html](https://hyrox-training-plan-sepia.vercel.app/hyrox-race-stations.html)*

---

## Interactive Prompt Finder (GitHub Pages)

This repo includes a static, zero-dependency web app in [`docs/`](docs/index.html) that lets you filter prompts by category, search keywords, fill in `[variables]` interactively, and copy the completed prompt in one click.

To enable it on your fork or main repo:
1. Go to **Settings → Pages**.
2. Under **Source**, choose **Deploy from a branch**, select `main`, and set the folder to `/docs`.
3. Click **Save** — your live prompt library will be published in ~1 minute.

---

## Safety & Medical Disclaimer

Prompts in this repository generate general fitness and nutrition information for educational purposes only. They are **not** medical advice and do not replace a qualified physician, physical therapist, or registered dietitian. Consult a healthcare professional before starting a new training or nutrition program—especially if you are managing an injury, chronic condition, or pregnancy.

---

## Contributing

Contributions are welcome! We prioritize **high-signal, parameterized prompts** over raw volume.
- Read [CONTRIBUTING.md](CONTRIBUTING.md) for the exact prompt format and quality bar.
- Don't use Git? Submit a prompt directly using our [Prompt Submission Issue Form](.github/ISSUE_TEMPLATE/prompt-submission.yml).

---

## License

[![CC0](https://licensebuttons.net/p/zero/1.0/88x31.png)](LICENSE)

To the extent possible under law, the contributors have waived all copyright and related or neighboring rights to this work under the [CC0 1.0 Universal](LICENSE) license.
