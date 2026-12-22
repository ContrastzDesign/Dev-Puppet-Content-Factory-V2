# Dev-log Shorts — editing style analysis

Four reference shorts, broken down frame by frame so the style can be copied 1:1.

| # | Video | Channel | Length | Views | Link |
|---|-------|---------|--------|-------|------|
| 1 | They BEGGED me to add this to my game... | Michael Rivera | 26 s | 1.48 M | https://www.youtube.com/shorts/ohTkYnuunXc |
| 2 | My game COPIED Among Us!? | Goofi | 35 s | 5.24 M | https://www.youtube.com/shorts/kGZHvxYwfLM |
| 3 | They told me to NOT launch my Game... | Vedinad | 31 s | 2.28 M | https://www.youtube.com/shorts/QehSvrRwvPY |
| 4 | My Game Launch is COOKED | Vedinad | 48 s | 3.62 M | https://www.youtube.com/shorts/x4_RVFb7EPM |

**How this was made:** each video was downloaded, sampled at 4 frames per second into contact sheets, run through cut detection, and matched against the word-timed captions. Screenshots are in `screenshots/` (key frames) and `screenshots/contact-sheets/` (every quarter second, 8 frames per row = 2 s per row).

**Limit on the audio section:** I cannot listen to audio. Everything about sound comes from measuring the waveform (loudness, silences, low and high frequency hits, and where they land against cuts and words). Where I name a specific sound effect, it is an inference from the shape of the sound plus what is on screen at that moment — check those by ear. The one confirmed music fact: Vedinad's description credits **F-Zero – Big Blue (SNES)**.

---

## 1. The shared formula (all four do this)

These four videos are the same video with different skins. The skeleton:

1. **0–2.5 s — A comment card is the hook.** A fake YouTube comment flies in and types itself out while the creator reads it in a funny voice. It is always an accusation, a demand or a warning aimed at the creator ("PLEASEEEE add parrying!", "your game COPIED Among Us!!", "do NOT release your game today! it's a big mistake....").
2. **2.5–4 s — The creator reacts in 2–4 words.** "Okay, okay. I know." / "Chat, that's true." / "Uh… what? I'm in big trouble." / "Wait, why?"
3. **4–10 s — One-sentence game pitch over the best gameplay.** Always "it's kind of like [famous game] but [twist]": "Among Us on a farm", "Vampire Survivors on steroids", "Vampire Survivors but in 3D, on crack".
4. **~10 s — The turn.** A hard cut to a black card: "BUT IT GETS WORSE" / "BUT WE HAVE A BIG PROBLEM…" / "BUT HERE'S THE PROBLEM..". Video 1 does the same job with "Hmm. It's kind of boring though."
5. **10–25 s — Escalation in rounds.** Each round is: new problem → proof on screen (comments, covers, a timeline, a Steam page) → short reaction. Videos 2 and 4 repeat the black "gets worse" card for each round.
6. **Last 5–8 s — Reversal and payoff.** A fake-out or defiant choice ("…is what I would say if I was a little b—. I don't care. Boom."; "But I'm stupid. I'm not delaying anything."; "Chill, it's a joke.").
7. **Last 2–3 s — Call to action that is also a joke**, then either a loop back to the first frame (video 1) or a 0.1 s end card (video 4).

### Numbers that define the pace

