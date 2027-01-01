# Afrikaanse Ope Bybel

English gloss: Afrikaans Open Bible

Label: **AI-assisted, reviewed by Christo**

## English

Afrikaanse Ope Bybel (Afrikaans Open Bible) is an open, AI-assisted modern Afrikaans Bible translation from the public-domain Berean Standard Bible (BSB), the Majority Standard Bible (MSB), and the Hebrew and Greek behind them.

**Status: PILOT.** Johannes 1:1 has been reviewed by Christo. Every other drafted verse is still an unreviewed AI draft. This text is not for publication or liturgical use.

### Sources

- Berean Standard Bible (BSB), public domain
- Majority Standard Bible (MSB), public domain
- Hebrew (Westminster Leningrad Codex / WLC) and Greek via the Berean translation tables

No copyrighted Afrikaans translation was used as a source or as a phrasing reference.

### Verse status

Each verse carries one status:

- **ai-draft** — AI-assisted draft; not yet reviewed
- **reviewed-by-christo** — reviewed by Christo
- **disputed-footnoted** — a textual variant from the BSB or MSB is recorded in a footnote

### Licence

CC0 1.0 Universal, matching the BSB and MSB. See `LICENSE`.

### Layout

One Markdown file per book in `books/`, with matching JSON in `data/`.

Books so far: all 66 books have chapter 1 verse 1. Obadja (21 verses) and 2 Johannes (13 verses) are drafted in full. The other books currently contain only 1:1.

Contributions and corrections are welcome via issues.

### Progress

A static progress page is in `index.html` and reads `progress.json`. After this branch is on `main`, enable GitHub Pages under Settings → Pages → Deploy from branch → `main` / root.

Rebuild the figures with:

```
python3 scripts/build_progress.py --bsb path/to/bsb.txt
```

If `data/canon.json` already exists, `python3 scripts/build_progress.py` is enough. The script reads every book file in `data/`, recounts drafted, reviewed, and disputed verses, and writes `progress.json`.

## Afrikaans

Afrikaanse Ope Bybel is ’n oop, KI-ondersteunde moderne Afrikaanse Bybelvertaling uit die Berean Standard Bible (BSB) en die Majority Standard Bible (MSB), albei in die publieke domein, en uit die Hebreeus en Grieks daaragter.

**Status: LOODS.** Johannes 1:1 is nagegaan deur Christo. Elke ander konsepvers is nog ’n onnagegaande KI-konsep. Hierdie teks is nie vir publikasie of liturgiese gebruik nie.

Etiket: **AI-assisted, reviewed by Christo** (Afrikaans: **AI-ondersteun, nagegaan deur Christo**)

### Bronne

- Berean Standard Bible (BSB), publieke domein
- Majority Standard Bible (MSB), publieke domein
- Hebreeus (Westminster Leningrad Codex / WLC) en Grieks via die Berean-vertaaltabelle

Geen auteursregtelik beskermde Afrikaanse vertaling is as bron of as formuleringsverwysing gebruik nie.

### Versstatus

Elke vers het een status:

- **ai-draft** — KI-ondersteunde konsep; nog nie nagegaan nie
- **reviewed-by-christo** — nagegaan deur Christo
- **disputed-footnoted** — ’n teksvariant uit die BSB of MSB word in ’n voetnoot vermeld

### Lisensie

CC0 1.0 Universal, dieselfde as die BSB en MSB. Sien `LICENSE`.

### Uitleg

Een Markdown-lêer per boek in `books/`, met ooreenstemmende JSON in `data/`.

Boeke tot dusver: al 66 boeke het hoofstuk 1 vers 1. Obadja (21 verse) en 2 Johannes (13 verse) is volledig in konsep. Die ander boeke het tans net 1:1.

Bydraes en korreksies is welkom via issues.

### Vordering

’n Statiese vorderingsblad is in `index.html` en lees `progress.json`. Nadat hierdie tak op `main` is, skakel GitHub Pages aan onder Settings → Pages → Deploy from branch → `main` / root.

Herbou die syfers met:

```
python3 scripts/build_progress.py --bsb path/to/bsb.txt
```

As `data/canon.json` reeds bestaan, is `python3 scripts/build_progress.py` genoeg. Die skrip lees elke boeklêer in `data/`, tel konsep-, nagegaande en betwiste verse, en skryf `progress.json`.
