---
name: devlog
description: Edit a Roman Duck channel video — a 25–50 s vertical game dev-log short in the channel's locked style (fake-comment hook, 1–3 word captions, one-beat memes, armoured-duck host). Use when given a script or topic for a Roman Duck episode, or asked to cut, caption, meme, or sound-design one.
---

# Devlog skill (Roman Duck channel)

Turns a script into a finished 9:16 dev-log short. The style is copied from four reference
shorts (Michael Rivera, Goofi, Vedinad ×2); the host is the armoured rubber duck.

## Read in this order

| File | What it covers | When |
|---|---|---|
| `RULES.md` | Feedback the user has given more than once | Always, before anything else |
| `LIBRARY.md` | 3D items, footage, overlays and memes that already exist | Before making any picture |
| `parts/1-footage.md` | Shot list, Blender scenes, Forma, the web-game look, VFX, the duck | Making or finding any picture |
| `parts/2-audio.md` | ElevenLabs voice, then meme sounds (yt-dlp), effects, music, mix | Making or finding any sound |
| `parts/3-edit.md` | Putting it together in HyperFrames: cuts, captions, cards, memes, render | Editing |
| `references/style-analysis.md` | The full style breakdown. Sections 1 and 5 are the short version | Before every edit |

If a part disagrees with `RULES.md`, `RULES.md` wins. What the user says now beats both.

## Workflow

0. **Script. Ask for it first.** Before any footage, audio or editing, ask the user for the
   script, or for access to the file it is in. Don't start without it and don't write your own
   unless they say to. If they want one written, fit the story to the template in `style-analysis.md` §5: fake comment hook →
   2–4 word reaction → "it's like [famous game] but [twist]" pitch → black-card turn →
   2–3 escalating rounds → slow sensible option → silence → reversal → joke CTA.
   90–110 words for 30–35 s. Sentences of 3–8 words. When the user supplies the script, keep it:
   fix typos only, and list what you changed. Notes in brackets are directions for the picture
   or sound: follow each one, and never have them spoken.
1. **Footage** (`parts/1-footage.md`). Generate the voice first (part 2, section 1): its word
   timings set how long each shot must be. Then make or find a picture for every line.
2. **Audio** (`parts/2-audio.md`). Voice, meme sounds, effects, music.
3. **Edit** (`parts/3-edit.md`). Assemble in HyperFrames, check, render.
4. **Save for next time.** Feedback: "Adding a rule" in `RULES.md`. New 3D items, clips,
   overlays and meme templates: "After each episode" in `LIBRARY.md`.

## What is in this folder

| Path | Use |
|---|---|
| `references/screenshots/` | Key frames of every device in the analysis, plus 4 fps contact sheets. Look at the frame before rebuilding a device. |
| `assets/duck-character/` | The host: `.blend`, `.glb`, textures, renders, `liquify.py`. |
| `assets/3d/` | Reusable characters, props and levels. Listed in `LIBRARY.md`. |
| `assets/memes/originals/` | Clean meme templates. `assets/memes/README.md` lists source and confidence. |
| `assets/memes/from-reference/` | 39 clips cut from the reference shorts — study timing, do not publish. |
| `scripts/tts.py` | ElevenLabs voice with word timings. |
| `scripts/loudest.py` | Finds the loudest moment of a sound, so its hit lands on the right frame. |
| `scripts/mixcheck.py` | Compares the voice with everything else in a render and lists where the words get covered. |
| `../../examples/NN-name/` | In the repo, next to `skills/`. One folder per episode: `Script/`, `Raw Recordings/`, Blender scripts, the HyperFrames project. |

The meme clips are not in the GitHub repo. If those folders are missing, get the templates from
the sources in `assets/memes/README.md`.

## Before calling it done

- [ ] Every rule in `RULES.md` checked against this video
- [ ] Length 25–50 s; ~3 words/s; no caption over 3 words
- [ ] Hook comment on screen in the first frame
- [ ] Average shot 1.1–1.6 s; exactly one long hold
- [ ] Every named thing shown when named
- [ ] Game shots read as a web game on nilo.io: browser bar, an address in the real format, HUD
- [ ] Silence before the reversal; at most one music drop
- [ ] Duck unchanged from the locked look
- [ ] Every downloaded meme and sound credited, with its licence, in the episode's `CREDITS.md`
- [ ] New 3D items, clips and meme templates added to `LIBRARY.md`
- [ ] No reference creators' footage, captions or voices in the output
- [ ] Watched the render start to finish (or said plainly that you could not)
- [ ] Told the user nobody has listened to the mix, if that is the case
