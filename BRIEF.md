# Brief for a translator or reviewer of Bacher, *Die Agada der palästinensischen Amoräer*

J = the folder that holds this repository and its neighbors, W = this repository, IMG = the page images in full size: the paths are in `LOCAL.md` (not in git).

Read first, in full: `J\openseforim-kit\docs\TRANSLATION-RULES.md`; `J\openseforim-kit\docs\agent-rules\` COMMON.md, TRANSLATE.md, SCAN-CHECK.md, NOTES.md
(templates: skip the places marked «...»), and for a reviewer REVIEW.md; and in `J\krauss-archaeologie\BRIEF.md` the table "Natural English prose".
Where this file differs, this file wins.

**The English must read as if a scholar had written it for a popular audience of today** (owner, 30-Dec-2026): the section "Natural prose, exact terms" of TRANSLATION-RULES.md, with its table:
free in the building of the sentence, exact in Bacher's terms and claims.
Bacher's sentences are longer and more winding than Krauss's. Change the order and cut the long sentence; do not change the words much. The owner approved Hillel in this form.
The model is the first book, *Die Agada der Tannaiten*, complete since 31-Dec-2026: `J\bacher-tannaiten\data\entries\` (= TAN). Read the text rows of `TAN\hiyya` and `TAN\bar-kappara-2` beside the German before you begin: the same author, the same form, and the teachers of the first Amoraim.

The book collects the aggadah of the Amoraim of the Land of Israel, sage by sage, in scholarly German prose, with learned notes at the foot of each page (vol. I, 1892; vol. II, 1896; vol. III, 1899).

## Files

- Piece: `W\data\pieces\<slug>.<k>.json`: rows with "de"; fill "en". A row is a sentence of the text, or one whole note. Never change "de".
- Corrections of the German: `<slug>.<k>.doubts.json` (form: COMMON.md). Translator's notes: `<slug>.<k>.tn.json`, call `{tn:a}` in the English.
- Scans, full size: `IMG\v1-pNNN.jpg`, `v2-pNNN.jpg`, `v3-pNNN.jpg` (NNN = printed page). Enlarge: `cd W`, then
  `timeout 100 py -3.13 -I -m oskit.pagework view <own folder> <image> [--y 40-46 --zoom 3] </dev/null`. The tool can cut off the first or last letters of the lines and the
  last lines of a page: then open the whole JPG.
- Own folder for all temporary files: `W\data\pieces\w\<slug>\` (reviewer: `<slug>-review`).

## The marks

| In the German | In the English |
|---|---|
| `^{7_4})` the call of note 4 of p. 7 | the same mark, at the word where it belongs in English |
| `[p. 7]` a printed page begins | the same, before the English of the first words of that page |
| `<a r="here:7_4">S. 7, Anm. 4</a>` | `<a r="here:7_4">p. 7, note 4</a>`. A reference to a note of this volume that has no tag in the German ("Vgl. Anm. 1", "S. 9, Anm. 2") gets the tag in the English |
| `<abbr t="...">Weiß</abbr>` | the name or short title without the tag: Weiss, vol. I, p. 165 |
| `<i>Akiba</i>` spaced type for names | normal letters for a name of a person; `<i>` stays where the word is stressed or is a title |
| `<b>I. Hillel.</b>` | `<b>I. Hillel</b>`; the English names of the chapters are in `W\data\plan.json` |

The build makes the links to Sefaria from the words of the English reference; write no `<a r="...">` for them. Exception: a short form behind another reference
("46a", "8:3") gets the tag with the full address: `<a r="Pesachim 70b">70b</a>`.

## References: the form of the English

| German | English |
|---|---|
| Sabb. 31a; b. Sukka 53a; Pesachim 70 b; Beza; Erubin; Baba bathra | Bavli Shabbat 31a; Bavli Sukkah 53a; Bavli Pesachim 70b; Beitzah; Eruvin; Bava Batra. In a row of references "Bavli" stands once |
| j. Berach. 14 b | Yerushalmi Berakhot 14b (leaf and column, as Bacher gives them). Where you find the place, the tag has the chapter and halakhah: `<a r="Jerusalem Talmud Berakhot 9:5">Yerushalmi Berakhot 14b</a>` |
| M. Baba Kamma 1, 2; Aboth 1, 13 | Mishnah Bava Kamma 1:2; Mishnah Avot 1:13 |
| Tos. Sukka 4, 3; Tosefta Sanh. c. 7, Ende | Tosefta Sukkah 4:3; Tosefta Sanhedrin, end of ch. 7 |
| Mechiltha z. St. (29 b); Sifrâ; Sifrê § 203, zu Deut. 20, 20; Sifrê zuta | *Mekhilta* on the verse (29b); Sifra; Sifrei Deuteronomy § 203, on Deuteronomy 20:20; Sifrei Zuta. The leaves of the *Mekhilta* are those of Friedmann's edition |
| Gen. rabba c. 24; Lev. r. c. 34; Koh. r. zu 7, 8 | Genesis Rabbah, ch. 24; Leviticus Rabbah, ch. 34; Ecclesiastes Rabbah on 7:8 |
| Aboth di R. Nathan c. 26 (ed. Schechter p. 53) | Avot de-Rabbi Natan, ch. 26 (ed. Schechter, p. 53). Bacher's "second version" is version B, a separate text on Sefaria and on disk ("Avot DeRabbi Natan, Recension B"): look there, and give its reference the tag with that address |
| Jalkut zu Prov. 11, 17, §. 961 | Yalkut Shimoni on Proverbs 11:17, § 961 |
| Lev. 19, 18; Koheleth 3, 4; I Sam. 28, 19 | Leviticus 19:18; Ecclesiastes 3:4; 1 Samuel 28:19. The names of the biblical books are written out |
| Bar.; Baraitha; Tossafoth; Raschi; Aruch, Art. פה I | baraita; Tosafot; Rashi; the *Arukh*, entry פה I |
| S. (page); S. (= siehe); Vgl.; l. l.; z. St.; s. v.; A. / Anm.; f., ff. | p.; see; cf.; loc. cit.; on the passage; s.v.; note; f., ff. |
| oben S. 24; s. II, 157, 3 | p. 24 above; see vol. II, p. 157, note 3 |
| Die Agada der Tannaiten (Ag. d. T., Ag. d. Tann.) I, 24, 3 | *Die Agada der Tannaiten*, vol. I, p. 24, note 3 |
| oben I, 24; s. I, 24, 3 (in vol. II or III: another volume of this work) | see vol. I, p. 24, note 3 |
| Die Agada der babylonischen Amoräer (Ag. d. bab. Am.) 45 | *Die Agada der babylonischen Amoräer*, p. 45 |

A wrong number in the print: the right one, with the printed one behind it: `Leviticus 1:5 [print: 1:6]`, only for a proved slip.

## Names and terms

- Names of the sages: `W\data\plan.json` ("en"). "b." is written out: "ben". Shimon (not Simeon, Simon), Yose, Judah, Akiva, Ishmael, Eleazar, Eliezer, Joshua, Gamaliel, Ḥanina, Ḥananiah, Yoḥanan, Judah ben Shimon (the Amora), Isaac (also the aggadist Jizchak), Jacob,
  Shemaiah, Avtalion, Bene Betera (the family), Ben Bag Bag, Ben Hé Hé, Rav (Amora), Samuel. Bacher leaves out the title "R."; the English does too.
- Agada, agadisch → aggadah, aggadic; Halacha, halachisch → halakhah, halakhic; Midrasch → midrash; Schriftausleger → interpreter of Scripture; Schriftdeutung, Schriftauslegung → interpretation of
  Scripture; Traditionslitteratur → rabbinic literature; Tradition, Ueberlieferung → tradition; Tradent → tradent; Satz, Ausspruch, Spruch, Sentenz → saying (Spruch, Sentenz also "maxim"); Gesetzeslehrer → teacher of the law; Controverse →
  dispute (owner, 30-Dec-2026: not "controversy"); Deduktionsregeln, Maaße, Normen → rules, "measures" (*middot*), norms; Bibelsatz → biblical verse; Belegstelle → proof text; Gleichniß → parable; Lehrhaus → study house.
- "Gottesname" → the divine name; "Heide" → Gentile, "Heidenthum" → paganism or the Gentile world by the context; "Volksgenosse" → fellow Jew by the context; "Proselyt" → convert.
- **Bible verses:** translate Bacher's German sense in modern English; where the argument turns on a word of the Hebrew, that word must be visible in the English.
- **Hebrew, Aramaic and Greek** stay in their letters. A quotation of two words or more gets its English in square brackets behind it when Bacher does not translate it in the text or the note. A single
  word gets a gloss the first time when the sentence does not give its sense. The page shows the transliteration of Greek by itself.
- Titles of modern books stay in their language, in italics.

## The scan check

Measured on 12 pages (30-Dec-2026): 0.2% of the words have a small difference, nearly all in Hebrew, most of them in pointed words. So read the German once against the scan, and every Hebrew and Greek word
letter by letter: double yod (בריתו / ברייתו), the place of gershayim, vowel points, letters that are alike, the order of Hebrew words at a line end, `:` and `;`. The transcription sometimes corrects a small slip
of the type silently (zn → zu, anf → auf): leave it so, and write a doubt without a fix. A misprint that the transcription has kept stays in the German; the English has the right form. Each `[?]` must be settled or kept with a doubt.

**Bacher's own corrections** stand at the end of each volume (I, pp. 571–573; II, p. 545; III, pp. 801–802): `W\data\pieces\w\additions.md`. The German stays as printed, the English has the corrected form, with a translator's note only where the sense changes.
**In notes too (owner, 31-Dec-2026):** a new statement or reference of these lists stands at the end of the note it belongs to as `[Bacher's addition: …]`; a correction that changes the sense is marked `[corrected by Bacher; print: …]`; a plain misprint has no mark.

## Rules for every agent

Python only from a script file (`py -3.13 -I file </dev/null` with `timeout`; scripts of this repo without `-I`). Never `py -`, `py -c`, a heredoc into python, or `--version`: they hang for hours. No network, no
git, no merge, no build. Touch only the files of your piece; leave nothing running. A denied tool call is not done another way: report it. References: `py -3.13 -I "J\tools\corpus_find.py" "<words>" [--in Bavli]`
or `--batch <file>` (at most 20 lines in one call). A work that is not on disk goes under "Works needed on disk" in the report; never cite it from memory.

Zero errors at the end: `cd W`, `py -3.13 scripts/pieces.py check <piece>`; read every warning.

## Settled terms and findings of earlier pieces (added by the coordinator)

- Lehre = "Torah" or "the Jewish teaching" by the context; Maaße = "measures" (*middot*); Nächster = neighbor; Volksgenosse = fellow Jew; Nebenmensch = fellow human being; Sentenz = maxim; Satz = saying.
- Exodus 20:24 of the German is 20:21 in Sefaria's count: the English keeps Bacher's number, the tag has Sefaria's address.
- Bacher's Mishnah Avot 1:14 and 1:15 are 1:13 and 1:14.
- Sifra tag: `Sifra, Kedoshim, Chapter 4 12` (the section names as in `Sifra.json`).
- An obscure clause is translated, with its doubt in a note; never left out. "Tradent" gets its sense once in each chapter.
- Bacher's idiom "draw in the foot" (כנס רגל) = stay at home; "scatter the foot" (פזר רגל) = go abroad.
- "Sifrei on Deuteronomy 32:25": the verse gets the tag `<a r="Deuteronomy 32:25">`, because the build would read "Sifrei Deuteronomy 32" as § 32.
- babylonisches Idiom → Babylonian dialect; Tautologie → tautology; epochemachend → epoch-making; Geheimlehre → esoteric teaching; Echtheit → authenticity; Anekdote → anecdote.
- Owner's terms from the other German works: Hagiographen → the Ketuvim (never "Hagiographa"); Lehre, Gesetz (the Pentateuch) → the Torah; Laubhüttenfest → Sukkot; Pesach → Passover; Neumond → Rosh Ḥodesh.
- general and particular (*kelal u-ferat*); inclusion and exclusion (*ribbui*, *mi'ut*); religionsphilosophisch → religious-philosophical; Wahlspruch → motto; Parteiungen → factions; Levitical impurity.

## Before you start

- "R." before a name in a quotation stays. Names of sages that are not in `plan.json`: the form that `J\weiss-dor-dor` or `J\frankel-darkhe` uses (search their English).
- Your last message: rows done, result of the check, each correction of the German, references that failed, senses that are not certain, new terms, works needed on disk. Under 250 words.

## For a reviewer

You did not translate the piece. Work in the files of the piece ("en", `.doubts.json`, `.tn.json`); first copy them to your own folder. Never run a script of the translator that writes the piece.

1. Read all the English without the German. A sentence that is stiff, unclear or odd: change its order or cut it, with Bacher's words.
2. Compare each row with the German: lost or added statements, terms that became looser, negations, numbers, who says what, degree of certainty, "here too", "probably", "already".
3. Compare every Hebrew, Aramaic and Greek word and every number with the enlarged scan, and look at each fix.
4. Look up at least 25 references, first those on which a statement depends, and test every place where the translator says that Bacher or the print is wrong, or changed the sense: read the passage first.
5. Translator's notes: needed, right, one or two sentences? Take out the others.
6. `py -3.13 scripts/pieces.py check <piece>`: 0 errors; `merge <slug> --dry` fits. Report under 200 words: rows changed, the weightiest changes, what stays uncertain, points for all translators.
- Before you write "not found", read the segments after the hit too.
- Nakdimon ben Gurion (where Bacher writes Nikodemos, at the first place: Nakdimon (Nicodemus) ben Gurion); Shimon ben Gurion; Abba Saul; Akko, not Acre.
- der Ewige → the Eternal (also in Bible verses, as Bacher has it); selige Fromme → the pious in bliss; Gaukler (קוביוסטיס) → conjurer.
- Tosefta: use the tag of the Lieberman text ("Tosefta Bava Kamma (Lieberman) 7:2") where its count fits the count of Bacher.
- Tags of the books of Samuel, Kings and Chronicles have Roman numbers: `<a r="I Samuel 2:6">`; the visible words stay "1 Samuel 2:6".
- **A sentence stays in one row** (owner, 30-Dec-2026, on p. 65): when a row of the piece ends inside a sentence ("Die Worte:" | „ihm zu dienen …"), join the two rows, German and English. `py -3.13 scripts/splits.py <slug>` finds such places after the merge.
- **The section headings, one wording for the whole work** (nouns, no full stop at the end; the number stays): Sentenzen. Charakteristische Worte / Aussprüche → Maxims. Characteristic sayings; Sentenzen und Sprüche → Maxims and sayings;
  Das Studium der Lehre / des Gesetzes → The study of the Torah; Das Gebet → Prayer; Die Gebote → The commandments; Israel. Proselyten. Heiden. Judenchristen → Israel. Proselytes. Gentiles. Jewish Christians; Heidenthum →
  Paganism; Polemisches → Polemics; Zu den biblischen Erzählungen und Personen → On biblical stories and persons; Zu den biblischen Geboten → On the biblical commandments; Exegetische Normen → Exegetical norms; Exegetisches →
  Exegesis; Homiletisches → Homiletics; Kosmologisches → Cosmology; Eschatologisches → Eschatology; Messianisches → Messianism; Religionsphilosophisches → Philosophy of religion; Religionsgespräche → Religious disputations;
  Erzählungen und Sagen → Stories and legends; Gleichnisse → Parables; Pseudepigraphisches → Pseudepigrapha.
- the Ten Tribes (capitals).
- "jung" of a text or a source (junge Midraschcompilation, jüngere Quelle) → late, later (the owner left it to us, 30-Dec-2026).
- After the last correction of a piece: `py -3.13 scripts/house.py <piece>`, then `merge` and `splits.py` (the coordinator).
- Direct speech has quotation marks in the English also where Bacher has none.
- T. Rufus (the Roman governor in the stories of Akiva) → Turnus Rufus.
- Schlußfolgerung (a method of exegesis) → inference.
- Patriarch (the Nasi: Gamaliel, Judah I) → capital P (owner, 30-Dec-2026); the biblical patriarchs → small p. "The Modi'ite", with the apostrophe.
- Pronouns for God → small (he, his), except "blessed be He" and where the word is a name ("Him who spoke and the world came into being").
- Ishmael's "13 Regeln" → the Thirteen Rules. Die Schrift / die Tora spricht in der Sprache der Menschen → Scripture / the Torah speaks in the language of human beings.
- Pappos → Pappus (Pappus ben Judah). Papias is another person.
- Jochanan der Sandalenmacher → Yoḥanan ha-Sandlar.
- Trieb (yetzer) → inclination. Minim: roman, capital, "the Minim".
- A reference to another volume of this work or to the *Tannaiten* gets no tag: the build makes the link. The numbers for the *Tannaiten* go by its first edition (vol. I, 1884; vol. II, 1890): keep them.
- "unter Tarphons Vorsitze" → "Tarfon presided over ..." / "led by Tarfon" (owner, 31-Dec-2026), not "under Tarfon's presidency". "The presidency" only as the name of the office.
- Stiftszelt → Tent of Meeting; Stiftshütte → Tabernacle (31-Dec-2026).

## Names of the Amoraim (31-Dec-2026)

- `W\data\plan.json` has the names of the chapters. "b." = ben for the sages of the Land of Israel; "bar" where the sources and the usage have it: Ḥiyya bar Abba, Abba bar Kahana, Ḥanina bar Pappa, Samuel bar Isaac, Shimon bar Abba, Pinḥas ben Ḥama,
  Samuel ben Naḥman, Eleazar ben Pedat, Yose ben Zimra, Yose ben Ḥanina, Ḥama ben Ḥanina, Shimon ben Lakish (not "Resh Lakish", except where Bacher quotes the name), Shimon ben Yehotzadak, Judah ben Simon (Bacher: Jehuda b. Simon, b. Pazzi; his father is the Amora Simon), Joshua ben Levi, Joshua of Sikhnin.
- Jochanan → Yoḥanan; Jannai → Yannai; Hoschaja → Hoshaya; Abahu → Abbahu; Jizchak → Isaac; Simon (vol. II, ch. VII) → Simon (the Amora called רבי סימון; not Shimon); Zeïra → Zeira; Chelbo → Ḥelbo; Aibo → Aivu; Chanin → Ḥanin; Jirmeja → Jeremiah;
  Acha → Aḥa; Jona → Jonah; Judan → Yudan; Berechja → Berekhiah; Abin → Avin; Azarja → Azariah; Tanchuma → Tanḥuma; Chizkija → Hezekiah; Jehuda Nesia → Judah Nesiah; Jehuda II. → Judah II; Rab → Rav; Schela → Shela; Nachman → Naḥman.
- Prooemien → proems; Gruppensätze → grouped sayings; Agadische Kühnheiten → bold aggadic sayings; Etymologisches → Etymology; Halachische Exegese → Halakhic exegesis; Die Völker, die Weltreiche → The nations, the world empires; Götzendienst → Idolatry;
  Gott und Welt → God and the world. "Agadist" → aggadist; "Schulhaupt" → head of the school; "Meturgeman" → meturgeman (the interpreter in the synagogue).
- palästinensisch (Amoräer, Schulen, Gelehrte) → "of the Land of Israel"; in short references "the Amoraim of the Land of Israel", "a tradition from the Land of Israel"; die babylonischen Schulen → the Babylonian schools; der jer. / palästinensische Talmud → the Yerushalmi.
- tradiren, Tradent → to transmit, transmitter ("X transmits in the name of Y"); Autor → author (of a saying); Controverse → dispute; Lehrhaus → study house; Synedrium → Sanhedrin; Ordination → ordination; Deutung → interpretation; Anwendung → application;
  Paraphrase → paraphrase; Epigone → epigone only where Bacher means it as a name of the period.
- Schocher tob → Midrash Tehillim (tag `Midrash Tehillim 5:1`); "ed. Buber" stays; Tanchuma B. → Tanḥuma, ed. Buber; Jelamdenu → Yelamdenu; Dikd. Sofrim → *Dikdukei Soferim*; Mebô → Frankel, *Mevo ha-Yerushalmi*.
- Hauslehrer → tutor; ברבי / בירבי → Berabbi; שר הבירה → lord of the castle.
- Fromme → the pious; Gerechte → the righteous. "Palästinensische Juden" → the Jews of the Land of Israel (never "Palestinian").
- "Bavli" stands before the first reference to a leaf in each row or note; Taanit, Sheviit, Meilah without an apostrophe; Chullin, Pesachim (scripts/house.py puts both right).