| | 1 Rivera | 2 Goofi | 3 Vedinad (launch) | 4 Vedinad (cooked) |
|---|---|---|---|---|
| Length | 26 s | 35 s | 31 s | 48 s |
| Distinct shots | ~24 | ~22 | ~20 | ~30 |
| Average shot | 1.1 s | 1.6 s | 1.5 s | 1.6 s |
| Longest hold | 3.3 s (hook comment) | 3.4 s (the rival game's gameplay) | 3.7 s (knight sits down, the fake-out) | 3.7 s (walking, "if I'm smart…") |
| Shortest shot | 0.1 s (glitch) | 0.3 s | 0.25 s ("BOOM!") | 0.1 s (end card) |
| Words spoken | ~75 | ~105 | ~95 | ~150 |
| Speech rate | ~2.9 words/s | ~3.0 words/s | ~3.1 words/s | ~3.1 words/s |
| Words per caption | 1–3 | 1–3 | 1–3 | 1–3 |
| Frame rate | 24 | 30 | 30 | 30 |

Rules that fall out of the numbers:

- **A new picture every 1–1.6 s, and never a still frame.** Even inside a 3 s shot something moves: the comment types, a card zooms, the camera pushes in, a cover slides.
- **Cuts land on the first word of a new clause**, not on a beat. The voiceover drives the edit.
- **~3 words per second with the breaths cut out.** There are almost no gaps between sentences. The only pauses are deliberate (see "silence" below).
- **Every noun gets its own picture.** Say "Goat Simulator" → show Goat Simulator. Say "Silksong" → show the Silksong cover. Say "4 million" → the number is on screen. Nothing is described without being shown.
- **Long holds are reserved for the joke's setup** (the pause before the reversal). Everything else is fast.

### Footage types they cut between

| Type | What it is | Used for |
|---|---|---|
| Comment card on flat background | Fake (or real) YouTube comment, white card, on a bright blue patterned background | Hook, proof that "everyone is saying it", outro |
| Hero gameplay | Best-looking, busiest gameplay, cropped to 9:16 with the character centred | Game pitch, filler under narration |
| Character as talking head | The game's own character standing still facing camera, close up | Every "reaction" line — it replaces a face cam |
| Black card | Plain black, white text, 2–4 words, built one word at a time | The turn ("but it gets worse") |
| Explainer graphic | Covers, timelines, lists animated on the same blue background | Making an abstract problem visible |
| Screen recording | Steam page, Steamworks release button, Blender, code, a search bar | Proof it is real; "nerd stuff" in under 1 s |
| Other people's footage / memes | A competing game's footage, a famous UI, a known meme clip | Punchlines (see section 3) |

---

## 2. Visual style, video by video

### Video 1 — Michael Rivera (first-person Cuphead remake)

Screenshots: `1-rivera_01` … `1-rivera_07`

- **Background for cards:** bright blue two-tone checkerboard with white manga speed lines radiating from the centre at the start. A white star-burst flash opens the video and the comment card whips in from the left with motion blur.
- **Comment card:** white rounded rectangle, soft drop shadow, tilted about 8°, avatar + `@ParryPete67 · 9h ago`, like / dislike / REPLY row. The text types itself letter by letter ("PLE… PLEASE… PLEASEEEEEEEEEE add parrying!") with a visible text cursor while the camera slowly pans right to follow the typing.
- **Captions:** heavy rounded geometric sans, ALL CAPS, white with a thick dark outline and a soft drop shadow. **One keyword per caption is coloured** — green (CUPHEAD, JUICE, SOMETHING), pink (PARRY, PINK, PERFECT), yellow (KNOW, NERD, BLENDER, KIND OF), cyan (FIX THAT, MAKE), red (BORING, COULD USE, OKAY). The colour often matches the thing (PINK is pink).
- **Caption position:** upper third, about 25% down from the top — above the action, never over the character.
- **"Aside" captions:** mumbled lines ("okay", "ok…") appear in lowercase in a softer, smaller font before snapping to the caps version. Thinking noises are stretched: "HMMMM", "HMMMMM".
- **Signature element:** a cartoon gloved hand (first-person viewmodel) sits in the bottom-right corner of nearly every gameplay shot. It makes every shot instantly recognisable as his game.
- **Build-in-steps structure:** grey test room with a checker floor → pink cube appears with a sparkle burst → 0.6 s of scrolling code → glitch transition → it works → Blender timelapse (5 jump cuts in 1.7 s) → model in game → particles → too many particles. Each step is under 2.5 s.
- **Transitions:** hard cuts everywhere, except a white flash at the start, one motion-blur whip (2.3 s), and one digital glitch / datamosh (8.0 s) to mean "code happened".
- **Ending:** "And it's all thanks to—" cuts back to the comment card on the blue checkerboard, so the short loops straight into its own opening.

Shot list:

| Time | Picture | Caption |
|---|---|---|
| 0.0–2.2 | Star flash, comment whips in and types, speed lines | — (comment is read aloud) |
| 2.2–3.4 | Whip blur, comment shrinks and tilts, speed lines gone | okay → OKAY / I KNOW |
| 3.4–4.9 | Gameplay: potato boss spitting, pink parry object flies at camera | CUPHEAD WITH / NO PARRY |
| 4.9–6.0 | Black screen, red "YOU DIED" | YIKES / LET'S FIX THAT |
| 6.0–7.4 | Empty test room; pink cube pops in with sparkles | LET'S ADD A / PINK CUBE / DO SOME |
| 7.4–8.0 | Extreme close-up of scrolling code, tilted | NERD STUFF |
| 8.0–8.2 | Glitch transition | — |
| 8.2–9.8 | Gameplay: parrying the cube | WE CAN PARRY / BABY |
| 9.8–11.4 | Camera looks up at sky, nothing happening | HMMMM / IT'S KIND OF / BORING THOUGH |
| 11.5–13.2 | Blender timelapse, 5 jump cuts | LET'S HOP / INTO BLENDER / AND MAKE / SOMETHING |
| 13.2–15.5 | Pink ghost in the test room, parried with a flash | NICE / IT NEEDS SOME / JUICE THOUGH |
| 15.5–17.0 | Night forest level, big spiky burst on parry | LET'S ADD SOME / PARTICLES |
| 17.0–18.2 | Same, calmer | HMMMMM / IT COULD USE / MORE JUICE |
| 18.2–20.3 | Giant blast launches the player into the sky, screen goes dark | ok… / OKAY / TOO MUCH JUICE |
| 20.3–23.9 | Montage: several ghosts, repeated parries, 4 quick shots | none (gameplay sound only) |
| 23.9–25.4 | Final polished parry | THERE WE GO / PERFECT / AND IT'S ALL |
| 25.4–26.0 | Blue checkerboard, comment card slides in | THANKS TO (loops) |

### Video 2 — Goofi (Hide and Sheep)

Screenshots: `2-goofi_01` … `2-goofi_11`

- **No flat background** — the comment card pops directly over gameplay, with a white cartoon smoke-puff burst behind it. The card has a hard black outline, a verified tick, and the camera pans across it while it types.
- **Captions:** comic-book lettering (hand-drawn comic style caps), white with a black outline, no coloured keywords. **Position: lower-middle, about 70% down.** Each caption pops in small and scales up to full size over 2–3 frames.
- **Talking head:** a close-up of the game's sheep staring at the camera. Returned to five times (1.8 s, 5.9 s, 16.7 s, 22.9 s) for every "Chat…" reaction line.
- **Logo sting:** the game logo "HIDE & SHEEP" fades over gameplay for 1.2 s exactly when the name is said.
- **Black card:** "BUT IT GETS **WORSE**" — white italic bold sans, built one word at a time, with WORSE larger and red. Different font from the captions on purpose; it reads as a title card.
- **Comment pile-up (13.7–16.7 s):** real dark-mode YouTube comments slide in one at a time, then faster, tilted at different angles, until they cover the whole screen. All say the same thing ("Crazy cattle 3d").
- **Search bar insert (17.4 s):** a dark search box typing "crazy cattle 3d" with autocomplete suggestions.
- **Transitions:** hard cuts, one white flash into the Goat Simulator clip, a fade-up on the IMPOSTOR card.

Shot list:

| Time | Picture | Caption |
|---|---|---|
| 0.0–1.8 | Comment pops over gameplay with smoke puff, types, camera pans | — |
| 1.8–2.7 | Sheep close-up | CHAT / IT'S TRUE |
| 2.7–4.0 | Gameplay + game logo | SO MY GAME / HIDE AND SHEEP / IS KINDA LIKE |
| 4.0–5.9 | Slap meme (see section 3) | SLAPPING / AMONG US / ON A FARM |
| 5.9–6.8 | Sheep close-up | BUT THEN / TOLD ME |
| 6.8–8.3 | Sheep ragdolling off a cliff, 2 shots | MY RAGDOLLS / WERE COPIED FROM |
| 8.3–9.3 | Goat Simulator footage (white flash in) | GOAT SIMULATOR |
| 9.3–10.3 | Black card | BUT IT GETS WORSE |
| 10.3–13.7 | Sheep sprinting through the map, 2 shots | COS WHEN I WAS / ADDING THE / SPEED ABILITY / THIS HAPPENED |
| 13.7–16.7 | Comment pile-up over gameplay | — (comments are read in a second voice) |
| 16.7–17.4 | Sheep close-up | HOLD UP / WHERE ARE |
| 17.4–18.1 | Search bar typing | YOU GUYS / GETTING THESE |
| 18.1–18.6 | Rival game's title screen | GAMES FROM? |
| 18.6–22.0 | Rival game's gameplay (longest hold) | THIS IS / LOW-KEY / PRETTY FUN |
| 22.0–22.9 | Explosion, "you are dead" | WHOOPS… |
| 22.9–24.8 | Sheep close-up | OK CHAT / MY GAME / IS DIFFERENT |
| 24.8–26.4 | IMPOSTOR reveal card | EVERY PLAYER / IS AN / IMPOSTER |
| 26.4–32.7 | Gameplay, 4 shots, following sheep from behind | AND HAS TO / BLEND IN / WITH THE / AI SHEEP / THEN / YOU FIGURE OUT … |
| 32.7–34.4 | Winner podium + Victory Royale banner | YOU GET YOUR / VICTORY ROYALE |
| 34.4–35.3 | Right-click menu deletes the banner | CHILL, / IT'S A JOKE |

### Videos 3 and 4 — Vedinad (Megabonk)

Screenshots: `3-vedinad-launch_01` … `_10`, `4-vedinad-cooked_01` … `_13`

Both use an identical template, so treat them as one style.

- **Background for cards and graphics:** flat sky-blue with a faint lighter grid, plus a couple of white cartoon wind streaks at the very start.
- **Comment card:** white rectangle, **thick black border and a hard black offset shadow** (sticker look), slight tilt. Avatar, username, bold comment text, REPLY · 7 replies · like · dislike · heart row. It types in line by line; when the second line starts the camera **punches in** to about 2× so the text fills the width; then it shrinks back and tilts while the reaction caption appears under it.
- **Context label (the signature element):** a small line of text pinned at the top (~12% down) that stays for a whole section and says what the section is about, in lowercase casual voice:
  - "They tried to warn me…" / "I messed up i think…"
  - "My Roguelike game Megabonk!" / "My game megabonk is launching next week!"
  - "What do i do?" / "Cooked by Silksong release.."
  - "Do i delay my game?" / "Sandwhiched between Borderlands 4 and Dying Light" / "Should i delay Megabonk?"
  - "Megabonk is releasing right now!" / "Get it on Steam <3" / "Wishlist Megabonk :D"

  It is either white text or black text on a white rounded box. It means someone who joins mid-video or watches muted still knows the story.
- **Captions:** bold grotesque sans (Roboto Bold style), ALL CAPS, white, thin black outline + soft shadow. **Position: about 68% down.** Pop-in: appears tiny and scales to full in 2–3 frames. Coloured keywords are rare and consistent: **red** for danger words (TROUBLE!), **yellow** for the game's name and the price.
- **Emphasis by size:** the punchline word is 2–3× bigger than normal captions: "3D", "BOOM!", "BUT", "I'M", "STUPID", "CHAT..", "4 000 000".
- **Health-bar underline:** a small red bar sits under the character in most character shots (it is the in-game health bar, kept in frame on purpose) — it doubles as an underline under the caption.
- **Talking head:** the playable character (armoured knight in 3, skeleton with sunglasses in 4) standing front-on in a calm part of the map. Used for every first-person line: "I'm in big trouble", "Chat.. I'm cooked", "So what do we do?", "This is such a bad idea".
- **Black cards:** white bold caps, one or two words at a time, each popping in: "BUT / WE HAVE A / BIG / PROBLEM…", "BUT IT / GETS / WORSE…". Video 4 uses the same card three times (11.6 s, 17.9 s, 22.5 s) as a running gag.
- **Explainer graphics on the blue background:**
  - *Cover stack (video 3, 14.9–18.1 s):* the game's cover pops in alone, then competitor covers (Borderlands 4, Silksong, Dying Light, Hades II) scroll down past it in a column.
  - *Release timeline (video 4, 14.4–27.0 s):* a black horizontal line with tick marks and dates ("Sep 4", "Sep 18"). The game's cover sits on a tick. A competitor's cover **slams in from the left and physically knocks it** to a later date (it spins away). Later two covers sandwich it; then one cover **grows and slides on top of it, crushing it off screen**.
  - *Wishlist list (video 4, 28.6–32.8 s):* screen recording of Steam's Top Wishlists, "4 000 000" in huge type, then a very fast scroll down the list that stops on the game's own row with "80K…".
- **3D tilt transition:** the whole frame tilts back in perspective and falls away to reveal the next shot ("OKAY… FINE", "DELAY MY GAME"). Used once per video.
- **Screen recordings as punchlines:** the Steamworks "Release Now" button with the cursor clicking it ("I DON'T CARE! BOOM!"); the store page zooming out and blurring behind a yellow "$8.50"; the "Add to your wishlist" button.
- **End card (video 4, last 0.1 s):** the thumbnail — illustrated knight, two fake comments from "Dying Light: RIP bro…" and "Borderlands 4: you're cooked", yellow "WHAT..". A one-frame-ish flash that rewards pausing.

Shot list, video 3:

| Time | Picture | Label / Caption |
|---|---|---|
| 0.0–2.2 | Comment types on blue grid, punch-in on line 2 | "They tried to warn me…" |
| 2.2–3.0 | Comment shrinks and tilts | UUH… / WHAT? |
| 3.0–4.5 | Knight running in gameplay | I'M IN / BIG **TROUBLE!** |
| 4.5–5.2 | Knight front-on, close | I WAS GONNA / RELEASE MY / GAME TODAY… |
| 5.2–8.7 | Desert horde gameplay | **MEGABONK** / WHICH IS A / ROGUELIKE / WITH TONS OF / CRAZY BUILDS / AND UPGRADES |
| 8.7–10.8 | Second gameplay clip, punch-in at 9.8 | KINDA LIKE / VAMPIRE SURVIVORS / ON STEROIDS |
| 10.8–12.2 | Black card | BUT / WE HAVE A / BIG / PROBLEM… |
| 12.2–14.9 | Real comments piling up on blue | "What do i do?" — EVERYONE / HAS BEEN WARNING ME / NOT TO RELEASE / MY GAME TODAY |
| 14.9–18.1 | Cover stack | BECAUSE / MY GAME / LAUNCHES / IN THE / MIDDLE OF / OTHER / MASSIVE / GAMES |
| 18.1–19.8 | Knight in gameplay, tilt transition | "Do i delay my game?" — BASICALLY / I HAVE TO / DELAY MY GAME |
| 19.8–23.5 | Knight sits down. Half a second of silence. Punch-in at 23.0 | IS WHAT / I WOULD SAY / IF I WAS / A LITTLE / B- |
| 23.5–24.3 | Release button, cursor clicks | I DON'T / CARE! |
| 24.3–24.5 | — | **BOOM!** |
| 24.5–28.0 | Gameplay montage, 3 shots | "Megabonk is releasing right now!" — MEGABONK IS / OUT / RIGHT NOW / GO GET IT / ON STEAM! / SPECIAL PRICE / FOR YOU |
| 28.0–31.0 | Store page zooms out, blurs | "Get it on Steam <3" — MY FRIEND / ONLY / **$8.50** |

Shot list, video 4:

| Time | Picture | Label / Caption |
|---|---|---|
| 0.0–2.5 | Comment types on blue grid, punch-in, shrink | "I messed up i think…" — WAIT / WHY..? |
| 2.5–4.1 | Skeleton on skateboard, cut to close-up | OKAY SO / APPARENTLY / I'M IN **TROUBLE!** |
| 4.1–8.7 | Gameplay, 3 shots | MY GAME **MEGABONK** / IS RELEASING / NEXT WEEK / IT'S KIND OF / VAMPIRE SURVIVORS |
| 8.7–11.6 | Gameplay, 2 shots | BUT IN / **3D** / ON CRACK / WITH SOME / RISK OF RAIN 2 / SPRINKLED IN |
| 11.6–12.4 | Black card | BUT HERE'S / THE PROBLEM.. |
| 12.4–14.4 | Gameplay, everything on fire | I HAD TO DELAY / MY GAME BY / 2 WEEKS |
| 14.4–17.3 | Timeline: Silksong knocks the cover to a later date | "Cooked by Silksong release.." — BECAUSE / SILKSONG / SUDDENLY ANNOUNCED / THEY LAUNCH / THE SAME / DAY AS ME |
| 17.3–17.9 | Tilt-away transition | OKAY / FINE |
| 17.9–18.9 | Black card | BUT IT / GETS / WORSE… |
| 18.9–22.5 | Timeline: sandwiched between two covers | "Sandwhiched between…" — APPARENTLY / I MOVED / MY RELEASE / BETWEEN / BORDERLANDS 4 / AND / DYING LIGHT |
| 22.5–23.7 | Black card | BUT IT / GETS / WORSE… |
| 23.7–27.0 | Timeline: cover grows and crushes the game's cover | SUDDENLY / DYING LIGHTS / MOVED / THEIR DATE / ON TOP OF / MINE… |
| 27.0–28.5 | Skeleton face close-up | **CHAT..** / I'M / COOKED |
| 28.5–32.8 | Steam top wishlists, fast scroll | THEY HAVE A / COMBINED / WISHLIST COUNT / OF LIKE / **4 000 000** / I HAVE / 80K… |
| 32.8–37.1 | Skeleton front-on, then walking | "Should i delay Megabonk?" — SO WHAT / DO WE DO? / IF IMMA / BE SMART / I'LL JUST / DELAY / MY LAUNCH / BY A FEW / WEEKS… |
| 37.1–37.8 | Close-up, silence just before | **BUT** / **I'M** / **STUPID** |
| 37.8–39.1 | Skeleton smashes through crates | I'M NOT / DELAYING / ANYTHING! |
| 39.1–44.1 | Music-drop montage: 5 shots of the wildest gameplay, **no captions** | "Wishlist Megabonk :D" |
| 44.1–45.5 | Skeleton front-on | THIS IS / SUCH A / BAD IDEA |
| 45.5–47.4 | Store page, wishlist button, cursor moves | WISHLIST MEGABONK / ON STEAM / TO HELP ME OUT! :) |
| 47.4–47.5 | End card (thumbnail art) | RIP bro… / you're cooked / WHAT.. |

