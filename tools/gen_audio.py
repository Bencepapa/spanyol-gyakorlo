#!/usr/bin/env python3
"""Neurális hangfájlok gyártása az apphoz (Microsoft Edge hangok, edge-tts).

Használat (a repo gyökeréből):
    pip install edge-tts
    python tools/gen_audio.py                       # alap: es-ES-ElviraNeural (női)
    python tools/gen_audio.py --voice es-ES-AlvaroNeural   # férfi hang
    python tools/gen_audio.py --voice es-MX-DaliaNeural --rate=-15%

Kimenet: audio/<hash>.mp3 fájlok és audio/index.json (szöveg -> fájlnév).
Az app ezt automatikusan használja; ami nincs benne, azt a készülék hangja mondja.
Újrafuttatható: a már meglévő fájlokat kihagyja (--force: mindet újragyártja).
Ha a szövegek változnak (új kártya), frissítsd a tools/texts.json fájlt.
"""
import argparse, asyncio, hashlib, json, pathlib
import edge_tts

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "audio"

async def one(sem, text, voice, rate, force, idx):
    name = hashlib.sha1((voice + "|" + text).encode()).hexdigest()[:10] + ".mp3"
    path = OUT / name
    idx[text] = name
    if path.exists() and not force:
        return
    async with sem:
        for attempt in range(4):
            try:
                await edge_tts.Communicate(text, voice, rate=rate).save(str(path))
                return
            except Exception as e:  # hálózati hiba: újrapróbál
                if attempt == 3:
                    print("HIBA:", text, e)
                    idx.pop(text, None)
                await asyncio.sleep(1.5)

async def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--voice", default="es-ES-ElviraNeural")
    ap.add_argument("--rate", default="-10%", help="beszédsebesség, pl. -10%%")
    ap.add_argument("--force", action="store_true")
    a = ap.parse_args()
    texts = json.loads((ROOT / "tools" / "texts.json").read_text(encoding="utf8"))
    OUT.mkdir(exist_ok=True)
    idx = {}
    sem = asyncio.Semaphore(5)
    await asyncio.gather(*(one(sem, t, a.voice, a.rate, a.force, idx) for t in texts))
    (OUT / "index.json").write_text(json.dumps(idx, ensure_ascii=False, separators=(",", ":")), encoding="utf8")
    print(len(idx), "/", len(texts), "klip kész ->", OUT)

asyncio.run(main())
