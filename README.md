# Spanyol gyakorló

Mobilbarát flashcard app spanyol tanuláshoz (magyar felület): 15 kártyás gyakorlás/teszt, teljes felmérés,
ragozásgyakorlás, grafikonok, offline szótár. Az eredmények a böngésző localStorage-ában tárolódnak
(Beállítások → mentési kóddal vihető át másik eszközre).

## Felolvasás
1. Ha van `audio/index.json`, az app az előre gyártott neurális klipeket játssza (azonnali, minden eszközön ugyanaz a hang).
2. Ami nincs benne, azt a készülék spanyol hangja mondja (Beállítások → Felolvasó hang).

Klipek gyártása (egyszer, a saját gépen):

    pip install edge-tts
    python tools/gen_audio.py            # audio/ mappát és audio/index.json-t hoz létre
    git add audio && git commit -m "Hangfelvételek" && git push

## GitHub Pages
Settings → Pages → Deploy from a branch → `main` / `(root)`.
