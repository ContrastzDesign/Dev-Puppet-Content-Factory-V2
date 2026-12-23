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

A meme sound replaces a sentence. Start with 2–4 a video, each on a joke. Go higher when the user
asks: episode 02 ended with five after "add more memes".

| Sound | Use it for | File |
|---|---|---|
| Vine boom | An unexpected statement, a burn, the end card | episodes 01 and 02, `vine-boom.mp3` |
| YOU DIED sting | Failing, a level that is too hard | `assets/memes/originals/dark-souls-you-died_*` |
| Among Us reveal | Someone is not what they seem | `assets/memes/originals/among-us-*` |
| Victory Royale | A win, or a fake win | `assets/memes/originals/fortnite-victory-royale_*` (the fanfare is in the green-screen clip) |
| Metal Gear alert "!" | Being spotted, danger arriving | `assets/memes/originals/metal-gear-alert_*` |
| Roblox "oof" | Something small gets hurt | `assets/memes/originals/roblox-oof_sound.mp3` |
| Slap | A comment that hurts | `assets/memes/originals/oscars-slap_*` |
| Duck squeak | The duck appears or reacts | episode 02, `duck-squeak.mp3` |
| Splat, boing, growl, horror hit | Something is squashed, jumps, threatens, turns scary | episode 02, `assets/sfx/` |
| Squish, giant step, stomp boom | Something is stepped on by something huge | episode 02, `assets/sfx/` |
| Minecraft TNT | Something blows up, "this has gone too far" | `assets/memes/originals/minecraft-tnt_*` (the boom is 0.74 s into the sound) |
| Windows XP error | Something fails or can't be done. Stack three, closer each time | `assets/memes/originals/windows-xp-error_sound.wav` |
| Tape rewind | Going back to the start | `assets/memes/originals/tape-rewind_sound.wav` |
| Wrong-answer buzzer | "Not this one", a wrong guess | `assets/memes/originals/wrong-buzzer_sound.wav` (very loud: play 0.2–0.35 s at 0.1–0.2) |
| Angel choir | A secret or a treasure is revealed | `assets/memes/originals/angel-choir_sound.wav` |
| Rubber stamp | APPROVED, DENIED | `assets/memes/originals/stamp_sound.wav` (CC BY) |

- Put the **loudest moment** of the sound on the frame of the hit, not the start of the file.
  Find it with `python3 scripts/loudest.py <file>`. Then
  `data-start = hit time − (loudest moment − data-media-start)`. Example: the Victory Royale
  fanfare is loudest 1.75 s into its clip, so playing it from 1.08 s at 8.0 s puts the peak at
  8.67 s, on the "#1".
- Pair it with a picture change: a snap zoom, a cut or a shake.
- Use the game's own sting when its screen is the meme.
- Trim the tail so it doesn't sit under the next words.
- Never use the same meme sound twice for the same joke.
- For a new one: check earlier episodes and `assets/memes/originals/`, then download it with
  yt-dlp (rule 10). `media-use` is for plain effects such as whooshes and clicks.

**Download a meme or a meme sound with yt-dlp.** Search first, pick a short clean upload, then
download it into its own empty folder:

```sh
yt-dlp --ignore-config --flat-playlist --print "%(id)s | %(duration)s | %(title)s | %(channel)s" "ytsearch8:metal gear alert sound effect"
yt-dlp --ignore-config --no-playlist -q -f bestaudio -x --audio-format wav -o "dl/<id>/a.%(ext)s" \
  --print-to-file "%(id)s | %(title)s | %(channel)s | %(webpage_url)s | %(license)s" dl/<id>/info.txt "https://www.youtube.com/watch?v=<id>"
```

- Keep the search words about the meme only. Nothing about the user or the project.
- Drop `-x --audio-format wav` and use `-f "bv*[height<=1080]+ba/b"` when you need the picture too.
- A green-screen upload is the best find for a picture meme: it can sit on top of the game
  (`parts/3-edit.md`, section 6).
