# Rules from feedback

Only feedback the user has given **more than once** is here. One-off notes stay with the episode
they were about. The rules are defaults: each says when to bend it.

## 1. Cut the dead air
Remove silent gaps in the voice and slow stretches in the footage before showing a cut.
- Sentence gaps: about 0.07 s. A deliberate beat: about 0.15 s.
- Start each shot where something is already moving.
- **Bend it:** the short silence before the punchline and the one long hold are on purpose.

*Asked: episode 01 (voice, then footage), D&D video (voice).*

## 2. Keep it simple and short
If a shot or line isn't needed, cut it. Don't add shots to fill a gap.
- One clean take beats two clips joined together, above all at the ending.
- **Bend it:** the escalating rounds need fast cuts. Simple means fewer ideas, not a slower pace.

*Asked: episode 01, three separate rounds.*

## 3. Every line gets the right picture
Match each line to footage that shows exactly that thing and looks good. List what is missing early.
- Look for better footage before settling: the user's recordings first, then Blender or YouTube.
- **Bend it:** if a shot can't be made yet, ask whether to use a black placeholder or drop the line.

*Asked: episode 01 (missing shots, other card games), D&D video (campaign footage replaced).*

## 4. Match the references closely
Copy the reference style as near to 1:1 as possible. Put your frames beside the reference frames,
fix the differences, and compare again before showing it.
- **Bend it:** copy the style, never their footage, captions or voices. A direct request from the
  user beats the reference.

*Asked: the style analysis, episode 02 (several times), and a reel to match in episode 01.*

## 5. Make it look good, not just present
Footage and effects must look finished. A game shot should read as a real game, and VFX should
have impact: build-up, flash, debris, aftermath.
- **Bend it:** nothing. If time is short, make fewer shots and make them well.

*Asked: episode 02 (web-game look, then better VFX), D&D video (weak footage).*

## 6. Music has to carry energy and fit
No sad or generic background track. Pick something exciting that suits the video, and line up its
drop with a cut.
- **Bend it:** a dark or scary section can drop the energy, if it comes back.

*Asked: episode 01, three rounds of music changes.*

## 7. Sounds are jokes, not wallpaper
A sound should land on a joke, a meme or a hit the viewer can see.
- Dev-log or process video (episode 01): the user removed all whooshes, pops and clicks and kept
  only the vine boom. Start with almost none.
- Meme or story video (episode 02): the user asked for memes and sounds everywhere. Use the full
  set in `parts/2-audio.md`.
- If you can't tell which kind it is, start with fewer.

*Asked: episode 01 (remove effects, add vine boom), episode 02 (add memes and sounds, add a squish).*

## 8. Use what already exists
3D items made for one video get reused in the next, and some footage can be too. Start with
`LIBRARY.md`, then search the user's other files, before making or downloading anything.
- **Bend it:** build new only when nothing fits, and say what you looked for.

*Asked: the duck model, episode 02 ("use the old files"), D&D video (recordings already made), and
while setting up this repo (reuse 3D items and footage).*

## 9. Do it yourself and show the result
Open the preview, the browser or the login page for the user and give the link. Don't hand over
commands to run. They judge by watching.
- **Bend it:** logins, payments and approvals are theirs. Open the page and say what to click.

*Asked: D&D video (four times), episode 02 (login and links).*

## 10. Fixed tools
- **Voice:** ElevenLabs, model v4, with the user's key.
- **Editing:** HyperFrames, in the browser Studio, not the desktop app.
- **Downloads:** yt-dlp.
- **Bend it:** only when the user names something else.

*Asked: every video so far.*

---

## Adding a rule

1. New feedback goes in that episode's `REVIEW.md` first.
2. Search the other episodes' `REVIEW.md` and `PROCESS.md`. If the user has said the same thing
   before, in this episode or another, add it here or strengthen the rule it matches.
3. If it contradicts a rule, don't delete the rule. Work out what differs between the two videos
   and write that into "Bend it", as in rule 7.
4. Keep each rule short: what to do, when to bend it, where it was asked.
