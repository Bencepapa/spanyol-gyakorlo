# Tanuló (spanyol + saját tantárgyak)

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

## Tantárgyak, témák, jutalmak (VoidFamily relay)
Az app önállóan is működik (spanyol). Ha összekötöd a [VoidFamily](https://github.com/Bencepapa/VoidFamily) relay-jel:
- a szülő tantárgyakat és témákat vesz fel kártyákkal (Beállítások → Szülői felület), jelöli a fontos témákat és a dolgozat napját;
- a főoldal megmutatja a mai célokat és hogy melyik mennyi képernyőidőt ér, a „Fókusz” listában a közelgő dolgozatokat;
- az eredmények a relay-n át jutnak el a gépre, ahol a jutalom automatikusan jóváíródik.

Beállítás a gyerek telefonján: Beállítások → Kapcsolat → relay cím + gyerek kulcs, vagy a szülő telefonján kimásolt „Gyerek telefonja” linket kell megnyitni.
A kártyák formátuma a szülői felületen soronként: `kérdés = válasz // tipp` (több elfogadott válasz: `válasz1|válasz2`).

## Lecke és dolgozat
- **Lecke (tanítós):** minden új kártyát először megmutat a válasszal („Értem, kérdezz rá"), utána kérdez; beíráskor „Tipp kérése" gomb; a hibás kártyák újra jönnek; hangok és szótár elérhető.
- **Teszt / teljes felmérés / dolgozat-próba (számonkérős):** csak beírás, tipp, hang, szótár és azonnali visszajelzés nélkül; a végén jegy (1–5), százalék és az előző dolgozathoz képest változás.
