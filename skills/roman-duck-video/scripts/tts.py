#!/usr/bin/env python3
"""ElevenLabs voice with word timings. Uses paid characters on every run.

  tts.py <voice_id> <out_prefix> <text> [speed]

Writes <out_prefix>.mp3 and <out_prefix>.words.json ([{"w", "s", "e"}], seconds).
Key: ELEVENLABS_API_KEY, or ELEVENLABS_KEY_FILE (a file holding "sk_..." or "name:sk_...").
Model: eleven_v4, or ELEVENLABS_MODEL.
"""
import base64, json, os, sys, urllib.error, urllib.request


def api_key():
    k = os.environ.get("ELEVENLABS_API_KEY")
    if not k and os.environ.get("ELEVENLABS_KEY_FILE"):
        with open(os.environ["ELEVENLABS_KEY_FILE"], encoding="utf-8") as f:
            k = f.read()
    if not k:
        sys.exit("Set ELEVENLABS_API_KEY or ELEVENLABS_KEY_FILE.")
    return k.strip().split(":")[-1].strip()


def to_words(al):
    words, cur, start, end = [], "", None, None
    for ch, s, e in zip(al["characters"], al["character_start_times_seconds"],
                        al["character_end_times_seconds"]):
        if ch.isspace():
            if cur:
                words.append({"w": cur, "s": round(start, 3), "e": round(end, 3)})
            cur = ""
            continue
        if not cur:
            start = s
        cur += ch
        end = e
    if cur:
        words.append({"w": cur, "s": round(start, 3), "e": round(end, 3)})
    return words


def main():
    if len(sys.argv) not in (4, 5):
        sys.exit(__doc__)
    voice, out, text = sys.argv[1:4]
    body = {"text": text, "model_id": os.environ.get("ELEVENLABS_MODEL", "eleven_v4")}
    if len(sys.argv) == 5:
        body["voice_settings"] = {"speed": float(sys.argv[4])}
    req = urllib.request.Request(
        f"https://api.elevenlabs.io/v1/text-to-speech/{voice}/with-timestamps?output_format=mp3_44100_192",
        data=json.dumps(body).encode(),
        headers={"xi-api-key": api_key(), "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=180) as r:
            d = json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f"ElevenLabs error {e.code}: {e.read().decode()[:600]}")
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    with open(out + ".mp3", "wb") as f:
        f.write(base64.b64decode(d["audio_base64"]))
    words = to_words(d["alignment"])
    with open(out + ".words.json", "w", encoding="utf-8") as f:
        json.dump(words, f, indent=0, ensure_ascii=False)
    for w in words:
        print(f'{w["s"]:6.2f} {w["e"]:6.2f} {w["w"]}')


if __name__ == "__main__":
    main()