---

## 3. The memes — what they are and why each one works

The rule across all four: **a meme is never decoration. It replaces a sentence.** Each is on screen for 1–2 seconds, lands exactly on the word it illustrates, and is something a gaming audience recognises in under half a second. They are dense in video 2, light in video 1, and almost absent in videos 3–4 (which use real screenshots as the joke instead).

### Video 1

| Time | Meme | What is on screen | The joke it carries |
|---|---|---|---|
| 0.0 | The demanding commenter | `@ParryPete67` with a Luigi-style avatar typing "PLEASEEEEEEEEEE add parrying!" | The username is a pun on the request. Fake, written for the video, and it makes the audience the reason the video exists. |
| 4.9 | **"YOU DIED"** | Black screen, thin red serif text — the Dark Souls death screen | Said over "Yikes." Signals "this is a failure" with no explanation needed. |
| 7.4 | **"Nerd stuff"** | 0.6 s of code scrolling past in extreme close-up | The standing dev-log joke: skip the programming, admit you are skipping it. |
| 13–20 | **"Juice"** | Escalating particle bursts until the player is blown into the sky | "Juice" is game-dev slang for satisfying feedback. The gag is the rule of three: needs juice → more juice → "too much juice". |
| 8.7 | "…baby" | Caption "BABY" alone | Verbal tic as a caption; sells the personality. |

