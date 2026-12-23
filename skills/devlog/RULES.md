# Rules from feedback

Only feedback the user has given **more than once**, or has asked to have written here, is here.
One-off notes stay with the episode they were about. The rules are defaults: each says when to
bend it.

## 1. Cut the dead air
Remove silent gaps in the voice and slow stretches in the footage before showing a cut.
- Sentence gaps: about 0.07 s. A deliberate beat: about 0.15 s.
- Start each shot where something is already moving.
- **Bend it:** the short silence before the punchline and the one long hold are on purpose.

*Asked: episode 01 (voice, then footage), D&D video (voice).*

## 2. Keep it simple and short
If a shot or line isn't needed, cut it. Don't add shots to fill a gap.
- One clean take beats two clips joined together, above all at the ending.
- The ending most of all: stop about a second after the last joke. No lingering end card.
- Speed up the whole last part, not only the end card: the final fight, the call to action and the
  last voice line. In episode 03, the first key attack to the last frame took 5.3 s after the fix.
- **Bend it:** the escalating rounds need fast cuts. Simple means fewer ideas, not a slower pace.

*Asked: episode 01, three separate rounds; episode 02 (the ending was far too long),
episode 03 ("make the last part faster").*

## 3. Every line gets the right picture
Match each line to footage that shows exactly that thing and looks good. List what is missing early.
- Look for better footage before settling: the user's recordings first, then Blender or YouTube.
- When the script or the user names a meme or a character, show the **real one**: the actual
  meme image, in the intro and everywhere after it. No original stand-in "inspired by" it and no
  redrawn version, even when it is another studio's character or a real person. Download the
  image (a green-screen upload is best), credit it, and say the risk in one line. If the meme has
  a bad backstory, tell the user and let them choose; don't quietly swap it.
- If the script says how a shot should look, make that shot as described.
- **Bend it:** if a shot can't be made yet, ask whether to use a black placeholder or drop the line.

*Asked: episode 01 (missing shots, other card games), D&D video (campaign footage
replaced), episode 03 ("use the actual meme", then the boss had to be the actual O ALGO too),
episode 04 ("grab the iron man endgame kirk image": a suit drawn in code had been used in place
of Iron Man).*

## 4. Match the references closely
Copy the reference style as near to 1:1 as possible. Put your frames beside the reference frames,
fix the differences, and compare again before showing it.
- **Bend it:** copy the style, never their footage, captions or voices. A direct request from the
  user beats the reference.

*Asked: the style analysis, episode 02 (several times), and a reel to match in episode 01.*

## 5. Make it look good, not just present
Footage, levels and effects must look finished.
- A game shot reads as a real **web game**, and shows where it runs: a browser with the nilo.io
  address, the game's HUD, the key to press. "Not just whatever."
- A level has one clear theme. When the user points at a scene they like, build the rest of the
  game in that style.
- Give a boss fight its own place with a strong fantasy look. Don't reuse the last episode's room.
- VFX have impact: build-up, flash, shockwave, debris, aftermath.
- How: `parts/1-footage.md`, sections 4 and 5.
- **Bend it:** nothing. If time is short, make fewer shots and make them well.

*Asked: episode 02 (web-game look, twice; better VFX; a better map in the dungeon's style; then
"show that this is a web game", "inside nilo.io"), episode 03 (new map: a fantasy sewer), D&D video (weak footage).*

## 6. Music has to carry energy and fit
No sad or generic background track. Pick something exciting that suits the video, and line up its
drop with a cut.
- **Bend it:** a dark or scary section can drop the energy, if it comes back.

*Asked: episode 01, three rounds of music changes.*

## 7. Sounds are jokes, not wallpaper
A sound should land on a joke, a meme or a hit the viewer can see.
- Dev-log or process video (episode 01): the user removed all whooshes, pops and clicks and kept
  only the vine boom. Start with almost none.
- Meme or story video (episode 02): the user asked for memes and sounds everywhere, then for
  more memes after seeing the cut. Use the full set in `parts/2-audio.md`, and don't stop at
  four memes if there are more jokes to land.
- Something visible that hits, breaks or gets squashed needs its own sound on that frame.
- No retro sounds. Don't make effects in code: no chip-tune beeps, no 8-bit zaps. Every effect is
  a real recording, or a sound people know from a meme or a game (the Windows XP error, a tape
  rewind, the Minecraft TNT), downloaded with yt-dlp.
- If you can't tell which kind it is, start with fewer.

*Asked: episode 01 (remove effects, add vine boom), episode 02 (add memes and sounds, add a
squish, add more memes), episode 04 ("I dont like the retro sound effects": the effects had been
synthesised).*

## 8. Use what already exists
3D items made for one video get reused in the next, and some footage can be too. Start with
`LIBRARY.md`, then search the user's other files, before making or downloading anything.
- **Bend it:** build new only when nothing fits, and say what you looked for. For a missing 3D
  character, look online first; if the good ones need a login or money, model it yourself.
- Reuse props, clips and characters freely, but not the main set of a new boss fight (rule 5).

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
- **Downloads:** yt-dlp, always, for every meme, meme sound and clip of another game. Write down
  the source and the licence.
- **Meme effects on top of the picture** (an explosion, a banner, a reaction): find the
  green-screen upload on YouTube, download it, and always remove the green before it goes in
  (`parts/3-edit.md`, section 6). Don't rebuild the effect yourself.
- **Game footage:** Blender, rendered without opening it. Not the Nilo MCP: the user stopped
  that in episode 02. The game is still shown as a Nilo web game, drawn in the edit.
- **Bend it:** only when the user names something else.

*Asked: every video so far; episode 02 ("just go to Blender", "no more Nilo MCP", and always
yt-dlp for all the needed memes); episode 04 (a Minecraft TNT explosion: "go download the
greenscreen in YouTube", "ofc remove the green screen too").*

---

## Adding a rule

1. New feedback goes in that episode's `REVIEW.md` first.
2. Search the other episodes' `REVIEW.md` and `PROCESS.md`. If the user has said the same thing
   before, in this episode or another, add it here or strengthen the rule it matches.
3. If it contradicts a rule, don't delete the rule. Work out what differs between the two videos
   and write that into "Bend it", as in rule 7.
4. Keep each rule short: what to do, when to bend it, where it was asked.
5. When the user says to put something in the skill, write it here straight away, even if they
   have said it only once. Episode 04: "put this on your skill please".
