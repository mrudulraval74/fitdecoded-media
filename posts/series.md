# Animated workout series (weekly, owner-approved 2026-11-24)

Format: 1 carousel = item 1 animated grid MP4 (engine/make_workout_grid.py, 6 moves, muscle maps, sets x reps)
+ 4 still slides (engine/make_post2.py with "page_offset": 1): HOW TO DO IT moves 1-3, HOW TO DO IT moves 4-6, truth, follow.
Example: posts/2026-11-24-workout/ (grid.json + spec.json). Owner OK'd video inside a carousel for this series only (still no Reels).

## Rotation (take the first [ ])
- [x] 2026-11-24 #1 Arms: 6 dumbbell moves (biceps, triceps, forearms) — ARMS
- [x] 2026-11-25 Legs (posted as an original Reel, posts/2026-11-25-reel): squat, static lunge, glute bridge, calf raise, wall sit, donkey kick — LEGS
- [x] 2026-11-26 Chest (Reel with bundle clips, posts/2026-11-26-reel): incline push-up, push-up, wide push-up, DB press, incline DB press, DB fly — CHEST
- [x] 2026-12-01 #4 Back (carousel, grid with 6 bundle clips, posts/2026-12-01-workout): one-arm DB row, band row, reverse-grip row, rear delt row, band seated row, DB Romanian deadlift — BACK
- [x] 2026-12-08 #5 Shoulders (carousel, grid with 6 girl bundle clips, posts/2026-12-08-workout): seated DB press, lateral raise, front raise, Arnold press, rear delt raise, DB shrug — SHOULDERS
- [x] 2026-12-15 #6 Core (carousel, grid with 6 girl bundle clips, posts/2026-12-15-workout): floor crunch, reverse crunch, seated twist, front plank, side plank, glute bridge (no clips for dead bug / mountain climber) — CORE
- [x] 2026-12-22 #7 Home full body (carousel, grid with 6 men bundle clips, posts/2026-12-22-workout): squat, incline push-up, chair dips, leg raise, glute bridge, jumping jack (swapped lunge/plank: no bodyweight lunge clip, plank ran in #6) — HOME
- [x] 2026-12-29 #8 Arms part 2 (carousel, grid with 6 girl bundle clips, posts/2026-12-29-workout): concentration curl, cross-body hammer curl, incline curl, close-grip push-up, lying triceps extension, over-bench wrist curl — ARMS
- [ ] Cycle 2 #9 Legs: 6 different moves from the 2026-11-25 Legs Reel (e.g. goblet squat, reverse lunge, step-up, DB Romanian deadlift, side-lying leg raise, single-leg calf raise) — LEGS
- (then repeat the cycle with 6 different moves per body part)

## Real exercise clips
make_workout_grid.py now supports `"clip"` per move (whitened, auto-cropped into a white panel) + a full-body muscle map (lats, upper back, rear delts, lower back, glutes, hamstrings, chest, shoulders, abs, quads, calves, traps). Clips are cached in engine/clips/ (gitignored).

If `library/videos.json` lists clips (imported from the owner's Google Drive) for this week's moves, prefer them over the drawn figures: put each clip in its card of the grid (extend make_workout_grid.py to composite video frames), keeping the muscle maps, names and cues.
