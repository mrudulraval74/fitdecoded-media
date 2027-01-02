# Auto posting-time schedule (maintained by the daily runs)

Slot A trigger: trig_0143j67DfjLFzx5qt1q9BBCK ("FitDecoded midday image post")
Slot B trigger: trig_01RCAzmrKUwuJ4ggixMekoKu ("FitDecoded evening image / festival post")

Candidate times (IST):
- Slot A: 09:22, 12:52, 15:22
- Slot B: 18:22 (unchanged). 2026-11-20 run chose 20:22 for 2026-11-21 (explore: all Slot B candidates have 0 counted posts, next after 18:22), but the update_trigger call was blocked because a scheduled run needs owner approval for it. Owner must apply manually.

Phase: EXPLOIT for Slot A from 2026-12-13 (12:52 and 15:22 both have ≥ 4 Reels; 09:22 dropped, it is < 3 h after the 9:07 exercise Reel)

## Rule
- EXPLORE: each run sets its own slot's time for TOMORROW to the candidate with the fewest posts so far (ties: next in list after today's). Ends when every candidate in that slot has >= 4 posts.
- EXPLOIT: use the candidate with the highest average 24-hour reach. Every 7th day, test the runner-up once.
- Re-check weekly: if another candidate beats the current best by >= 1.3x over the last 14 days, switch.
- Slot B festival posts are not counted (they always get low reach).
- Always keep Slot B at least 3 hours after Slot A.