### Video 2

| Time | Meme | What is on screen | The joke it carries |
|---|---|---|---|
| 0.0 | Among Us commenter | `@AmongUsEnjoyer69` with a red crewmate avatar and a verified tick | The accuser is obviously biased. "69" usernames are the house style for fake comments (video 3 uses `@someone69`). |
| 1.8 | **"Chat"** | Sheep staring at camera, caption "CHAT" | Streamer speech — talking to the viewer as if they are a live chat. Used in videos 2 and 4 ("Chat.. I'm cooked"). |
| 4.0–5.9 | **The awards-show slap** | The well-known clip of a slap on an awards stage, with a farm photo pasted over one person's head and a red Among Us crewmate over the other's | Format: "X slapping Y" = X combined with Y, violently. Caption reads "SLAPPING / AMONG US / ON A FARM". The pasted heads are deliberately crude. |
| 8.3 | Goat Simulator | Real footage of the goat ragdolling down a road | Shows the thing he is accused of copying, so the viewer can judge. |
| 9.3 | **"But it gets worse"** | Black card, red WORSE | Standard escalation card across this whole genre. |
| 13.7 | **Comment avalanche** | Dozens of real comments saying "Crazy cattle 3d" filling the screen | "Everyone is saying it" shown literally. A second voice reads one aloud. |
| 17.4 | Search-bar typing | Typing the unknown game's name | "I had to look it up" — the creator is as confused as the viewer. |
| 18.6–22.0 | **Getting distracted by the rival game** | He plays the game he supposedly copied: "This is looking pretty fun" | Longest shot in the video. Anti-climax humour: he forgets his own video. |
| 22.0 | The rival game's own death screen | Crazy Cattle 3D's in-game explosion and red "you are dead" text, continuing the gameplay shot (not a separate stock meme) | "Whoops." Sudden death as a full stop. |
| 24.8 | **Among Us role reveal** | Black screen, red "IMPOSTOR" in the Among Us reveal style, sheep in the middle, red glow, small print "(no fkn surprises there…)" | He is defending himself against copying Among Us by using Among Us's own screen. The small print is a second joke for people who pause. |
| 32.7 | **"#1 Victory Royale"** | Fortnite's win banner over the game's podium | "And, you guessed it, you get your Victory Royale" — admits to "copying" a third game. |
| 34.4 | **Right-click → Delete** | The Paint 3D right-click menu (Make sticker / Magic select / Make 3D) opens on the banner; the cursor clicks Delete and it vanishes | "Chill, it's a joke." Breaks the fourth wall by showing the edit itself. |

