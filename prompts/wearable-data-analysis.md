# Wearable Data Analysis Prompts

> [Back to README](../README.md)

### Garmin / Strava Weekly Training Load Review
**Best for:** Athletes who export or copy weekly workout logs from Garmin Connect or Strava and want a coach's interpretation.

```text
Act as an endurance and strength data analyst. Here are my last [4-6] weeks of workouts exported from [Garmin / Strava / Apple Workout]: [paste table or CSV rows with date, activity, distance/duration, average HR, pace, and RPE]. Analyze: (1) week-over-week volume spikes (>10-15%), (2) intensity distribution (easy vs. moderate "gray zone" vs. hard), and (3) signs of overreaching or under-recovery. Give me 3 concrete adjustments for next week's training block.
```

### HRV, Whoop & Oura Readiness Trend Analysis
**Best for:** Wearable users tired of reacting to single-day red/green recovery scores who want to see real multi-week patterns.

```text
Act as a sports-science recovery analyst. Here are my last [14-30] days of wearable metrics from [Whoop / Oura / Garmin / Apple Watch]: [paste daily HRV, resting HR, sleep duration, and notes on workouts, late meals, alcohol, or travel]. Ignore single-day noise and evaluate my 7-day rolling trends. Identify which lifestyle or training triggers correlate most strongly with HRV drops or RHR spikes, and give me a simple green/yellow/red decision rule for modifying workout intensity on low-readiness days.
```

### Apple Health Step & Cardio Zone Audit
**Best for:** Everyday athletes using Apple Watch or Fitbit who want to turn passive health stats into an actionable 4-week plan.

```text
Act as a health and conditioning coach. Here is my 30-day summary from [Apple Health / Fitbit / Google Fit]: average daily steps [number], weekly cardio minutes [minutes], estimated VO2 max [value], resting heart rate [bpm], and average sleep [hours]. My goal over the next 8 weeks is [goal, e.g., improve VO2 max / lose 3 kg / prep for a 10K]. Identify the single biggest bottleneck in my current numbers and design a realistic 4-week habit and cardio upgrade that fits my [minutes/day] schedule.
```

### Pace vs. Heart Rate Drift (Aerobic Decoupling) Analyzer
**Best for:** Runners and cyclists testing whether their aerobic base can hold steady pace without heart-rate drift.

```text
Act as an endurance physiologist. Here are the split-by-split pace (or power) and heart-rate numbers from my recent [45-90]-minute steady aerobic session in [temperature/humidity]: [paste 1 km or 5-minute splits with pace/power and avg HR]. Compare the first half against the second half to estimate aerobic decoupling (HR drift relative to pace). Tell me whether my effort stayed truly aerobic, account for heat or elevation if noted, and recommend how to adjust my easy-run pacing or duration over the next 4 weeks.
```
