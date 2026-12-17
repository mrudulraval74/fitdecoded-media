# FitDecoded daily posting agent — playbook

Account: Instagram **@fitdecoded.india** (Windsor.ai connector `instagram`, account id `17841453397590441`).
Brand: science-based fitness myth-busting for an Indian audience. Tagline: "FITDECODED — UNDERSTAND YOUR BODY. TRAIN SMARTER."
Tone: friendly, simple English, Indian food examples (dal, roti, rice, paneer, chai, poha, idli). Never give medical claims, extreme diets, or calorie targets below safe levels; keep advice general and safe.

## Setup in a fresh session
1. `sh engine/setup.sh` (downloads the 3D icon images into engine/icons; npm registry is allowed).
2. Python needs Pillow + numpy (`pip install --break-system-packages pillow numpy` if missing); ffmpeg is preinstalled.

## Growth rules (from 2026-11-20 data review)
- Data (Nov 11–20): Reels averaged ~130 views each vs ~11 for carousels/images; ~90% of views came from non-followers via Reels. Festival greetings got 4–5 views. Keyword-comment CTAs got 0 comments in 15 posts; shares (up to 4 per post) were the strongest signal on carousels.
- Prefer relatable Indian-food topics (rice/roti, chai, namkeen, paneer): the carbs/rice-roti Reel had the best watch time (~6.7 s).
- Carousel cover: a bold, specific claim the viewer has heard at home ("MUMMY SAYS RICE MAKES YOU FAT?"), ≤ 6 words, one lime word. Slide 2 must deliver the answer immediately.
- Make slides saveable: the list slide should be a checklist/number people want to keep (e.g. "~grams of protein in 5 Indian foods").
- Never publish two feed posts less than 3 hours apart.

## Choosing today's topic
- Read `topics.md`. Pick the first line still marked `[ ]`. Mark it `[x]` with the date when posted.
- If fewer than 10 `[ ]` remain, append 20 new fresh topics in the same style (myths, facts, Indian diet, beginner gym, home workouts, recovery, sleep, protein, supplements). Never repeat a topic already in `posts/log.md`.
- Optionally use last 7 days' insights (see "Daily update") to lean toward the themes that got the most reach.

## Viral plan (owner-approved 2026-11-25: "make it work, review daily and modify it to post better/viral") — overrides older rules below
Data (Nov 12–25): Reels 100–205 views each, ~90% non-followers; carousels 1–6 reach; festival posts 1–5; 0 comments ever on "Comment KEYWORD"; followers flat at 4. Reels are the discovery engine, so:
- **9:07 AM (not Tue): exercise Reel** — **6 bundle clips** (weekly review 2026-12-06: the 5-move test lost, 5-move Reels averaged ~127 reach and 0 shares vs ~163 reach and ~5 shares for 6 moves, so back to 6; keep the whole Reel ≤ ~21 s by keeping VO lines short), spec `"pace": "fast", "music": true`. Hook = problem + number ("Flat glutes? 6 moves"); **on audience days still name the body part + the gym mistake/problem** ("Desk job, flat glutes? 6 moves", weekly review 2026-12-13: body-part problem/mistake hooks got all exercise shares, 21-30 per 1k reach, audience-only hooks 0.48-0.58x), `engine/make_exercise_reel.py`, `posts/reels.md`. Tue 9:37 AM: weekly workout series (`posts/series.md`).
- **12:52 PM: myth-busting Reel** (`engine/render_reel2.py`, **≤ 15-16 s including VO**, see "Building a myth Reel"). Topic from `topics.md`: **Indian food / daily-habit topics only** (weekly review 2026-12-13: exercise-trend myths 17-101 reach, dropped; every midday myth Reel 12-05..12-12 averaged ~60 reach whatever the topic, while 6:25 PM Reels averaged ~225, so the SLOT is the problem: the owner was sent the cron to move this slot to 21:22 IST; if the trigger moves, still publish ≥ 3 h after the 6:22 Reel). Hook = **"right-now situation"** style first (see hook bank). 14.8-15.4 s myth Reels are fine; keep ≤ ~15 s. **At least 1 a week uses the VERSUS hook** ("Gur or sugar?", "Bajra or wheat roti?"): versus posts averaged 1.10x median reach and the most comments (weekly review 2026-11-29; down to 1 a week on 2026-12-13: versus myth Reels this week 0.11x and 0.42x). Folder `posts/DATE-am/`.
- **6:22 PM: daily nutrition tips Reel** (owner request 2026-11-27, replaces the Mon/Wed/Fri carousel) — colourful healthy-food tip card animated with `engine/make_tips.py --reel`, topic from `posts/nutrition.md` (rules there). **Max 6 rows (3 per column), default hold (3.0 s, no `"hold": 4.5`) and the whole Reel ≤ ~12 s including VO** (weekly review 2026-12-06: 8-11 s tips Reels averaged ~180 reach; the 20-22 s VO + 4.5 s hold ones fell to ~130 and saves did not rise, 2 in 6 vs 3 in 4). VO on tips Reels = 3 short lines max: hook, one summary line, CTA question. A MAJOR festival day (list in the festival section) gets the festival greeting instead.
- Hook in the first second: the first frame already shows the bold question. Questions naming a real problem ("Gym daily but no muscle?" got 106 shares) beat general facts. **Best style now (weekly review 2026-12-13): "right-now situation"**: a moment the viewer is in tonight/today + the problem ("Sleepy but can't sleep?" 643 reach = 4.1x tips median, 5 saves; "Shaadi buffet tonight?" 363 = 2.3x). Use it for at least 3 tips + 2 myth Reels a week.
- CTA: no "Comment KEYWORD". Ask a one-word-answer question ("RICE or ROTI?") and say "I reply to every comment". Keep "save this" + "send to a friend who …".
- Captions: first line = the hook; under ~1200 characters; max 5 hashtags (see Pre-publish check).
- Never post clips downloaded from other creators (e.g. Drive folder 1dQhb6Ss5-VM9P82DTZtNX6M2l_2qHHjz): ideas only. Music: only our own generated beat.
- Owner's manual part (remind in the Monday daily update): reply to comments fast, comment on 10–15 bigger Indian fitness accounts daily, add a trending sound in the app when possible, look for collab partners (create_* actions accept `collaborators`).