- `%(license)s` is empty for the standard YouTube licence, which gives no permission to reuse.

**Credit every download.** In the episode's `.media/audio/sfx/CREDITS.md`, write the file, the
part you cut, the title, the channel, the link and the licence.

- CC BY: the credit has to appear wherever the video is posted. Tell the user.
- No stated licence, or another game's own sound or screen: tell the user, and keep the file out
  of the public repo (check `.gitignore` covers it before anyone commits).
- Add the template to `assets/memes/originals/` and a row to `assets/memes/README.md`, so the next
  episode doesn't download it again.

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

**Never make an effect in code** (rule 7). Episode 04's first cut used a set synthesised with
Python: beeps, zaps and a chip-tune chime. The user's answer was "I dont like the retro sound
effects". Each one was replaced with a real recording or a known meme sound, found with yt-dlp:
the Windows XP error for the error beeps, a real tape rewind, a rubber stamp, a game-show buzzer,
an angel choir for the secret. Search for the real thing first.

## 4. Music

- Energetic, and it fits the video (rule 6). Line up the drop with a cut.
- Out completely for 0.3–0.5 s before the punchline.
- One drop per video at most, after the reversal, captions off, 4–6 s.
- Tell the user if a track is copyrighted. "Runaway", used in every episode so far, is: a
  platform may mute it. The safe way is to post without it and add it from the app's own music
  picker.
- Don't write the music in code either. Episode 04's first cut had a chip tune; it went out with
  the retro effects and "Runaway" came back. The user named only the effects, so the music part
  is the editor's reading. Ask if a video seems to call for a chip tune.
- "Runaway" has a quiet intro, the drop at 2.78 s, and a strong accent every 2.79 s after it
  (5.57, 8.36, 11.15 …). Start a cut of it on one of those so a hit in the picture gets a beat.

## 5. Mix

- The voice is always loudest. Music sits 15–20 dB under it.
- Whole video: −14 to −17 LUFS, peak under −1 dB. Measure it with
  `ffmpeg -i render.mp4 -af ebur128=peak=true -f null -`.
- Starting volumes from episode 02: voice 1, music 0.34, whoosh 0.3–0.4, thud 0.16, splat 0.4,
  vine boom 0.45, YOU DIED sting 0.7, squish 1.25, stomp boom 0.7, giant step 0.3.
- A meme sound **under spoken words** sits much lower than one in a gap: Victory Royale fanfare
  0.32, Metal Gear alert 0.34, Roblox oof 0.24, growl 0.14. One that plays in silence can be loud.
- Starting volumes from episode 04 (voice 0.99, music 0.33–0.37). Under spoken words: Windows XP
  error 0.2–0.26, tape rewind 0.18, wrong-answer buzzer 0.08, explosion 0.42, bass impact
  0.1–0.14, comment pops 0.29, egg crack 0.54, rubber stamp 0.53, Minecraft TNT boom 0.94 on the
  one word it hits (the file is quiet). In a gap: vine boom 0.56, angel choir 0.59, buzzer
  0.16–0.21, bass stomp 0.28. The first mix had every effect about 4 dB too loud under the words.
- A hit that lands just before a line must be over when the words start. The vine boom rings for
  a second: cut it to 0.6 s with a 0.3 s fade-out.
- If the whole mix is too quiet, multiply every `data-volume` by the same number (1.17 is
  +1.4 dB). Values above 1 work.
- Check the words stay on top: `python3 scripts/mixcheck.py <project folder> <render.mp4>`. It
  rebuilds the voice from the project, compares it with everything else every 0.1 s, and lists
  where the rest comes within 3 dB of the voice. Lower those sounds, unless the spot is a gap
  between words or a hit the viewer is meant to feel.
- You can measure sound but not hear it. Say so, and ask the user to listen.
