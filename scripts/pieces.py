"""The pieces for the translating agents: the kit's `oskit.pieces` on Bacher's *Die Agada der palästinensischen Amoräer* (commands: see the kit).

  py -3.13 scripts/pieces.py plan 3 4             py -3.13 scripts/pieces.py split 3:hillel    (an own section: no --auto; a part: 9@17-28:joshua-ben-levi-2)

A section is a number in Itkin's edition (corpora/bacher-itkin/data/texts/agada-der-palaestinensischen-amoraeer.json, CC BY 4.0): 3 = Yannai; data/layout.json
has the number and the slug of each. What stays of its marks:
  ^{7_4})                          the call of note 4 of p. 7 (the notes of the print begin again with 1 on each page); the page shows "4"
  [p. 7]                           a printed page begins here
  <a r="here:7_4">S. 7, Anm. 4</a> a cross-reference to a note of the same volume
  <abbr t="...">Weiß</abbr>        an abbreviation with its explanation"""
import functools
import json
import re
import sys
from pathlib import Path

from oskit.pieces import Work

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
JUDAICA = [ROOT.parent]
SUP, NOTE = '<sup class="footnote-marker">', '<i class="footnote">'
JOIN = {(3, 8), (6, 13), (5, 23), (9, 22), (11, 4), (11, 13), (11, 117), (12, 5), (12, 57), (24, 48), (27, 20), (28, 26), (28, 29), (28, 43), (28, 75), (29, 58), (30, 10),
        (37, 8), (38, 22), (44, 7), (45, 8), (48, 17), (48, 25), (50, 33), (51, 11), (56, 17), (57, 4), (57, 169), (57, 186), (58, 94)}   # (section, paragraph): the digital text begins a paragraph where only a page begins (no indent on the scan)
DOUBLE = {11: 55, 12: 1, 37: 1, 41: 1, 58: 1}    # section -> first paragraph where "^{205_1}))" of the digital text gets one bracket (before: the pieces have the fix as a doubt)
FRONT = {1: "VII", 22: "V", 36: "VII"}
NOTE_178_6 = "Gen. r. c. 6, Koh. r. zu 3, 2: ר' (נתן) כהן אחוי דר' חייא בר אבא, in der Parallelstelle, j. Sabbath 5 b, bloß ר' כהן אחוי..., ebenso in Esther r. zu 1, 1. Der Name כהן als Personenname kömmt auch sonst vor, häufiger seine aramäische Form כהנא. Das von mir in Klammern gesetzte נתן in Gen. r. scheint aus einer verdorbenen Dittographie des Namens כהן entstanden zu sein. Wäre die Leseart ursprünglich, so müßte es heißen: ר' נתן הכהן. In der That fehlt, wie mir auf Anfrage J. <i>Theodor</i> mittheilt, נתן in den Handschriften, die er zu seiner in Vorbereitung befindlichen Ausgabe des Gen. r. benützt hat."
PAGE = re.compile(r"\[(?:I{2,3}, )?S\. ([\dIVX]+)\]")


def move(out: dict, n: int, words: str, to: str) -> None:
    """The note of section n that has these words, with its call, goes behind the words `to`."""
    k = next(i for i, x in enumerate(out[n]) if words in x)
    a = out[n][k].rindex(SUP, 0, out[n][k].index(words))
    b = out[n][k].index("</i>", out[n][k].index(words)) + 4
    note = out[n][k][a:b]
    out[n][k] = out[n][k][:a] + out[n][k][b:]
    q = [i for i, x in enumerate(out[n]) if to in x]
    assert len(q) == 1, (n, to, q)
    out[n][q[0]] = out[n][q[0]].replace(to, to + note, 1)


@functools.cache
def itkin() -> dict:
    path = next(p for p in (j / "corpora/bacher-itkin/data/texts/agada-der-palaestinensischen-amoraeer.json" for j in JUDAICA) if p.exists())
    out = {i: s for i, s in enumerate(json.loads(path.read_text("utf-8"))["text"], 1)}
    move(out, 45, "Anwendung mir nicht klar geworden", "5. Gleichnisse.</b>")           # p. 205, note 1: no call in the print; the digital text has it at the end of the page
    move(out, 57, "Pesachim 66 b. S. I, 355, 5.", "Himmel hohe Würde bestimmt, wird derselben verlustig.")       # p. 613, note 3: the same
    k = next(i for i, x in enumerate(out[57]) if x.startswith("Bruder <i>Chananja"))                          # p. 565: the print numbers the notes 3, 4 and then 1 to 6
    for n in "34":
        assert out[57][k].count(f"{SUP}{n}</sup>") == 1
        out[57][k] = out[57][k].replace(f"{SUP}{n}</sup>", f"{SUP}{n}b</sup>")
    k = next(i for i, x in enumerate(out[27]) if x.startswith("Ein Bruder Chija b. Abba's hieß <i>Kohen</i>, der einmal"))       # p. 178, note 6: in the print, with no call; the digital text lacks it
    out[27][k] = out[27][k].replace("<i>Kohen</i>", f"<i>Kohen</i>{SUP}6</sup>{NOTE}{NOTE_178_6}</i>", 1)
    return out


def marks(t: str) -> str:
    t = re.sub(r'<a class="aref" data-sref="Agada der palästinensischen Amoräer [^"]*"[^>]*>(S\. (\d+))</a>, Anm\. (\d+)', r'<a r="here:\2_\3">\1, Anm. \3</a>', t)
    t = re.sub(r'<a class="aref"[^>]*>(.*?)</a>', r"\1", t)                 # other links inside Itkin's library
    t = re.sub(r'<abbr class="gab kbib" data-t="([^"]*)">(.*?)</abbr>(\w*)', r'<abbr t="\1">\2\3</abbr>', t)
    t = re.sub(r"<small>\[¹(\d+)\]</small>", r'<e n="\1"></e>', t)
    t = re.sub(r"<small>(\[(?:I{2,3}, )?S\. [\dIVX]+\])</small>", r"\1", t)
    t = PAGE.sub(r"[p. \1]", t)
    t = re.sub(r" (\[p\. \w+\])([,;.:])", r"\2 \1", t)                       # the comma belongs to the page before
    return re.sub(r"\s+", " ", t.replace("<br>", " ")).strip()