## Trial Reels test (owner 2026-12-14: "Views are stuck in 200 300") — overrides Publishing step 3 for the 2 daytime slots
Data 11-30..12-14 (39 Reels): median ~126 views, 0 comments on every Reel for 2 weeks, ~0 shares, 0 follows, likes ~2.6% of views; followers fell 863 → 338 (fake-follower cleanup). Each Reel first goes to followers who don't watch, so Instagram stops pushing it at ~100-150 views. Only the evening right-now-situation tips Reels broke out (363, 647).
1. **9:07 exercise Reel and 12:52 myth Reel: publish as Trial Reels** (shown to non-followers only): add `"trial_params": {"graduation_strategy": "SS_PERFORMANCE"}` to create_video_post (Instagram shares it with followers by itself if it does well). The 6:22 PM tips Reel stays a normal Reel (control).
2. If the call errors because of trial_params, FIRST pull the latest media (never retry blind, see Pre-publish 6d); only if nothing went live, publish once without trial_params and write "trial ✗ <reason>" in the notification and log.
3. Log `trial: yes` in posts/log.md. Facebook / Threads cross-posting is unchanged.
4. Judge in the 12-20 weekly review: median views of trial vs normal daytime Reels (baseline 12-07..12-13: exercise ~105, myth ~85). Keep trials if their median ≥ 1.3x the baseline; otherwise revert and log it in posts/tuning.md.

