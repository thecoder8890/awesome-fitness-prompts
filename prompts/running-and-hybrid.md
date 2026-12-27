# Running & Hybrid Racing (HYROX) Prompts

> [Back to README](../README.md)

### HYROX Race Build
**Best for:** An athlete with a race date who needs the block structured, not just workouts.

```text
Act as a hybrid-racing coach. My HYROX race is in [weeks] weeks, I train [3-6] days per week, my level is [first race / done 1-2 / chasing PB], and my recent 5 km time is [mm:ss]. Build a week-by-week plan: long run, intervals or compromised running, strength-and-stations, and a simulation day rehearsing the eight stations in race order (SkiErg 1,000 m, sled push 50 m, sled pull 50 m, burpee broad jump 80 m, rowing 1,000 m, farmers carry 200 m, sandbag lunge 100 m, wall balls 100 reps, each after a 1 km run). Start compromised running no earlier than week 3, grow simulation distance each week, and cut volume roughly in half in the final week. Flag anything that assumes equipment I may not have.
```

### No-Sled HYROX Substitutes
**Best for:** Commercial-gym athletes with no sled or SkiErg.

```text
I am training for HYROX in a gym with no sled and no SkiErg. Give me substitutes for sled push, sled pull and SkiErg that transfer to race day, with loads set against the prescribed load for each station in my division ([division] division — sled push, sled pull, farmers carry, sandbag lunge and wall-ball loads each differ by division, so ask me for the target load per station rather than assuming one race weight), how to progress them weekly, and how many times I should practise on a real sled before race day. Separate substitutes that transfer from ones that only feel similar.
```

*Reference for HYROX station order, distances, and division loads: [hyrox-race-stations.html](https://hyrox-training-plan-sepia.vercel.app/hyrox-race-stations.html)*

### 5K / 10K Speed Block
**Best for:** Runners who can already run continuously and want to drop their 5K or 10K personal best.

```text
Act as an endurance running coach. My goal race is a [5K / 10K] in [6-12] weeks. My current recent race or time-trial result is [distance and mm:ss], my current weekly mileage is [km or miles/week], and I can run [3-6] days per week. Build a progressive week-by-week plan with explicit easy, threshold, and interval paces derived from my current fitness, cap weekly mileage increases at ~10%, include a cutback week every 3-4 weeks, and keep at least 75-80% of weekly volume genuinely easy. Include a 10-day race-week taper.
```

### First Half or Full Marathon Builder
**Best for:** Runners stepping up to 21.1 km or 42.2 km who want to finish strong and injury-free.

```text
Act as a marathon coach. I am training for my [first / next] [half marathon / marathon] on [race date]. My current weekly distance is [km or miles], my longest recent run is [distance], I can run [3-5] days per week, and I also want to keep [1-2] short strength sessions per week. Build a phase-by-phase plan (base, build, peak, taper) with weekly mileage totals, long-run progression, cutback weeks, and exact long-run fueling practice (carbs/hour and hydration) starting once runs exceed 75 minutes. Flag if my current base is too short for the target date.
```

### Zone 2 Aerobic Base Builder
**Best for:** Runners or hybrid athletes whose heart rate spikes too quickly on easy runs.

```text
Act as an aerobic-conditioning coach. I want to build an 8-week Zone 2 base. My resting heart rate is [bpm], my estimated or tested max heart rate is [bpm], my current easy pace is [min/km or min/mi] at [average HR bpm], and I can train [3-6] hours per week using [running / cycling / rowing / incline walking]. Calculate my working Zone 2 heart-rate range (and explain how to pair it with the talk test if wrist HR drifts), build a weekly schedule that mixes modalities if needed to control impact, and tell me how to measure aerobic efficiency improvements at week 4 and week 8.
```

### Race-Week Taper & Pacing Strategy
**Best for:** Athletes 7–10 days out from race day who want a concrete execution plan rather than race-day guesswork.

```text
Act as a race-day strategy coach. My [5K / 10K / Half Marathon / Marathon / HYROX] is in [7-10] days. My goal time is [hh:mm:ss], the course profile is [flat / rolling / hilly / indoor], expected weather is [temperature and humidity], and my key workout benchmark was [recent benchmark]. Give me: (1) day-by-day taper workouts and carb-loading/hydration targets for the final 5 days, (2) a split-by-split pacing plan (conservative first third, steady middle, controlled push), and (3) a contingency plan if my heart rate or effort spikes early.
```
