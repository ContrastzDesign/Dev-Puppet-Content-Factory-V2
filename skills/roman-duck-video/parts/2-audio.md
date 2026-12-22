# Part 2 — Audio

Read rule 7 in `RULES.md` first: it decides how many effects this video should have.

Episode sounds are in `../../examples/<episode>/devlog-video/assets/sfx/`.

## 1. ElevenLabs (the voice)

- **Narrator:** "Kevin", voice id `1fz2mW1imKTf5Ryjk5su`, model `eleven_v4`.
- **Hook comment:** a second, sillier voice. Episode 02 used "Little Dude II - Cartoon
  Character", id `fBD19tfE58bkETeiwUoC`.
- **Key:** `ELEVENLABS_API_KEY`, or a file named in `ELEVENLABS_KEY_FILE`. On the user's Mac that
  is `ElevenLabs API Key.txt`, next to the repo folder. Read it, never print it, never copy it
  into a project. Each run uses paid characters.

**Generate** (writes the mp3 and the word timings):

```sh
python3 scripts/tts.py 1fz2mW1imKTf5Ryjk5su out/kevin "Well... they might be kinda right."
```

**Tips**

- Generate the narration in one go so the tone stays even.
- Write it as it should sound: "Mister", not "Mr."; `...` for a pause; `!` for energy.
- To redo one line, generate just that line with the same voice and settings, then splice it in
  silence with a 5 ms crossfade.

**Tighten and level**

1. Find the gaps: `ffmpeg -i kevin.mp3 -af silencedetect=noise=-35dB:d=0.25 -f null -`
2. Cut sentence gaps to about 0.07 s, or place each sentence as its own clip in HyperFrames.
3. Move the word timings by the same amount. Captions and cuts depend on them.
4. Compress, so every word is equally loud:

```sh
ffmpeg -i kevin.mp3 -af "highpass=f=80,acompressor=threshold=-22dB:ratio=4:attack=4:release=90:makeup=5,loudnorm=I=-15:TP=-1.5:LRA=6" -ar 48000 -ac 2 kevin.wav
```

## 2. Meme sounds

A meme sound replaces a sentence. Use 2–4 a video, each on a joke.

| Sound | Use it for | File |
|---|---|---|
| Vine boom | An unexpected statement, a burn, the end card | episodes 01 and 02, `vine-boom.mp3` |
| YOU DIED sting | Failing, a level that is too hard | `assets/memes/originals/dark-souls-you-died_*` |
| Among Us reveal | Someone is not what they seem | `assets/memes/originals/among-us-*` |
| Victory Royale | A win, or a fake win | `assets/memes/originals/fortnite-victory-royale_*` |
| Slap | A comment that hurts | `assets/memes/originals/oscars-slap_*` |
| Duck squeak | The duck appears or reacts | episode 02, `duck-squeak.mp3` |
| Splat, boing, growl, horror hit | Something is squashed, jumps, threatens, turns scary | episode 02, `assets/sfx/` |

- Put the **loudest moment** of the sound on the frame of the hit, not the start of the file.
- Pair it with a picture change: a snap zoom, a cut or a shake.
- Use the game's own sting when its screen is the meme.
- Trim the tail so it doesn't sit under the next words.
- Never use the same meme sound twice for the same joke.
- For a new one: check earlier episodes, then `media-use`, then yt-dlp. Note the source and licence.

Take the sound out of a meme video:

```sh
ffmpeg -i meme.mp4 -vn -ac 2 -ar 48000 -c:a pcm_s16le meme-sting.wav
```

## 3. Other effects (full set, for meme and story videos)

1. Whoosh or pop when a graphic enters.
2. Key clicks while text types.
3. Low thud on the cut to a black card and on red keywords.
4. One tick per word when a card builds word by word.
5. Keep in-game sound under gameplay shots.

Trim each file to start on the sound and peak at about −3 dB, so volumes in the edit are comparable.

## 4. Music

- Energetic, and it fits the video (rule 6). Line up the drop with a cut.
- Out completely for 0.3–0.5 s before the punchline.
- One drop per video at most, after the reversal, captions off, 4–6 s.
- Tell the user if a track is copyrighted. "Runaway", used in both episodes, is: a platform may
  mute it. The safe way is to post without it and add it from the app's own music picker.

## 5. Mix

- The voice is always loudest. Music sits 15–20 dB under it.
- Whole video: −14 to −17 LUFS, peak under −1 dB. Measure it with
  `ffmpeg -i render.mp4 -af ebur128=peak=true -f null -`.
- Starting volumes from episode 02: voice 1, music 0.34, whoosh 0.3–0.4, thud 0.16, splat 0.4,
  vine boom 0.45, sting 0.7.
- You can measure sound but not hear it. Say so, and ask the user to listen.