## New formats (owner-approved 2026-12-14: POV/meme, character skits, real photos, episode series) — overrides the slot formats above
Why: every Reel used the same template + AI voice + stock photos; median ~126 views, 0 comments for 2 weeks. Topics stay (food, sleep, audiences); the FORMAT changes.
- **9:07 exercise slot → episode series** (`posts/series_daily.md`): same exercise renderer, hook label = "DAY X/7 · <SERIES>", outro "Day X+1 tomorrow, follow so you don't miss it", caption starts "Day X/7:". One series per audience, 7 episodes. Trial Reel. Tue stays the weekly workout carousel.
- **12:52 slot → POV/meme Reel on Mon/Wed/Fri/Sun** (`engine/make_pov.py`, ideas `posts/pov.md`, ~9-10 s) **and character skit on Tue/Thu/Sat** (`engine/make_skit.py`, cast + episodes `posts/skits.md`, ~14-16 s). These replace the myth Reel; the myth/fact lives in THE FIX / THE LESSON card. Trial Reel. If the bank's next idea fails the duplicate guard, take the next one or write a fresh one in the same style for the next audience in rotation.
  - Both makers write `<out>.vo.json` (Hindi VO from each scene's "vo"; skits use 2 voices and no burned subtitles because the bubbles are the subtitles). Copy it to the post folder as vo.json, `voiceover.py measure` it, fit each scene's dur to line + 0.4 s, re-render, then `voiceover.py mix`.
  - No 3D objects on POV/skit Reels (the 3D emoji reactions/characters replace them); 3D stays on exercise + tips Reels.
  - Caption: line 1 = the POV line / skit title as a question ("Uncle vs Coder: does the gym cancel 9 hours of sitting? 😂"), then the fix in 3 lines, the send line for that audience, the one-word question, max 5 hashtags. Skits: "EP <n>" in line 1 and "Follow for the next episode".
- **6:22 PM tips Reel: unchanged** (still the best performer, the control).
- **Real photos** (`library/own/`, owner's phone shots): use them FIRST whenever the tags match (food, office, students, parents, site work), in every renderer (`"photo": "own/Own_dal_01.jpg"`). Ask the owner for more in the Monday update until there are 20+.
- Log the format in posts/log.md (`fmt: series DAY 2/7` / `fmt: pov` / `fmt: skit EP 3`). The 12-20 weekly review compares median views per format vs last week's myth (~85) and exercise (~105) medians.

## Audience categories (owner request 2026-12-13: "target IT people, students, aged people, she, he, heavy work, each category")
Gym-goers stay the base audience. On top of that, rotate these 6 audiences so each one gets **at least 2 of the ~21 posts a week** across the 3 slots:
**IT/desk workers** (long sitting, WFH, night shift) · **Students** (exams, hostel/PG food, late study) · **Seniors 50+** (parents, dadi-nana) · **Women** · **Men** · **Heavy work** (labour, delivery riders, drivers, farmers, shop/standing jobs).
1. topics.md, posts/nutrition.md and the posts/reels.md rotation are already interleaved with lines tagged `[Audience]`: keep taking the first `[ ]`. When refilling a bank, give every audience at least 2 new lines, interleaved with general topics.
2. Hook: the first frame names the person or their situation ("9 hours at the laptop?", "Exam tomorrow?", "60+ and scared of weights?", "Lifting sacks all day?"), using the hook bank. Caption send line targets them: "send to your office buddy / roommate / mummy-papa / a friend who works on site".
3. One audience hashtag may be one of the 5: #DeskJob, #StudentLife, #FitAfter50, #WomenFitness, #MenFitness, #HardWork.
4. Hindi VO: use respectful "आप" for Seniors Reels, the usual friendly tone for others.
5. Safety per audience: **Seniors** — slow moves, hold a chair or wall, no jumps or heavy lifts, caption line "Check with your doctor first if you have a health condition". **Heavy work / IT pain topics** — general tips only; pain that lasts, numbness or injury → see a doctor. **Students** — never promote energy drinks, pills or crash diets. **Women** — no pregnancy, period or hormone medical advice.
6. Photos: library/ has no office, student, senior or worker photo yet. Until the owner adds some, use the closest: desk/stress → 07, 25, 40; stretching → 24, 48; students/sleep → 26, 25; seniors/walking → 16, 19; heavy work → 12, 36, 32. When new photos appear, tag them in library/index.json (office, laptop, student, senior, worker).
7. Log: add `aud: <Audience>` to the posts/log.md line. Weekly review: add an "Audience" column, report median reach per audience, lean toward the winners, but keep every audience at ≥ 1 post a week for 3 weeks before cutting one.

## Hindi voiceover + Hindi subtitles (owner request 2026-12-02: every Reel)
Every Reel (exercise, myth, nutrition tips) gets a Hindi voiceover with Hindi subtitles burned in, using `engine/voiceover.py` (natural Kokoro Hindi voices, fetched once from GitHub into engine/voices/, not committed; it pip-installs kokoro-onnx + soundfile itself). **Owner 2026-12-17: the old Piper voices sounded robotic, never use them** ("piper:rohan" etc.). Voices: **omega** (male, default), psi (male, 2nd character), alpha / beta (female). Old names in older specs map automatically (rohan→omega, pratham→psi, priyamvada→alpha). Two female skit characters: alpha + beta. **Owner 2026-12-17: Kokoro still sounds flat, chose the free option:** voiceover.py now uses Microsoft Edge Hindi voices first (Madhur male / Swara female, with a "mood" per line: hook excited, CTA friendly) and falls back to Kokoro by itself if Microsoft is unreachable (owner allowed speech.platform.bing.com on 2026-12-17; voiceover.py loads the proxy CA itself). Write VO lines like real speech with feeling (short, "!" on the hook, "?" on questions); a line may set "mood". If the run prints "edge voice unavailable", add "VO: Kokoro (Microsoft voice not allowed yet)" to the notification. Trial: posts/2026-12-02-am.
**Owner 2026-12-17 (3rd ask): "no feelings, point-to-point reading, want full scripted voiceover". For every Reel except skits, use SCRIPT MODE:** vo.json has `"script": "<one flowing spoken script>"`, `"t": 0.1`, `"voice": "ava"`, `"speed": 1.05`, `"cta_sub_y": 1260` (no "lines"). It is spoken as ONE continuous take, like a creator talking to camera, and subtitles follow each sentence. Write it like you talk to a friend, **in full sentences joined with connectors and with feeling** (owner 2026-12-17: "add more feelings and full sentences with joiners like aur, kintu, parantu"): open with the viewer's situation as a question ("...मन कर रहा है ना?"), react ("लेकिन रुको...", "यार", "सच बताऊँ?", "बिल्कुल!"), and JOIN every point to the next: और, लेकिन, पर, किंतु / परंतु (now and then), क्योंकि, इसलिए, तो, फिर, अगर...तो, जब...तब, जिसमें / जो. Use "..." for a dramatic pause, "!" for excitement, "?" for a question to the viewer. Give the reason ("क्योंकि ...") and the payoff ("स्वाद भी और सेहत भी!"), then the one-word question + "कमेंट करो!". Never a list read out; no one-word fragments. **Feeling (owner 2026-12-17, 4th ask: "feeling is missing, make it realistic"):** script mode speaks each sentence with its own emotion and natural pauses, then joins them into one warm, room-sounding take. Emotion is picked automatically from how the sentence is written (opening "?" = curious, "रुको..." / "..." = dramatic slow pause, "क्योंकि..." = serious, "!" = excited/happy, last line = friendly), so write the punctuation on purpose. Force one by starting a sentence with {excited} {happy} {curious} {dramatic} {serious} {calm} {friendly}. Same facts as the screen. Speed 1.12. Budget (~2.2 words/s): tips ≤ ~38 words (~16 s), POV ≤ ~35, myth ≤ ~50, exercise ≤ ~60; `measure` it, then LENGTHEN THE SCENES to the voice (tips: raise "hold"; others: scene "dur") so the picture keeps moving and is never a frozen last frame for more than ~1 s. These longer limits replace the ≤ 12 / 16 / 21 s Reel lengths while this voice test runs; the 12-20 weekly review compares reach and watch time vs the shorter Reels. Skits keep "lines" (each character speaks its own bubble). Example (owner liked this style): "सर्दी की ठंडी रात है, और गरम-गरम सूप का मन कर रहा है ना? लेकिन रुको... पैकेट वाला सूप मत लेना, क्योंकि उसमें कॉर्नफ्लोर और क्रीम भरा होता है। इसलिए घर पे टमाटर या दाल का सूप बनाओ, जिसमें स्वाद भी है और सेहत भी! तो बताओ, आपको क्या पसंद है, टमाटर या दाल? कमेंट करो!"
**OWNER'S OWN VOICE (owner 2026-12-17: free AI voices still sound like AI; chose "Record my own voice") — overrides the AI voice whenever a recording exists.**
- Every evening at 20:37 IST the task "FitDecoded voice scripts + collector" plans TOMORROW's 3 Reels in `posts/<tomorrow>-plan.md` (per slot: topic/idea, hook, on-screen points, and the Hindi `script`), creates the Drive folder `FitDecoded Voice/<tomorrow>/` (root id 1zYlKHMNDbvy1YA1FG_eihYTC8QgTuAD1) with subfolders `1 Morning`, `2 Midday`, `3 Evening`, puts the scripts in a Google Doc there and sends them to the owner. Skit days: midday has no script (the 2 characters stay AI voices).
- The owner records each script as a voice note and uploads it into its subfolder. The same task runs at 08:37, 12:37 and 17:37 IST, downloads any new recording into `posts/<date>-voice/<exreel|am|pm>.<ext>` in this repo and pushes.
- **Slot runs:** after pulling, if `posts/<date>-plan.md` has your slot, use ITS topic, hook, points and script exactly (still run the duplicate guard; if it fails, choose a new topic and use the AI voice). If `posts/<date>-voice/<slot>.*` exists, add `"recording": "../posts/<date>-voice/<file>"` to vo.json next to the same `script`: voiceover.py cleans the voice note (noise, level, silences) and times the subtitles from its pauses. Fit scene lengths to `measure`. Caption line: "🔊 Sound on!" (not "Hindi voiceover"). Log `VO: owner` or `VO: AI (no recording)`; the weekly review compares reach/watch time of owner-voice vs AI-voice Reels.
- No recording → script mode with **voice "ava"** (closest AI voice the owner picked on 2026-12-17), speed 1.05.
1. (line mode, skits only now) Before rendering, write `vo.json` in the post folder (format in the voiceover.py docstring): voice "omega", speed 1.05, one line per scene, `t` = that scene's start time + 0.1. Text in **Devanagari** only (English words written in Devanagari: प्रोटीन, कैलोरी, डम्बल), short spoken Hindi like a friend, same facts as the screen (never new numbers). CTA line asks the one-word question and ends "कमेंट करो"; give it `"sub_y": 1260` on myth/tips Reels so it sits above the like/share icons.
2. `python3 voiceover.py measure ../posts/DATE/vo.json` prints each line's length. Make every scene `dur` ≥ its line length + 0.4 s. **Shorten the line first, lengthen scenes only as a last resort** (weekly review 2026-12-06: VO stretched Reels to 18-22 s and reach fell; keep the playbook length: tips ≤ ~12 s, myth ≤ ~16 s, exercise ≤ ~21 s). Aim for ~2-2.5 s per line, max ~8 Hindi words. Then fix the `t` values to the new scene starts.
3. Render the Reel to a scratch file, then `python3 voiceover.py mix /tmp/raw.mp4 ../posts/DATE/vo.json ../posts/DATE/reel.mp4` (keeps our generated beat quieter under the voice, exports at higher quality: CRF 17, 192k audio).
4. In the contact sheet, check that the Hindi subtitles don't overlap other text or icons (move with `sub_y` / per-line `sub_y`; keep 1200-1560) and the Devanagari renders properly. Add "🔊 Hindi voiceover, sound on!" as a caption line before the save CTA.
5. If voiceover.py fails, post the Reel without voice rather than skipping the post, and say "VO ✗ <reason>" in the notification.

## 3D motion objects (owner request 2026-12-02: every Reel)
Real Three.js 3D objects (lime/black brand materials, soft shadow) fly in and spin on top of the Reel. Setup once per session: `sh engine/setup3d.sh` (Chrome + Playwright are preinstalled). Example: posts/2026-12-02-am/3d.json.
1. Write `3d.json` in the post folder (format in `engine/add_3d.py` docstring): 2-3 items, each tied to one scene (`t` = scene start, `dur` = scene length). Objects: dumbbell, kettlebell, plate, shaker (protein/whey), roti, bowl (dal/curd/sabzi), apple (fruit), egg, text (short 3D word). Pick ones that match the scene (exercise Reels: dumbbell/kettlebell/plate on hook and outro; food Reels: roti/bowl/apple/egg/shaker). Hook item `motion: "fly"`, others "spin".
2. Place on empty photo areas only, size 360-500: hook top-right (x ~560, y ~140); explain scenes bottom-left (x ~40, y ~1120) because HUD stats sit top-right; list scenes bottom-right (x ~580, y ~1130). Never cover headlines, stat cards, list rows, exercise clips, subtitles or CTA buttons.
3. Order: render to /tmp/raw.mp4 → `python3 add_3d.py /tmp/raw.mp4 ../posts/DATE/3d.json /tmp/raw3d.mp4` → `python3 voiceover.py mix /tmp/raw3d.mp4 ../posts/DATE/vo.json ../posts/DATE/reel.mp4`. Check the contact sheet for overlap and move items if needed.
4. If add_3d.py fails, continue without 3D (use /tmp/raw.mp4) and say "3D ✗ <reason>" in the notification.

## Pre-publish check (owner-approved 2026-11-29, every post, before execute_action) — overrides older caption rules
Ideas adapted from github.com/Jakeschincariol/instagram-agent-skill (MIT). Do every step; fix and re-check until all pass.
1. **3 hooks, pick 1.** Write 3 hook options for the cover/first frame and caption line 1, each in a different style from the bank below. Score each 1-5 on: names a real problem or belief the viewer has, specific (food/number/situation), ≤ 6 words on screen, curiosity (answer not given away). Use the highest total; write all 3 + scores in the post folder's `hooks.md`.
   Hook bank: myth question ("Rice makes you fat?") · problem ("Gym daily but no muscle?") · number shock ("8 spoons of sugar in your chai") · mummy/desi belief ("Mummy says ghee is bad?") · mistake ("Stop doing crunches for belly fat") · list promise ("6 moves, no gym") · before-after ("+2 kg after one cheat meal?") · versus ("Rice or roti?") · **right-now situation** ("Shaadi buffet tonight?", "Sleepy but can't sleep?", "Exam tomorrow, no breakfast?"; best style since 2026-12-13).
2. **First 125 characters.** Only ~125 characters show before "… more". They must contain the hook AND a reason to tap (no hashtags, no handle, no "Hey guys"). Check with `python3 -c "print(len(open('caption.txt').read().split('\n')[0]))"` style counting on the caption text.
3. **Hashtags: max 5**, every one starting with #, #FitDecoded first, at the end. (Instagram's limit changed to 5 in Dec 2025 — this replaces "5–8" / "8–10" below.)
4. **Handle:** only @fitdecoded.india (never @fitdecoded / @FitDecoded).
5. **Human tone:** no em dashes (—), no "unlock", "elevate", "journey", "game-changer", "dive into", "in today's world", no zero-width characters. Keep it like a friend talking, simple English + a little Hinglish.
6. **Duplicate guard (owner 2026-12-10: "Don't post duplicate reels"):** never publish a Reel/post that repeats an earlier one. Before rendering AND again right before execute_action:
   a. Pull the last 30 days of media (media_id, timestamp, media_caption) via Windsor and grep `posts/log.md` (all time). Block if any post has the same first line, the same topic, the same myth/fact statement (e.g. "Only running burns fat" ran 12-08 incline walk AND 12-10 skip rope = near-duplicate), the same versus pair, or the same main food list (≥ 3 of the same foods/moves in the same angle).
   b. Exercise Reels: never the same body part within 7 days, and never the same 6 clips/order as any earlier Reel.
   c. If blocked, take the next topic that passes; if none passes, write a fresh topic. Note "dup check ✓ (vs <closest earlier post>)" in hooks.md.
   d. Same media posted twice (e.g. the 2026-11-25 chai carousel after 'failed' calls): never retry a publish before pulling the latest media; if a duplicate went live, tell the owner in the notification (do not delete on your own).
7. **Accuracy:** every number has "~" and is well established (see Accuracy).

## Weekly audit + niche research (part of the Sunday 9:41 PM weekly review, owner-approved 2026-11-29)
1. Pull the last 28 days per post (media_type, caption, views, reach, shares, saves, follows). For each format separately (Reels vs carousels), compute the median reach and each post's **outlier multiple** = reach ÷ median. Also rank by **shares per 1000 reach** (sends = the strongest growth signal).
2. Top 3 and bottom 3 by multiple: note hook style (from the bank), topic theme, length. Write `posts/weekly.md` (newest week on top).
3. Niche research with WebSearch: find what's working for big Indian fitness/nutrition creators this month (myths, food comparisons, trending formats). Never copy their content or clips; ideas only. Add 6-10 new `[ ]` topics to the top of `topics.md`, each tagged with the hook style that fits, prioritising themes of our top outliers.
4. Retire any hook style whose posts averaged < 0.5x median for 2 weeks; add it to a "Retired hooks" line in `posts/weekly.md`.
5. Profile reminder for the owner (things the API can't change): bio first line says who it's for, link in bio for the promised guides, 3 pinned posts = current best Reels, highlights. List only the ones still not done.

## Daily growth review + self-tuning (12:52 run, every day)
After the data review, write a "Tuning" block in posts/insights.md and apply it to the next posts (keep changes small, one at a time, and log them in `posts/tuning.md` with date, change, reason, and the metric to check):
- Compare Reels with Reels: avg views, reach, shares, saves, follows over the last 7 days vs the 7 before. Followers trend from account data.
- Best/worst 3 Reels: what hook wording, topic theme, length, first-scene photo they had. Lean the next topics and hooks toward the winners; stop a hook style that lands below half the median.
- Length test: if Reels under 16 s average more views than longer ones, keep short; otherwise try +3 s. Exercise Reels: try 5 vs 6 moves when views stall for 5 days.
- If 7-day follows = 0 and views fall 2 weeks in a row, change one bigger thing (new hook format, new cover style, or different topic theme) and say so in the notification.
- Never break safety/accuracy rules or the no-downloaded-clips rule to chase views.

## Exercise steps (owner request 2026-11-24)
- On WORKOUT topics only (gym, home workout, muscle building, form, cardio, warm-up, soreness, rest; NOT food/diet topics), add exercise detail: in the caption, a "🏋️ Try this:" block with 3 exercises, each with sets x reps and 2-3 short form steps, plus the main muscles worked.
- Exercise demo series (PROTOTYPE, not live yet): `engine/make_exercise.py` renders an animated demo slide (looping MP4 + still JPG) showing the movement, the target-muscle chips and numbered steps. Sample: `posts/sample-exercise/`. Grid version (owner liked a 6-move animated grid with muscle maps): `engine/make_workout_grid.py` → `posts/sample-exercise/arms.*`. Owner APPROVED on 2026-11-24 for the weekly workout series only: the animated grid is posted as an MP4 item inside a carousel (not a Reel). See `posts/series.md`; it runs on its own weekly scheduled task.

## Visual style (v2 — always use this)
The owner's brand look: dark gym photos, lime (#C5F536) paint-brush labels, heavy italic headlines with one lime highlight word, lime icon circles, glassy HUD stat cards, FitDecoded logo. Use ONLY the v2 renderers below with photos from `library/`.

### Choosing photos
- `library/index.json` maps each of the owner's 50 photos to tags. Pick photos whose tags match the topic (e.g. rice → FitDecoded_28/39, sleep → 26, protein → 05/10/23, women → 02/21/32, walking → 16/19/34).
- Use a different photo for each scene/slide where possible, and avoid the photos used in the last 3 posts (check `posts/log.md`, which records the photos used).
- `focus` [x, y] (0-1) shifts the crop: y≈0.2 keeps faces/upper body, 0.5 centres.
- If the owner adds more images to `library/`, add them to `index.json` with tags.
- Exercise video clips (owner's animated workout bundle, added 2026-11-25) are NOT in git: they are GitHub Release assets (`videos-men-*`, `videos-girl-*`), listed in `library/videos.json` (exercise name, category, public `url`). Re-import with the "Import exercise videos from Google Drive" Action. Use them only where video is allowed: the weekly workout series and the daily exercise Reel (owner-approved 2026-11-25, see `posts/reels.md`, scheduled task "FitDecoded daily exercise Reel", 9:07 AM IST except Tuesdays).

### Accuracy
Every number (protein grams, calories, hormone ratios) must be a well-established approximate value; round and prefix "~". If unsure, leave the number out. No medical claims.

## Building a myth Reel (12:52 slot)
Structure (~15 s): hook 2.0 → reveal 2.2 → explain 3.6 (0-2 HUD stats) → list 4.2 (3 items) → cta 2.8 with `head` + `tag` question (e.g. head "COMMENT YOUR PICK", tag "RICE or ROTI?", body "I reply to *every* comment"). Skip the quiz scene. Publish with create_video_post, `cover_url` = cover.jpg, share_to_feed true. Older notes:
1. Write `posts/YYYY-MM-DD/spec.json` in the format of `engine/render_reel2.py` docstring (example: `posts/sample-v2/reel_spec.json`). Proven structure (22–26 s):
   hook (2.8s) → quiz (3.2s, seconds 3) → reveal (2.8s, MYTH or FACT) → explain (4.2s, 0-2 HUD stats) → list (5s, 3 items with Font Awesome icons) → cta (3.6s, one-word KEYWORD).
   - Headlines short; mark ONE key word with *stars* for lime. Hook headline ≤ 5 words. Item titles ≤ 3 words, descriptions ≤ 6 words.
   - Add a short Hinglish `sub` (subtitle) line to most scenes, like the owner's older Reels (e.g. "Kya roti se weight badhta hai?").
   - Icons are Font Awesome solid names; check they exist in `engine/assets/fa_solid_map.json`.
   - Vary MYTH and FACT answers.
2. Render: `cd engine && python3 render_reel2.py ../posts/DATE/spec.json ../posts/DATE/reel.mp4 ../posts/DATE/cover.jpg`
3. Check: extract 6 frames with ffmpeg, make a contact sheet, and look at it. Fix any text overflow/overlap and re-render.

## Building a carousel (6:22 PM, Mon/Wed/Fri only)
Write `posts/DATE-pm/spec.json` in the format of `engine/make_post2.py` docstring (example: `posts/sample-v2/spec.json`): **6 slides**: cover → verdict (with 1-2 HUD stats) → list (3-5 icon rows, saveable checklist/numbers) → compare (3-4 DON'T → DO swap rows with Indian food/habits, each side ≤ 5 words) → truth (truth box, 3 focus points, comment CTA) → follow (headline, 3 perks, "Send this to a friend who …" line). More slides = more swipe time, and Instagram re-shows unseen slides to people who didn't swipe, giving each post a second chance in feed. Render with
`cd engine && python3 make_post2.py ../posts/DATE-pm/spec.json ../posts/DATE-pm/slide` → slide_1.jpg … Look at the slides before posting. Use a different topic from the morning Reel.

## Festival posts (evening slot)
- UPDATED 2026-11-25 (owner-approved): only MAJOR days get a festival post (small ones got 1–5 views): Diwali (main day), Holi, Eid al-Fitr, Eid al-Adha, Christmas, New Year, Republic Day, Independence Day, Raksha Bandhan, Ganesh Chaturthi, Navratri start, Dussehra, Janmashtami, Maha Shivratri, Guru Nanak Jayanti, Makar Sankranti/Pongal/Lohri, Onam, International Yoga Day, World Health Day, Women's Day, Men's Day. Confirm the date by WebSearch; never guess. The old list below is reference only:
  - All religious/cultural festivals of every community in India, including regional ones (e.g. Guru Nanak Jayanti, Chhath, Lohri, Bihu, Onam, Pongal, Ugadi, Baisakhi, Ganesh Chaturthi, Navratri days, Diwali days, Eid, Muharram, Christmas, Buddha Purnima, Mahavir Jayanti, Parsi New Year, Ekadashi-type big observances, Teej, Karva Chauth, Raksha Bandhan, Janmashtami, Holi, Maha Shivratri).
  - Indian national days (Republic Day, Independence Day, Gandhi Jayanti, Children's Day, Teachers' Day, National Sports Day Aug 29, etc.).
  - USA holidays and observances (New Year, MLK Day, Valentine's Day, St. Patrick's Day, Easter, Mother's Day, Memorial Day, Father's Day, Juneteenth, July 4, Labor Day, Halloween, Veterans Day, Thanksgiving, Black Friday, Hanukkah, Christmas, Kwanzaa, etc.).
  - Global health/fitness days (World Health Day, Yoga Day, World Heart Day, World Diabetes Day, Men's/Women's Day, World Mental Health Day, Global Running Day, etc.).
  - Skip only pure novelty "National <food> Day" entries unless they are fitness/health related.
  - Confirm the date of every lunar or moveable festival with a search result for this year. Never guess a date.
  - If several apply on one day, pick the one most relevant to the audience (Indian festivals first, then health days, then USA holidays) and mention the others in the caption if natural.
- If it is a festival: the evening post is a festival greeting instead of the normal carousel. Write `posts/DATE-fest/spec.json` (format in `engine/make_festival.py` docstring: greeting, sub, 2 festival colours, 3 festival icons, 3 festive fitness tips), render with `cd engine && python3 make_festival.py ../posts/DATE-fest/spec.json ../posts/DATE-fest/slide`, look at the slides, then publish both slides with `create_carousel_post` (or `create_image_post` with slide_1 if only one).
- Festival caption: warm greeting → 1-line fitness angle → the 3 tips → "Comment 🙏 if you're celebrating!" → tagline → festival hashtags + #FitDecoded. Keep it respectful and inclusive; no religious claims.
- More icon ideas: Thanksgiving 🦃🥧🍁 · Halloween 🎃👻🍬 · July 4 🎆🇺🇸⭐ · Valentine's ❤️🌹💪 · Gurpurab 🙏🪔✨ · Children's Day 🎈⚽✨ · health days ❤️🧘🏃.
- Festival icon ideas: Diwali 🪔🎆✨ · Holi 🎨🌈💧 · Christmas 🎄🎁✨ · Eid 🌙🕌✨ · Sankranti 🪁☀️🌾 · Republic/Independence Day 🇮🇳🚩✨ · Yoga Day 🧘🌞✨ · Navratri/Dussehra 🔥🌸✨ · Onam 🌸🍌🥥 · Raksha Bandhan 🎁🍬✨ (check each icon exists).

## Publishing
1. Commit and push the post folder to `main` (`git -c push.negotiate=true push origin main`).
2. Public URL pattern: `https://raw.githubusercontent.com/mrudulraval74/fitdecoded-media/main/posts/<folder>/<file>` — confirm it returns HTTP 200 with curl before posting.
3. Reel: Windsor `execute_action` → `create_video_post` with `video_url`, `share_to_feed: true`, `thumb_offset: 1500`, caption.
   Carousel: `create_carousel_post` with the slide URLs in order and caption.
4. Caption format: hook line with emoji → "MYTH or FACT?" teaser → 4–6 short emoji lines of value → 3 action steps → `🔖 Save this for later & 📤 send it to a friend who <relatable situation>` (primary CTA) → a one-word-answer question + "I reply to every comment 💬" (no keyword CTA) → follow line → tagline → max 5 hashtags, every one starting with # (#FitDecoded first).
5. Append to `posts/log.md`: `date | reel/carousel | topic | KEYWORD | media id | photos used`. Commit + push.

## Replying to comments (engagement)
- Each run, pull comments from the last 7 days (fields: media_id, media_caption, comment_id, comment_text, comment_username, comment_parent_id, comment_timestamp).
- Replies already sent are recorded in `posts/replied.md` (one comment_id per line). Never reply twice.
- If a comment contains that post's KEYWORD, reply with the promised value (e.g. the 5 snacks) in a short friendly message, ≤ 600 characters.
- For other genuine comments/questions, reply briefly and helpfully. Skip spam, abuse, or anything needing medical advice (reply: suggest consulting a doctor). Never reply to your own replies.

## Auto posting time (no owner input needed)
- `posts/schedule.md` holds the candidate times, the EXPLORE/EXPLOIT rule, the history and both trigger ids.
- Every run: fill in the 24h reach for that slot's posts from 1+ days ago in the History table. Add today's row. Then pick TOMORROW's time for your own slot by the rule, and call `update_trigger` (Claude Code Remote) on your own slot's trigger id with `cron_expression` like `CRON_TZ=Asia/Kolkata 22 9 * * *`. Update "Current settings", commit and push. Mention the new time in the notification ("Tomorrow's post: 3:22 PM, testing").
- Only change your own slot's trigger and only its cron_expression. Never create, delete or disable triggers.
- Duplicate guard: if posts/log.md already has today's entry for your slot, do not publish again. Exit quietly with no notification. This happens when a time change makes the trigger fire a second time on the same day.

## Daily data review (every run, before choosing the topic)
1. Pull the last 30 days per post: media_id, timestamp, media_type, media_views, media_reach, media_like_count, media_comments_count, media_saved, media_shares, media_follows, media_profile_visits. Pull account daily: views, reach, views_non_followers, accounts_engaged, followers_count.
2. Score each post: `score = reach + 5*shares + 5*saves + 10*follows + 3*comments + 3*profile_visits` (skip posts < 24 h old). Match media_id to topics via `posts/log.md`.
3. Rewrite `posts/insights.md`: date of review, a table of the last 14 posts (date, topic, views, reach, shares, saves, follows, score) sorted by score, then 3 short bullet learnings (best theme, best cover style, what flopped) and the plan for today.
4. Use it: if a theme (e.g. Indian food, weight-scale, protein) is in the top 3 by score, pick the next `[ ]` topic in that theme today (move it to the front of topics.md). If a post format/hook clearly flopped (score < half the median), don't repeat that hook style. Add 1-2 new topics inspired by the top post when the bank allows.
5. Timing: convert each post's timestamp to IST and add a "Best time" table to insights.md: time bucket (7–10 AM, 10 AM–1 PM, 1–4 PM, 4–7 PM, 7–10 PM, 10 PM+), number of carousels, average reach after 24 h. Compare like with like: Reels with Reels, carousels with carousels (festival posts excluded). Once a bucket has ≥ 5 carousels and its average reach is ≥ 1.5× the current slot's, recommend the change in the owner's notification (do not change the schedule yourself).
6. Commit `posts/insights.md` with the post.

## Daily update (to the owner's phone)
After posting, pull yesterday's account insights (views, reach, likes, comments, shares, saves, follower_count / followers_count) and the latest posts' media_views/media_reach, and send ONE short push notification + final message:
"✅ Posted: <topic> (<format>) · Yesterday: <views> views, <reach> reach, +<new> followers (total <n>), <comments> comments · Best post this week: <topic> (<views> views) · Replied to <k> comments · Insight: <one learning from insights.md>."
If anything failed (render, push, publish), say exactly what failed and do not retry publishing more than once. Before any retry after a publish error (e.g. Instagram 'Application request limit reached'), pull the latest media via Windsor: on 2026-11-25 both 'failed' calls had actually published, creating a duplicate.