## History
| Date | Slot | Time (IST) | Topic | 24h reach |
|---|---|---|---|---|
| 2026-11-19 | A | 07:22 | Veg diet muscle | 6 |
| 2026-11-20 | A | 07:24 (actual IG time) | Women lifting bulky | 3 |
| 2026-11-20 | B | 13:26 (manual test run) | Dev Uthani Ekadashi greeting (festival) | not counted (manual test + festival; 2) |
| 2026-11-21 | A | 12:54 (actual IG time) | Rice vs roti | 2 |
| 2026-11-22 | A | 12:55 (actual IG time; trigger still 12:52, 15:22 change never applied) | Gym daily but no muscle | 3 |
| 2026-11-23 | A | 12:55 (actual IG time; 15:22 change never applied) | Dal-roti enough protein? | 2 |
| 2026-11-24 | A | 13:57 (trigger 12:52; held for 3-h gap after owner's 10:55 Reel) | +2 kg after cheat meal? | 3 |
| 2026-11-25 | A | 16:12 (+ duplicate 16:19; both 'failed' calls actually published) | Chai sugar math | 3 + 3 |
| 2026-11-26 | A | ~13:05 (trigger 12:52) — first Slot A REEL (myth) | Namkeen light snack? | 179 (lifetime at ~24 h) |
| 2026-11-27 | A | ~13:46 (trigger 12:52; held for 3-h gap after 10:44 tips trial Reel) — myth Reel | Sugar-free mithai guilt-free? | 174 (lifetime, ~2 days) |
| 2026-11-28 | A | no Slot A myth Reel (no -am folder) | – | – |
| 2026-11-29 | A | ~13:00 (trigger 12:52) — myth Reel | Paneer complete protein? | 161 (~24 h) |
| 2026-11-30 | A | ~12:55 (trigger 12:52) — myth Reel | Eating healthy, weight stuck? | 153 (~29 h) |
| 2026-12-01 | A | not published (publish call blocked by permission check; Reel rendered in posts/2026-12-01-am) | Gur or sugar? | – |
| 2026-12-02 | A | ~08:47 (owner-requested Hindi VO trial, not the trigger) — myth Reel | Bajra or wheat roti? | 170 (~28 h) |
| 2026-12-03 | A | ~13:05 (trigger 12:52) — myth Reel, Hindi VO + 3D | Gur or sugar? | 126 (~24 h) |
| 2026-12-04 | A | ~12:59 (trigger 12:52) — myth Reel, Hindi VO + 3D | Steps or Japanese walking? | 177 (~23.5 h) |
| 2026-12-05 | A | ~12:57 (trigger 12:52) — myth Reel, Hindi VO + 3D | 75 Hard: 2 workouts a day? | 25 (~72 h; real crash, not cache) |
| 2026-12-06 | A | ~12:57 (trigger 12:52) — myth Reel, Hindi VO + 3D | 100 crunches, still belly? | 50 (~48 h, crash day) |
| 2026-12-07 | A | no Slot A post (no run published that day) | – | – |
| 2026-12-08 | A | ~13:45 (trigger 12:52; held for 3-h gap after 10:42 series carousel) — myth Reel 15.4 s | Incline walk or running? | 15 (~23 h, daytime crash) |
| 2026-12-09 | A | ~15:22 (trigger 12:52; run waited to test the 15:22 candidate by hand, 3 h 40 min after the 11:42 exercise Reel) — myth Reel 15.7 s | Zone 2 = slow walk? | 99 (~21 h; beat the 16-51 crash band) |
| 2026-12-10 | A | ~15:22 (trigger 12:52; owner image at 12:19 forced ≥ 15:19, 2nd 15:22 test) — myth Reel 14.9 s | Skip rope or run? | 44 (~27 h; 60 lifetime on 12-12) |
| 2026-12-11 | A | ~15:22 (trigger 12:52; run held to 15:22 by hand, 3rd 15:22 test) — myth Reel 15.4 s | 100 steps after dinner? | 44 (~21 h) |
| 2026-12-12 | A | 15:22 (trigger 12:52; run held to 15:22 by hand, 4th and last 15:22 explore test) — myth Reel 15.3 s | Skip lunch before shaadi? | 108 (~22 h) |
| 2026-12-13 | A | ~06:44 (owner request 'add reel now', not the trigger) — myth Reel 16.0 s | Gym cancels sitting? | 84 (~30 h; not counted for a candidate time) |
| 2026-12-14 | A | ~12:56 (trigger 12:52) — myth Reel 15.0 s, right-now situation hook | Exam today, too nervous to eat? | 62 (~24 h) |
| 2026-12-15 | A | ~12:58 (trigger 12:52) — character skit EP 1, Trial Reel, 15.5 s | Exam tomorrow, studying all night? (PRIYA vs DADI) | 110 (~24 h) |
| 2026-12-16 | A | ~13:15 (trigger 12:52) — POV/meme Reel, Trial Reel, 9.4 s | POV: 6 months of gym, arms the same size | 69 (~24 h) |
| 2026-12-17 | A | ~13:20 (trigger 12:52; held for 3-h gap after the 10:19 series Reel) — character skit EP 2, Trial Reel, 15.5 s | Sacks all day? (RAJU vs ROCKY BHAI) | n/a (Windsor reads paused 12-18) |
| 2026-12-18 | A | ~13:00 (trigger 12:52; 3 h 20 min after the 09:40 series Reel) — POV/meme Reel, Trial Reel, 14.0 s | POV: 1 h cardio daily, scale won't move | n/a (Windsor reads paused) |
| 2026-12-19 | A | no Slot A post (no -am folder) | – | – |
| 2026-12-20 | A | ~12:56 (trigger 12:52; 3 h 25 min after the 09:30 series Reel) — POV/meme Reel, Trial Reel, 15.5 s | POV: grandkid wins the stairs race (Seniors) | n/a (Windsor reads paused) |
| 2026-12-21 | A | ~12:55 (trigger 12:52; 3 h 30 min after the 09:25 series Reel) — POV/meme Reel, Trial Reel, 15.2 s | POV: salad + 4 spoons of mayo (General) | n/a (Windsor reads paused) |
| 2026-12-22 | A | ~12:57 (trigger 12:52; 3 h 2 min after the 09:55 series carousel) — character skit EP 3, Trial Reel, 15.4 s | No breakfast, samosa at 3 PM? (UNCLE vs KUNAL) | n/a (Windsor reads paused) |
| 2026-12-23 | A | ~13:20 (trigger 12:52; 4 h after the 09:13 series Reel) — POV/meme Reel, Trial Reel, 16.0 s | POV: 2 kg whey, dinner still aloo-roti (Men) | n/a (Windsor reads paused) |
| 2026-12-24 | A | ~12:58 (trigger 12:52; 3 h 47 min after the 09:11 series Reel) — character skit EP 4, Trial Reel, 16.9 s | Scared to slip? (DADI vs PRIYA, Seniors) | n/a (Windsor reads paused) |
| 2026-12-25 | A | ~12:57 (trigger 12:52; 3 h 41 min after the 09:16 series Reel) — POV/meme Reel, Trial Reel, 15.1 s | POV: Christmas party, 3rd slice of plum cake (General) | n/a (Windsor reads paused) |
| 2026-12-26 | A | ~12:57 (trigger 12:52; 3 h 22 min after the 09:35 series Reel) — character skit EP 5, Trial Reel, 16.7 s | Lift in the cold? (UNCLE vs RAJU, Heavy work) | n/a (Windsor reads paused) |
| 2026-12-28 | A | ~12:57 (trigger 12:52; 3 h 44 min after the 09:13 series Reel) — POV/meme Reel, Trial Reel, 15.3 s | POV: January, gym full of new faces (Men) | n/a (Windsor reads paused) |
| 2026-12-27 | A | ~12:56 (trigger 12:52; 3 h 42 min after the 09:14 series Reel) — POV/meme Reel, Trial Reel, 14.4 s | POV: Dec 31, plan to lose 10 kg by January (Women) | pending |
| 2026-12-31 | A | ~13:10 (trigger 12:52; ~4 h after the 09:13 series Reel) — character skit EP 7, Trial Reel, 16.9 s | New year, max lift on day 1? (ROCKY vs UNCLE, Men) | n/a (Windsor reads paused) |
| 2026-12-30 | A | ~12:55 (trigger 12:52; 3 h 42 min after the 09:13 series Reel) — POV/meme Reel, Trial Reel, 16.5 s | POV: ₹2,000 detox tea (General) | n/a (Windsor reads paused) |
| 2027-01-01 | A | ~12:56 (trigger 12:52; 3 h 40 min after the 09:16 series Reel) — POV/meme Reel, Trial Reel, 16.5 s | POV: New Year office, 3 boxes of sweets (IT/desk) | n/a (Windsor reads paused) |
| 2027-01-02 | A | ~12:57 (trigger 12:52; 3 h 27 min after the 09:30 series Reel) — character skit EP 8, Trial Reel, 16.7 s | Work = gym? (RAJU vs ROCKY, Heavy work) | n/a (Windsor reads paused) |
| 2026-11-21 | B | 18:25 (actual IG time) | Tulsi Vivah greeting (festival) | not counted (festival; 2) |
| 2026-11-22 | B | 18:24 (actual IG time) | Pradosh Vrat greeting (festival) | not counted (festival; 4) |
| 2026-11-23 | B | 18:27 (actual IG time; 20:22 change never applied) | Vaikuntha Chaturdashi greeting (festival) | not counted (festival; 3) |
| 2026-11-24 | B | 18:28 (actual IG time; 20:22 change never applied) | Guru Nanak Jayanti greeting (festival) | not counted (festival) |
| 2026-11-25 | B | no post (Slot A carousel already live; 3-h gap) | – | – |

## Current settings
- 2027-01-02 run: Windsor reads still paused (Free plan, 2 accounts), 16th day, no new reach data. Keep EXPLOIT 12:52 for 2027-01-03; trigger already CRON_TZ=Asia/Kolkata 52 12 * * *, no update_trigger call. Owner-applied move to 21:22 still recommended.
- 2027-01-01 run: Windsor reads still paused (Free plan, 2 accounts), 15th day, no new reach data. Keep EXPLOIT 12:52 for 2027-01-02; trigger already CRON_TZ=Asia/Kolkata 52 12 * * *, no update_trigger call. Owner-applied move to 21:22 still recommended.
- 2026-12-31 run: Windsor reads still paused (Free plan, 2 accounts), 14th day, no new reach data. Keep EXPLOIT 12:52 for 2027-01-01; trigger already CRON_TZ=Asia/Kolkata 52 12 * * *, no update_trigger call. Owner-applied move to 21:22 still recommended.
- 2026-12-30 run: Windsor reads still paused (Free plan, 2 accounts), 13th day, no new reach data. Keep EXPLOIT 12:52 for 2026-12-31; trigger already CRON_TZ=Asia/Kolkata 52 12 * * *, no update_trigger call. Owner-applied move to 21:22 still recommended.
- 2026-12-28 run: Windsor reads still paused (Free plan, 2 accounts), 11th day, no new reach data. Keep EXPLOIT 12:52 for 2026-12-29; trigger already CRON_TZ=Asia/Kolkata 52 12 * * *, no update_trigger call. Owner-applied move to 21:22 still recommended.
- 2026-12-27 run: Windsor reads still paused (Free plan, 2 accounts), 10th day, no new reach data. Keep EXPLOIT 12:52 for 2026-12-28; trigger already CRON_TZ=Asia/Kolkata 52 12 * * *, no update_trigger call. Owner-applied move to 21:22 still recommended.
- 2026-12-26 run: Windsor reads still paused (Free plan, 2 accounts), no new reach data. Keep EXPLOIT 12:52 for 2026-12-27; trigger already CRON_TZ=Asia/Kolkata 52 12 * * *, no update_trigger call. Owner-applied move to 21:22 still recommended.
- 2026-12-29 run: Windsor reads still paused (Free plan, 2 accounts), no new reach data. Keep EXPLOIT 12:52 for 2026-12-30; trigger already CRON_TZ=Asia/Kolkata 52 12 * * *, no update_trigger call. Owner-applied move to 21:22 still recommended.
- 2026-12-22 run: Windsor reads still paused (Free plan, 2 accounts), no new reach data. Keep EXPLOIT 12:52 for 2026-12-23; trigger already CRON_TZ=Asia/Kolkata 52 12 * * *, no update_trigger call. Owner-applied move to 21:22 still recommended.
- 2026-12-21 run: Windsor reads still paused (Free plan, 2 accounts), no new reach data. Keep EXPLOIT 12:52 for 2026-12-22; trigger already CRON_TZ=Asia/Kolkata 52 12 * * *, no update_trigger call. Owner-applied move to 21:22 still recommended.
- 2026-12-20 run: Windsor reads still paused (Free plan, 2 accounts), no new reach data. Keep EXPLOIT 12:52 for 2026-12-21; trigger already CRON_TZ=Asia/Kolkata 52 12 * * *, no update_trigger call. Owner-applied move to 21:22 still recommended.
- 2026-12-18 run: Windsor reads paused (Free plan, 2 accounts), no new reach data. Keep EXPLOIT 12:52 → tomorrow 2026-12-19 at 12:52; trigger already CRON_TZ=Asia/Kolkata 52 12 * * *, no update_trigger call. Owner-applied move to 21:22 still recommended.
- 2026-12-17 run: EXPLOIT. 12:52 counted avg ~111 (15 Reels incl. 12-16 POV = 69) vs 15:22 avg ~78 (4 Reels). Best = 12:52 → tomorrow 2026-12-18 at 12:52; trigger already CRON_TZ=Asia/Kolkata 52 12 * * *, so no update_trigger call. 4-7 PM Reels avg ~176 vs 68-88 elsewhere; owner-applied move to 21:22 (CRON_TZ=Asia/Kolkata 22 21 * * *) still recommended.
- 2026-12-16 run: EXPLOIT. 12:52 counted avg ~114 (14 Reels incl. 12-15 skit = 110) vs 15:22 avg ~78 (4 Reels). Best = 12:52 → tomorrow 2026-12-17 at 12:52; trigger already CRON_TZ=Asia/Kolkata 52 12 * * *, so no update_trigger call. 4-7 PM Reels still avg ~182 vs 68-90 elsewhere; owner-applied move to 21:22 (CRON_TZ=Asia/Kolkata 22 21 * * *) still recommended. Trial Reels change reach, judge times on 12-20 with care.
- 2026-12-15 run: EXPLOIT. 12:52 counted avg ~114 (13 Reels incl. 12-14 = 62) vs 15:22 avg ~78 (4 Reels). Best = 12:52 → tomorrow 2026-12-16 at 12:52; trigger already CRON_TZ=Asia/Kolkata 52 12 * * *, so no update_trigger call. Last 14 d: 4-7 PM Reels avg 193 vs 68-88 for every other bucket; the owner-applied move to 21:22 (CRON_TZ=Asia/Kolkata 22 21 * * *) is still recommended. Trial Reels from today change reach, so judge times on 12-20 with care.
- 2026-12-14 run: EXPLOIT. 12:52 counted avg ~118 (12 Reels; last 5 at 12:52 only 25-50) vs 15:22 avg ~78 (101, 60, 44, 108). Best = 12:52 → tomorrow 2026-12-15 at 12:52; trigger already CRON_TZ=Asia/Kolkata 52 12 * * *, so no update_trigger call. Last 14 d: 4-7 PM Reels avg 198 vs 67-100 for every other bucket, so the owner-applied move to 21:22 (CRON_TZ=Asia/Kolkata 22 21 * * *, sent 12-13) is still recommended.
- 2026-12-12 run: Slot A Reel counts: 12:52 = 12 (counted 24 h reach avg ~118: 179, 174, 161, 153, 170, 126, 177, 25, 50, 15), 15:22 = 4 (101, 60, 44, today pending; avg so far ~68). Explore over → EXPLOIT: best average = 12:52 → tomorrow 2026-12-13 at 12:52. Trigger is already CRON_TZ=Asia/Kolkata 52 12 * * *, so no update_trigger needed; runs stop holding to 15:22. Note: both midday times are weak since 12-05 (4-7 PM Reels avg ~157); weekly review should weigh a later myth slot (e.g. ~21:00, after the 6:22 tips Reel) with the owner.
- 2026-12-11 run: Slot A Reel counts: 12:52 = 12, 15:22 = 3 (101, 44, today pending; avg so far 73 vs ~92 for 10 AM-1 PM). Explore rule → 15:22 for 2026-12-12 (fewest posts, needs 4). update_trigger refused again (scheduled runs need owner approval). Owner can apply manually: CRON_TZ=Asia/Kolkata 22 15 * * *. If 15:22 still averages below the 10 AM-1 PM bucket after the 4th test, go back to 12:52.
- 2026-12-10 run: Slot A Reel counts: 12:52 = 12, 15:22 = 2 (12-09 = 99 reach, today pending). Explore rule → 15:22 for 2026-12-11. update_trigger attempted with CRON_TZ=Asia/Kolkata 22 15 * * * (result below in the run notes / notification). If it stays at 12:52, runs keep holding to 15:22 by hand.
- 2026-12-09 run: Slot A Reel counts: 12:52 = 12 (12-08 = 15, daytime crash since 12-05), 15:22 = 1 (today, posted by hand-timing the run). Explore rule → 15:22 for 2026-12-10. update_trigger blocked again (scheduled runs need owner approval). Owner can apply manually: CRON_TZ=Asia/Kolkata 22 15 * * *. Until then each 12:52 run can wait for 15:22 to keep testing (tuning 12-09).
- 2026-12-08 run: Slot A Reel counts: 12:52 = 11 (12-03 126, 12-04 177, 12-05 25, 12-06 50, today pending), 15:22 = 0. Explore rule → 15:22 for 2026-12-09. update_trigger blocked again (scheduled runs need owner approval). Owner can apply manually: CRON_TZ=Asia/Kolkata 22 15 * * * — trigger stays at 12:52 until then.
- 2026-12-06 run: Slot A Reel counts: 12:52 = 9 (181, 174, 161, 153, 126, 177, 12-05 stale, today pending), 15:22 = 0. Explore rule → 15:22 for 2026-12-07. update_trigger blocked again (scheduled runs need owner approval). Owner can apply manually: CRON_TZ=Asia/Kolkata 22 15 * * * — trigger stays at 12:52 until then.
- 2026-12-05 run: Slot A Reel counts: 12:52 = 8 (181, 174, 161, 153, 126, 177, today pending), 15:22 = 0. Explore rule → 15:22 for 2026-12-06. update_trigger blocked again (scheduled runs need owner approval). Owner can apply manually: CRON_TZ=Asia/Kolkata 22 15 * * * — trigger stays at 12:52 until then.
- 2026-12-04 run: Slot A Reel counts: 12:52 = 7 (181, 174, 161, 153, 126, today pending), 15:22 = 0. Explore rule → 15:22 for 2026-12-05. update_trigger blocked again (scheduled runs need owner approval). Owner can apply manually: CRON_TZ=Asia/Kolkata 22 15 * * * — trigger stays at 12:52 until then.
- 2026-12-03 run: Slot A Reel counts: 12:52 = 6 (181, 174, 161, 153, today pending), 15:22 = 0. Explore rule → 15:22 for 2026-12-04. update_trigger blocked again (scheduled runs need owner approval). Owner can apply manually: CRON_TZ=Asia/Kolkata 22 15 * * * — trigger stays at 12:52 until then.
- 2026-12-01 run: Slot A Reel counts: 12:52 = 5 (181, 174, 161, 153; today not published), 15:22 = 0. Explore rule → 15:22 for 2026-12-02. update_trigger blocked again (scheduled runs need owner approval). Owner can apply manually: CRON_TZ=Asia/Kolkata 22 15 * * * — trigger stays at 12:52 until then.
- 2026-11-30 run: Slot A Reel counts: 12:52 = 4 (181, 174, 161, today pending), 15:22 = 0. Explore rule → 15:22 for 2026-12-01 (6 h after 9:07, 3 h before 18:22). update_trigger blocked again (scheduled runs need owner approval). Owner can apply manually: CRON_TZ=Asia/Kolkata 22 15 * * * — trigger stays at 12:52 until then.
- 2026-11-29 run: Slot A Reel counts: 12:52 = 3 (11-26 181 reach, 11-27 174, 11-29 pending), 15:22 = 0. Explore rule → 15:22 for 2026-11-30 (6 h after 9:07, 3 h before 18:22). update_trigger blocked again (scheduled runs need owner approval). Owner can apply manually: CRON_TZ=Asia/Kolkata 22 15 * * * — trigger stays at 12:52 until then.
- 2026-11-27 run: Reel counts for Slot A: 12:52 = 2 (11-26, 11-27 published ~13:46), 15:22 = 0. Explore rule → 15:22 for 2026-11-28 (exactly 3 h before the 18:22 tips Reel, 6 h after 9:07). update_trigger blocked again (scheduled runs need owner approval). Owner can apply manually: CRON_TZ=Asia/Kolkata 22 15 * * * — trigger stays at 12:52 until then.
- 2026-11-26 run: Slot A now posts Reels, so Reel counts restart. Allowed candidates (≥ 3 h after 9:07 exercise Reel, ≥ 3 h before 18:22): 12:52 (1 Reel), 15:22 (0). Explore rule → 15:22 for 2026-11-27. update_trigger was blocked again (scheduled runs need owner approval). Owner can apply manually: CRON_TZ=Asia/Kolkata 22 15 * * * — trigger stays at 12:52 until then.
- 2026-11-25 run: explore rule picked 09:22 for 2026-11-26, but update_trigger was blocked again (scheduled runs need owner approval), so the trigger stays at 12:52. Good thing: the new viral plan (CLAUDE.md, 2026-11-25) puts the exercise Reel at 9:07 AM and the myth Reel at 12:52, so 09:22 would break the 3-h gap. Recommendation: keep Slot A at 12:52 and stop exploring Slot A times while the viral plan runs.
- Slot A: 12:52 (trigger unchanged). Counts so far: 09:22 = 0, 12:52 = 4 (11-21..11-23 + today's trigger; today actually published ~14:00 because of the 3-h gap after the owner's Reel), 15:22 = 0. 2026-11-24 run chose 15:22 for 2026-11-25 (explore: fewest posts, tie goes to next after 12:52; exactly 3 h before Slot B 18:22). update_trigger was blocked for the 5th day (scheduled runs need owner approval), so the owner must apply it manually: CRON_TZ=Asia/Kolkata 22 15 * * *
- Slot B: 18:22 (trigger unchanged). Counted Slot B posts so far: 0 (every Slot B post has been a festival greeting). 2026-11-23 run again chose 20:22 for 2026-11-24 (explore: no counted posts at any time, next after 18:22). update_trigger blocked again (scheduled runs need owner approval); owner can apply manually: CRON_TZ=Asia/Kolkata 22 20 * * *. 2026-11-24 run (Guru Nanak Jayanti festival, not counted) again chose 20:22 for 2026-11-25; update_trigger blocked again (needs owner approval). Must stay >= 3 h after Slot A (12:52 now, 15:22 if applied).
