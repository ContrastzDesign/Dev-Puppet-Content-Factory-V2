# Dev Puppet (Content Factory) V2

A Claude Code skill that turns a script into a vertical game dev-log short in the Roman Duck
style, plus the episodes made while building it.

## Layout

```
skills/roman-duck-video/     the skill
  SKILL.md                   start here: workflow and final checklist
  LIBRARY.md                 3D items and footage to reuse
  assets/3d/                 the reusable 3D items
  RULES.md                   feedback given more than once, turned into rules
  parts/1-footage.md         shot list, Blender, the duck
  parts/2-audio.md           ElevenLabs voice, meme sounds, music, mix
  parts/3-edit.md            putting it together in HyperFrames
  scripts/tts.py             ElevenLabs voice with word timings
  references/                style analysis and key frames
  assets/duck-character/     the host: .blend, .glb, textures, renders, liquify.py
  assets/memes/              meme list with sources (clips not included, see below)
examples/
  01-card-game/              "Day 1, building my dream card game", 31.5 s
  02-exploding-duck/         "Exploding Duck", 26.2 s, with its Blender scene scripts
```

In each example, `devlog-video/` is the HyperFrames project. `SPEC.md` is the plan and
`REVIEW.md` is what was checked. Episode 01 also has `PROCESS.md`, the full revision history.

## Install

From the root of this repo:

```sh
mkdir -p ~/.claude/skills
ln -s "$PWD/skills/roman-duck-video" ~/.claude/skills/roman-duck-video
```

Then ask Claude Code for a Roman Duck episode, or type `/roman-duck-video`.

You also need the HyperFrames skills, Node.js, ffmpeg, Blender (duck renders and expressions)
and an ElevenLabs API key (voiceover) in `ELEVENLABS_API_KEY`. Never commit the key.

## Open an example

```sh
cd examples/02-exploding-duck/devlog-video
npm run dev      # preview in the browser
npm run render   # render the video
```

## Files not in the repo

These are left out by `.gitignore`, so a fresh clone previews with gaps until you add them:

| Missing | Used by |
|---|---|
| `assets/music/runaway.mp3` | both examples |
| `assets/footage/flat-cards-{sts,balatro,wildfrost}.mp4` | example 01 |
| `assets/memes/you-died.mp4`, `you-died-sting.wav` | example 02 |
| `assets/memes/originals/`, `from-reference/` | the skill; sources are in `assets/memes/README.md` |
| `references/screenshots/` | the skill; key frames from other creators' shorts. The written analysis is included |
| `devlog-video/renders/` | finished videos, which contain copyrighted music and memes |
| `Raw Recordings/` | source captures for example 01; the trimmed shots are included |
