# REVIEW: Roman Duck ep. 04 "KIRK"

Final file: `renders/kirk-ep04-v4.mp4`. 1080 x 1920, 30 fps, 831 frames, 27.7 s. Written 2026-12-23.
`renders/kirk-ep04.mp4` is version 1: the painting was a suit drawn in code and the sounds were
chiptune. `kirk-ep04-v2.mp4` and `kirk-ep04-v3.mp4` have the same picture as v4 with earlier
sound levels; they can be deleted.

## Changed after version 1 (the user's notes)

- The painting is the real Kirkified Iron Man (Endgame) meme, one frame keyed out of a YouTube
  green-screen clip. `portal`, `gallery` and `found` were rendered again with it.
- No retro sounds. Every effect that was made in code is now a real recording: Windows XP error,
  tape rewind, rubber stamp, wrong-answer buzzer, angel choir.
- A Minecraft TNT block drops on the comment pile at 4.23 s and blows up on "far!" at 5.03 s. The
  blast fills the frame and hides the cut to the first game shot. Green screen from YouTube, green
  removed with ffmpeg.
- Music is "Runaway", the channel's usual track, in place of the chip tune.

## Feedback, in the user's words

"grab the iron man endgame kirk image okay"; "I dont like the retro sound effects"; "Also add a
minecraft TNT explosion please I'd like to have that in the intro go download the greenscreen in
YouTube"; "ofc remove the green screen too"; "put this on your skill please". All of it is in the
skill: `RULES.md` rules 3, 7 and 10 and "Adding a rule" step 5, `parts/2-audio.md`,
`parts/3-edit.md`, `LIBRARY.md` and `assets/memes/README.md`.

Earlier, on the idea: "iron man kirkified make the setting modern tho"; "Like theres a portal".

## Creative calls (Claude's, not asked for by name)

- "Modern setting" and "portal" were read as: the painting hangs in a modern gallery, and the duck
  reaches it through a portal from the fantasy level.
- The music swap. "Retro sound effects" was read to cover the chiptune music too. The chip tunes
  are still in `assets/music/`.
- Charlie Kirk is a real person who was killed in September 2025. The video uses the face meme
  only: no joke about his death and no audio of him.
- Only one Iron Man Kirk green-screen clip was found on YouTube. It is a tight head-and-collar
  shot, so little of the suit shows in the painting.
- The TNT clip's frames were put in a new order so the red block reads before the white flash,
  and the last smoke fades out early (5.75-6.15 s) to clear the browser bar.
- The game address is a placeholder.

## Checked

- `hyperframes check`: no errors. Warnings are the expected ones (15 `outside_safe_zone`,
  `text_below_floor`, `line_unread`, `composition_file_too_large`).
- Loudness -14.9 LUFS, peak -1.5 dBFS.
- `mixcheck.py`: version 2 had 62 windows where other sound came within 3 dB of the voice, in
  runs under whole lines. Version 4 has 33, each 0.1-0.2 s long. Most are gaps between words. The
  ones under a word, worth a listen:
  - 4.4 s, TNT landing thud and comment pops under "gotten" (2.4 dB under the voice)
  - 5.0 s, TNT boom on "far!" (level with the voice for 0.1 s; meant to be felt)
  - 7.4 s, explosion on "Exploding Ducks" (1.6 dB under for 0.1 s; meant to be felt)
  - 12.0 s, second boss hit; 13.7 s, egg crack; 17.2 s, second XP error
  - 21.7-21.8 s, portal whoosh and quest click (1.8 dB under)
- Frames of the whole render viewed as contact sheets at 4 frames a second. **Nobody has
  listened to the mix or watched the video play.**

## Rights

The two Kirk memes, the TNT clip, "Runaway" and four YouTube sounds have no reuse licence. The
rubber stamp is CC BY. Iron Man is Marvel's character, TNT is Mojang's, and the face is a real
person's. See `.media/audio/sfx/CREDITS.md`. The downloaded files are in `.gitignore`, so they
stay out of the public repo.