### Videos 3 and 4

| Time | Meme | What is on screen | The joke it carries |
|---|---|---|---|
| v3 0.0 / v4 0.0 | Warning commenter | `@someone69` / `calcium` (a skeleton avatar — the character is a skeleton) | Fake comment as hook. Lowercase text with a shouted "NOT" and trailing dots. |
| v3 9.6 / v4 9.5 | **"On steroids" / "on crack"** | Busiest gameplay clip | Standard pitch format: "[known game] on [substance]". |
| v3 19.8–23.5 | **The censored fake-out** | Knight sits down sadly; "…is what I would say if I was a little b—" cut off mid-word, caption "B-" | Subverts the sensible conclusion. The cut happens on the consonant. |
| v3 23.5 | **Pressing the real button** | Actual Steamworks "Release Now" button being clicked | Proof it is not a bit. The "BOOM!" caption is the biggest text in the video. |
| v3 26.8 | **"Special price for you, my friend"** | Store page, "$8.50" | Street-vendor voice meme used as the call to action. |
| v4 14.4–27.0 | **Covers as characters** | Competitor covers knock, sandwich and crush the game's cover on a timeline | The big games bully the small one. No stock meme needed — the animation is the meme. |
| v4 27.0 | **"Chat.. I'm cooked"** | Skeleton in sunglasses, dead-pan close-up | "Cooked" = doomed. The character already being a skeleton is the visual pun. |
| v4 31.8 | **4 000 000 vs 80K** | Huge number, then a long fast scroll down to a tiny row | Scale shown by how long the scroll takes. |
| v4 37.1 | **"But I'm stupid"** | Silence, then three giant words | Self-deprecation as the hero moment, straight into the music drop. |
| v4 47.4 | **Brands as commenters** | End card: "Dying Light ✓: RIP bro…", "Borderlands 4 ✓: you're cooked" | The competitors personified as trash-talking YouTube commenters. |

### Meme rules to copy

1. **Open with a fake comment whose username is part of the joke.**
2. **Use the audience's shared library:** famous game UI screens (death screen, role reveal, win banner), not random internet images. Each is recognisable from the typography alone.
3. **One beat per meme, 0.8–2 s, then gone.** Never explained.
4. **Crude on purpose.** Pasted heads, a visible right-click menu, low-res explosions. Polish goes into the pacing, not the meme.
5. **Self-deprecating, never punching at the viewer.** The creator is always the one who is "cooked", "stupid", or caught copying.
6. **Hide a second joke in small print** for people who pause.
7. **Talk to "Chat".**

---

## 4. Sound

Measured, not heard — see the note at the top.

### Mix levels