def early_pages(t: str, page) -> str:
    """Where the numbers of the notes begin again before the page mark, the digital text has the mark a word too late (pp. 94, 122, 275):
    it goes before the word that has the note."""
    last = 0
    for m in re.finditer(re.escape(SUP) + r"(\d+)</sup>|" + PAGE.pattern, t):
        if m[1] is None:
            last = 0
        elif not m[1].isdigit():
            continue
        elif int(m[1]) <= last:
            mark = next(x for x in re.finditer(r" ?<small>" + PAGE.pattern + "</small>", t[m.end():]))
            word = t.rindex(" ", 0, m.start()) + 1
            a, b = m.end() + mark.start(), m.end() + mark.end()
            return early_pages(t[:word] + mark[0].strip() + " " + t[word:a] + t[b:], page)
        else:
            last = int(m[1])
    return t


def take_notes(t: str, page) -> tuple:
    """The notes stand in the text, behind their numbers, in an <i> that can hold others. -> text, notes, the last page."""
    out, notes, at = [], [], 0
    t = early_pages(t, page)
    for m in re.finditer(re.escape(SUP) + r"(\w+)</sup>", t):
        before = t[at:m.start()]
        page = ([page] + PAGE.findall(before))[-1]
        if not t.startswith(NOTE, m.end()):
            raise SystemExit(f"p. {page}: a call without its note: {m[1]}")
        out.append(before + f"^{{{page}_{m[1]}}})")
        at, depth = m.end(), 0
        for x in re.finditer(r"<i\b[^>]*>|</i>", t[at:]):
            depth += -1 if x[0] == "</i>" else 1
            if not depth:
                notes.append({"marker": f"^{{{page}_{m[1]}}})", "page": int(page), "text": marks(t[at + len(NOTE):at + x.start()])})
                at += x.end()
                break
    out.append(t[at:])
    return marks("".join(out)), notes, ([page] + PAGE.findall(t[at:]))[-1]


def first_page(n: int):
    """The page on which section n begins: the last mark before it, when it has none at its head."""
    head = PAGE.match(re.sub(r"<[^>]+>", "", itkin()[n][0]))
    if head:
        return head[1]
    if n in FRONT:                                                              # a preface: its first page has no mark
        return FRONT[n]
    return next(p[-1] for k in range(n - 1, 0, -1) if (p := PAGE.findall(" ".join(itkin()[k]))))


def single(text: str) -> str:
    """The second bracket behind a note call goes out when no bracket is open: "wird^{205_1}))." -> one bracket."""
    out, last = "", 0
    for m in re.finditer(r"(\^\{\w+\}\))\)", text):
        out += text[last:m.end(1)]
        before = re.sub(r"\^\{\w+\}\)", "", out)
        if before.count("(") > before.count(")"):
            out += ")"
        last = m.end()
    return out + text[last:]


def source(key: str) -> dict:
    main, notes, page = [], [], first_page(int(key))
    for t in itkin()[int(key)]:
        start = page
        text, own, page = take_notes(t, page)
        notes += own
        m = re.match(r"\[p\. (\w+)\] ", text)
        if m:
            start, text = m[1], text[m.end():]
        head = re.fullmatch(r'<b>(?:(?!</b>).)*</b>(?:\^\{\w+\}\)|<e n="\d+"></e>|\s|\.)*', text)
        main.append({"type": "heading" if head else "body", "page": int(start) if start.isdigit() else start, "sec": int(key), "text": text})
    for i in sorted((i for n, i in JOIN if n == int(key)), reverse=True):    # the page goes into the text
        x = main.pop(i - 1)
        main[i - 2]["text"] += f" [p. {x['page']}] {x['text']}"
    for i, x in enumerate(main, 1):
        if int(key) in DOUBLE and i >= DOUBLE[int(key)]:
            x["text"] = single(x["text"])
    return {"main": main, "notes": notes, "meta": {"section": key}}


class Amoraeer(Work):
    # a full stop behind these words ends no sentence
    ABBR = frozenset("""Ab Ag Am Amor Anf Aufl Ausg Bar Bech Ber Berach Berachoth Cap cap Chag Chron citirt Comm Dan Deut Dikd Einl erg Erub Esth Ex Exod Ez Ezech Gen gew
        Gitt Hadd Hebr hebr Hoh Hos Jahrg Jalk Jeb Jebam jer Jer Jerm Jes Jos jerus Jeruschalmi jüd Kap Kel Keth Kid Kidd Kil Klagel Koh Kohel Kön Lev Mal Mas Matth Mech Meg Men
        Mich Midr Mischn Mon Monatsschr mor Ned Nedar Neg Nr Num pal Pes Pesach Pesik Prov Ps Rabb Rosch s.v S Sam Sanh Schebuoth Seb Sabb Sifr Sit Sopher spr st St Sukk
        Taan Tanch Tos Tossaf unt Us v viell Vgl vgl Vorr Z Zach Zeb Zebach z.B d.h a.a.O""".split())


WORK = Amoraeer(ROOT, source, SRC="de", WORDS=4500, CHAPTER=13000, MARK=re.compile(r"\^\{\w+_\w+\}\)"))

if __name__ == "__main__":
    raise SystemExit(WORK.main())