| | 1 Rivera | 2 Goofi | 3 Vedinad | 4 Vedinad |
|---|---|---|---|---|
| Overall loudness | −17.2 LUFS | −14.1 LUFS | −19.8 LUFS | −20.6 LUFS |
| Loudness range | 5.4 LU | 5.5 LU | 3.4 LU | 3.3 LU |
| Peak | +0.8 dB (clipping) | 0.0 dB | −4.2 dB | −5.2 dB |
| Level between words (the bed) | about 12–18 dB under the voice | about 18–22 dB under | about 16–18 dB under | about 15–17 dB under |

- **Voice is always the loudest thing and is heavily compressed** — the range is only 3–5 LU, so every word is the same volume.
- **There is a continuous bed under the voice in all four** (music and/or game audio). The gap between words never drops to silence except where it is done on purpose.
- Goofi mixes hottest and has the most going on in the high frequencies (about 70 sharp high-frequency hits in 35 s — roughly two per second). Vedinad is the cleanest: about 25–35 in the whole video.

### Voice

- Written to be read at ~3 words/s, then edited tight so there is no air between sentences.
- Sentences are 3–8 words. Most start with a connector: "So,", "But then", "But it gets worse", "Okay, fine.", "Apparently,", "Basically,", "Suddenly,".
- A **second voice** reads the comments (video 2's captions mark a speaker change at 13.8 s; the hook comments are read in a put-on voice).
- Non-word noises are kept and captioned: "Hmm", "Uh… what?", "Whoops", "Bam", "Boom".

### Deliberate silence (the most reusable trick)

The bed drops out completely just before a punchline:

| Video | Silence | What comes next |
|---|---|---|
| 3 | 11.06–11.18 s | "…BIG PROBLEM" on the black card |
| 3 | 20.32–20.78 s | "…is what I would say if I was a little b—" (the fake-out) |
| 4 | around 22–23.5 s | Second "BUT IT GETS WORSE…" |
| 4 | around 28.2 s | "They have a combined wishlist count of…" |
| 4 | 36.80–37.08 s | "BUT I'M STUPID" → music drop |
| 1 | ~9.8–10.9 s (high frequencies vanish, level dips) | "Hmm. It's kind of boring though." |
| 1 | ~18.6 s | "Okay, okay. Too much juice." |

Pattern: **music/bed out → 0.3–0.5 s of nothing → punchline word → everything back in.**

### Music

- **Videos 3 and 4:** F-Zero "Big Blue" (SNES), per the description. In video 4 it sits low for 37 seconds, cuts to silence, then comes in at full volume at 37.9 s for the caption-free gameplay montage — the low end jumps by roughly 10 dB and stays there until 44 s, then ducks back under the final lines. That is the only place in any of the four where music is louder than a bed.
- **Video 3:** the heaviest low-frequency hits in the video cluster at 11.8–15.2 s — nine strong low hits in 3.4 s, 10 dB louder than anywhere else — exactly under the "BIG PROBLEM" card and the comment pile-up. Most likely a bass drop or drum fill in the track timed to that section, or an impact sound on each comment landing.
- **Videos 1 and 2:** a bed is present throughout but I cannot identify it. Video 1 opens with a strong tonal sound sliding down in pitch over the first 1.5 s (loudest moment in the video, −6.8 dB) — consistent with a cartoon riser/slide or musical sting on the comment fly-in.

### Sound effects — where they land

What the measurements show is *where* a sharp sound sits. The middle column is fact; the right column is my best guess at the sound.

**Video 1 (Rivera)** — a sound on nearly every visual event, about one per second.

| Time | On screen | Likely sound |
|---|---|---|
| 0.0–1.5 | Star flash, comment whips in | Big cartoon whoosh / sting, falling pitch |
| 1.5–2.9 | Comment typing | Keyboard clicks (three separate sharp hits at 1.56, 2.44, 2.86) |
| 3.8–4.9 | Boss gameplay, parry object hits the camera | Game sound: shots, impact |
| 4.86 | Cut to YOU DIED | Low thud / death sound |
| 5.1–5.7 | "Let's fix that" | Three bright ticks, one per word-caption |
| 6.58 | Pink cube appears | Low "pop/boom" + sparkle shimmer (bright hit at 6.82) |
| 7.16–7.96 | Code close-up | Fast typing clatter |
| 7.98 | Glitch transition | Glitch / digital hit with a low thump |
| 12.5 | Blender timelapse | Bright swish at the start of the timelapse |
| 13.5–14.6 | Ghost parried | Parry impact + chime |
| 15.8–16.0 | Particle burst | Burst / shatter (two bright hits) |
| 18.2–18.4 | Giant blast | Explosion: bright crack + low boom |
| 19.0–20.4 | Flying into the sky | Low rumble, repeated |
| 20.3–24.0 | Montage | One bright hit per parry at about 1 s intervals (21.26, 22.26, 23.20, 23.98) — the game's own parry sound, on a steady rhythm |
| 25.5–25.7 | Outro comment slides in | Whoosh + low thud |

**Video 2 (Goofi)** — densest sound design; almost every caption pop has a bright tick, and every cut has a hit.

| Time | On screen | Likely sound |
|---|---|---|
| 0.12 | Comment pops with smoke puff | Pop / poof |
| 0.36–1.62 | Typing | Keyboard clicks, 5 hits |
| 2.22 | Cut to gameplay + logo | Loud bright hit — whoosh or shimmer on the logo |
| 4.4 & 5.1 | Slap meme | Slap crack (bright, 4.40) then low impact (5.10) |
| 8.18–8.34 | White flash into Goat Simulator | Whoosh + low impact |
| 9.3–10.0 | "BUT IT GETS WORSE" builds | One hit per word (9.32, 9.56, 9.98) and a low boom on WORSE (9.74) |
| 10.4–10.7 | Speed ability | Dash whooshes |
| 12.16 | "This happened" | Loud bright hit — record-scratch-style stop or sting |
| 12.6–14.7 | Comments start stacking | Pop per comment (12.6, 12.74, 13.1, 13.5, 13.72, 13.96, 14.68), speeding up |
| 17.4–18.5 | Search bar typing | Key clicks |
| 20.32 | Rival gameplay | Loud bright hit — in-game sound |
| 23.30–23.36 | Explosion / "you are dead" (picture at 22.0; the sound peaks slightly later) | Explosion, loudest low + high hit in this stretch |
| 24.78 | IMPOSTOR card | Deep low hit — the Among Us reveal sting |
| 25.64 | Red glow reaches full | Bright stab |
| 28–33 | Gameplay | Steady ticks on caption pops |
| 33.88 | Victory Royale banner | Biggest low hit of the video (−17 dB) — victory sting |
| 34.78 & 34.94 | Right-click, then Delete | Two mouse clicks |

**Video 3 (Vedinad, launch)** — sparse; sounds are saved for structure.

| Time | On screen | Likely sound |
|---|---|---|
| 0.20 | Comment card flies in | Whoosh / pop |
| 1.0–1.6 | Second line types, punch-in | Soft ticks |
| 3.18 | Cut to gameplay ("I'm in") | Low hit on the cut |
| 3.68 | "TROUBLE!" turns red | Low impact on the keyword |
| 4.6–5.4 | Knight close-up → MEGABONK | Ticks on captions; low hit at 5.12 on the game's name |
| 9.6–9.7 | "ON STEROIDS", punch-in | Impact |
| 11.06–11.18 | — | **Silence** |
| 11.8–15.2 | PROBLEM card → comment pile-up → first covers | Run of heavy low hits (see Music) |
| 17.7–19.1 | Covers finish, tilt transition | Whoosh on the tilt |
| 20.06 → 20.32–20.78 | Knight sits | Low thud as he sits, then **silence** |
| 23.10 | Punch-in on "B-" | Low hit + abrupt cut |
| 24.38 | "BOOM!" | Low boom |
| 26.5–27.2 | "Go get it on Steam" | Bright ticks |
| 29.2–30.3 | "$8.50" pops | Cash-register-style bright hits |

**Video 4 (Vedinad, cooked)**

| Time | On screen | Likely sound |
|---|---|---|
| 0.22–0.76 | Comment flies in | Whoosh + low pop |
| 2.76–3.22 | Cut to gameplay, "I'M IN TROUBLE!" | Low hits on the cut and on the red keyword |
| 9.06 | "3D" in huge type | Low impact |
| 10.9 | "SPRINKLED IN" | Small low hit |
| 12.04 | "THE PROBLEM.." | Low hit on the black card |
| 13.7–16.6 | Timeline, Silksong knocks the cover away | Light bright hits — slide-in swishes and a knock |
| 18.1–18.8 | "GETS WORSE…" | Tick per word |
| 19.0–19.5 | Timeline returns, cover lands | Two low thuds — covers dropping onto the line |
| 23.5–23.8 | Third "WORSE…" | Tick per word |
| 26.24 | Cover crushes the game's cover | Low crush / thud |
| 27.1–28.1 | "CHAT.. I'M COOKED" | Low hits on each word |
| 28.7–29.9 | Wishlist page, "4 000 000" | Low hits; big-number impact at 29.14 |
| 32.2–34.8 | "So what do we do?" | Light ticks |
| 36.80–37.08 | — | **Silence** |
| 37.3–37.9 | "BUT / I'M / STUPID" | One hit per word, then the drop |
| 37.9–44.0 | Montage | Music at full volume; biggest low hit at 40.66 on a cut |
| 45.6–47.2 | Store page, cursor | Clicks / ticks |

### Sound rules to copy

1. **Whoosh or pop on every graphic that enters** (comment card, cover, logo).
2. **Key clicks while text types.**
3. **Low thud on every hard cut to a black card and on every red keyword.**
4. **One tick per word when a card builds word by word.**
5. **A recognisable game sting when a game's UI is used as a meme** (death, role reveal, victory).
6. **Bed drops to silence for 0.3–0.5 s before the punchline.**
7. **One music drop per video at most**, placed after the reversal, with captions off.
8. **Keep in-game sound** under gameplay shots — it is doing half the sound-design work in videos 1 and 3–4.

---

## 5. The copy sheet

Everything needed to rebuild the style, in one place.

### Format

- 9:16, 1080×1920, 30 fps. 25–50 s; the sweet spot in these four is 30–35 s.
- One idea per video, framed as a problem someone else raised.

### Script template

```
[0.0]  COMMENT (fake, read in a voice): "<accusation / demand / warning aimed at me>"
[2.3]  REACTION (2–4 words): "Uh… what?" / "Chat, that's true." / "Okay okay, I know."
[3.5]  STAKES (1 line): "I'm in big trouble."
[4.5]  PITCH: "My game <NAME> is kinda like <famous game> but <twist>."
[10 ]  TURN (black card): "But here's the problem.."
[11 ]  ROUND 1: problem → proof on screen → 2-word reaction ("Okay, fine.")
[17 ]  (black card) "But it gets worse…"
[18 ]  ROUND 2: bigger problem → proof → reaction
[23 ]  (black card) "But it gets worse…"
[24 ]  ROUND 3: biggest problem → "Chat.. I'm cooked."
[28 ]  SENSIBLE OPTION, said slowly: "If I was smart I'd just <reasonable thing>…"
[--]   0.4 s SILENCE
[32 ]  REVERSAL, huge text: "But I'm stupid." → music drop → 4–6 s caption-free montage
[40 ]  DEADPAN: "This is such a bad idea."
[42 ]  CTA as a joke: "Wishlist <NAME> to help me out :)"
[end]  0.1 s end card OR last half-sentence that loops into the opening comment
```

Aim for ~3 words per second; 90–110 words for a 30–35 s video.

### Edit rules

- New picture every 1–1.6 s. Nothing static for more than about 0.5 s.
- Cut on the first word of each clause.
- Hard cuts by default. Allowed extras, once each per video: white flash, whip blur, glitch, 3D tilt-away.
- Punch-in (about 1.3–2×) mid-shot instead of cutting when the same footage has to carry a second line.
- Every named thing gets its picture at the moment it is named.
- Character centred horizontally, in the middle third vertically, so captions and labels never cover it.
- Reaction lines always go on the character-as-talking-head shot.
- One long hold (3–4 s) for the setup of the reversal; nowhere else.

### Caption spec

Pick one of the two systems and keep it for the whole channel.

| | System A (Vedinad) | System B (Rivera) |
|---|---|---|
| Font | Bold grotesque sans (Roboto Bold / Black style) | Extra-bold rounded geometric sans (Montserrat Black style) |
| Case | ALL CAPS | ALL CAPS |
| Fill | White | White, plus one coloured keyword in every caption |
| Outline / shadow | Thin black outline + soft shadow | Thick dark outline + soft drop shadow |
| Keyword colours | Red = danger, yellow = game name / price / number | Green, pink, yellow, cyan, red in rotation; match the colour to the object when possible |
| Position | ~68% down the frame | ~25% down the frame |
| Words per caption | 1–3, one line (two lines only for a proper name) | 1–3, one line |
| Animation | Pop: starts tiny, full size in 2–3 frames, no bounce-out; hard-replaced by the next caption | Hard cut in, no animation |
| Emphasis | Punchline word at 2–3× size, alone on screen | Lowercase "aside" version for mumbles |
| Extra | Persistent context label at ~12% from top, lowercase casual, changes each section | None |

(Goofi's variant: comic-book lettering, white with black outline, ~70% down, same pop-in, no coloured keywords.)

### Comment card spec

- White card, black text, avatar circle, username, "REPLY · 7 replies · like count · dislike · heart".
- Vedinad: thick black border + hard black offset shadow, on flat sky-blue with a faint grid. Rivera: rounded corners + soft shadow, on a blue checkerboard with white speed lines.
- Enters with a whoosh, tilted 3–8°. Text types on at reading speed with a cursor. Camera pans or punches in to follow the text. Then it shrinks and re-tilts to make room for the reaction caption underneath.
- Username and avatar carry a joke related to the topic.
- For "everyone is saying it": switch to real screenshots of comments and stack them, accelerating, until the screen is full.

### Black card spec

- Pure black, white bold caps, centred, built one or two words at a time on the voice. Final word larger and/or red.
- 0.8–1.3 s total. Low thud on entry. Reuse the identical card each round.

### Explainer graphic spec

- Same flat blue background as the comment card, so it reads as "the explaining place".
- Real cover art as square tiles with a soft shadow.
- Things have weight: they slam in, knock each other, grow, crush. Each move is 6–10 frames with motion blur.
- Dates and numbers as plain white text; the one number that matters is huge.

### Asset checklist per video

- [ ] 1 fake hook comment (username joke, avatar)
- [ ] 6–10 gameplay clips, 2–4 s each, busiest moments, character centred
- [ ] 1 calm clip of the character facing camera (talking head), plus a close-up of it
- [ ] 1 sad/idle character animation for the fake-out hold
- [ ] 1 black card, reused
- [ ] 1 explainer graphic (timeline, stack or list) with 2–3 states
- [ ] 2–3 screen recordings (store page, a real button being pressed, tool timelapse)
- [ ] 2–4 one-beat memes from games the audience knows
- [ ] 3–6 real comment screenshots if the story is "people keep saying…"
- [ ] End card (thumbnail art) or a loop line
- [ ] Sounds: whoosh, pop, key clicks, low thud/boom, caption tick, mouse click, 1–2 game stings, one music track with a clear drop

### Things none of them do

- No face cam, no webcam, no real-world footage.
- No intro, no logo sting at the start, no "hey guys".
- No full-sentence subtitles; never more than 3 words on screen at once.
- No slow transitions (no cross-dissolves, no fades except one fade-up on a title card).
- No background music louder than the voice, except the one drop.
- No explaining the meme.

---

## 6. Screenshot index

All in `screenshots/`.

**Video 1 — Rivera:** `1-rivera_01_hook-comment`, `_02_caption-over-gameplay`, `_03_you-died-meme`, `_04_nerd-stuff-code`, `_05_blender-timelapse`, `_06_particles-burst`, `_07_outro-comment`

**Video 2 — Goofi:** `2-goofi_01_hook-comment`, `_02_logo-sting`, `_03_slap-meme`, `_04_goat-sim-cutaway`, `_05_gets-worse-card`, `_06_comment-pileup`, `_07_search-bar`, `_08_explosion-you-are-dead`, `_09_impostor-reveal`, `_10_victory-royale`, `_11_right-click-delete`

**Video 3 — Vedinad (launch):** `3-vedinad-launch_01_hook-comment`, `_02_keyword-caption`, `_03_character-talking-head`, `_04_black-card`, `_05_comment-pileup`, `_06_cover-art-stack`, `_07_fake-out`, `_08_release-button`, `_09_boom`, `_10_price-cta`

**Video 4 — Vedinad (cooked):** `4-vedinad-cooked_01_hook-comment`, `_02_keyword-caption`, `_03_gameplay-broll`, `_04_timeline-graphic`, `_05_okay-fine-tilt`, `_06_sandwiched`, `_07_gets-worse-card`, `_08_cover-crush`, `_09_chat-im-cooked`, `_10_wishlist-number`, `_11_but-im-stupid`, `_12_music-drop-montage`, `_13_end-card`

**Contact sheets:** `contact-sheets/<video id>_NN.jpg` — 4 frames per second, 8 frames per row (2 s per row), 4 rows per sheet (8 s per sheet). Video ids: `ohTkYnuunXc` (1), `kGZHvxYwfLM` (2), `QehSvrRwvPY` (3), `x4_RVFb7EPM` (4).
