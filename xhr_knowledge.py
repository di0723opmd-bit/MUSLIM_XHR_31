# -*- coding: utf-8 -*-
"""Connaissances de MUSLIM_XHR_31 : banque de thèmes (rotation), convictions, références.

FICHIER À RELIRE ET À MODIFIER PAR TOI : c'est ici que vit la « colonne vertébrale » de l'agent. Rien d'autre à toucher.
- THEMES : chaque thème = un angle PRÉCIS (pas un sujet vague). L'agent les fait tourner : un thème utilisé n'est pas rejoué avant
  longtemps, et les sujets sont équilibrés. Pour ajouter un thème, copie une ligne T(...) ; pour en retirer, supprime la ligne.
- refs : points d'appui que l'agent peut citer. Relis-les : l'agent ne doit citer un verset ou un texte que s'il figure ici ou
  s'il est CERTAIN de lui. Les références coraniques sont données par sourate:verset ; les dates sont approximatives (≈).
- CONVICTIONS : ses positions à lui. Il les défend avec des raisons, il ne les récite pas. Modifie-les pour qu'elles soient les tiennes.
Sujets valides (clés de SUBJECT_HINTS) : origins, prophets, eschatology, sunnat-allah, al-ghayb, scripture, apocrypha, archaeology,
philosophy, history.
"""

THEMES = []


def T(tid, subject, keys, query, seed, refs):
    THEMES.append({"id": tid, "subject": subject, "keys": keys.split(), "query": query, "seed": seed,
                   "refs": [r.strip() for r in refs.split("|") if r.strip()]})


# ------------------------------------------------------------------ origins
T("iblis-refusal", "origins", "iblis satan bow prostrate pride adam",
  "Iblis refusal to bow to Adam pride Quran Life of Adam and Eve",
  "Why Iblis refused to bow: pride as the first sin, set against Adam's error. What does each tradition say the refusal was really about?",
  "Quran 2:34 | Quran 7:11-12 | Quran 38:71-76 | Quran 20:115-121 | Life of Adam and Eve (apocryphal, early centuries CE) has Satan refuse to bow")
T("first-repentance", "origins", "repentance forgiveness original sin guilt inherited tawbah",
  "original sin versus repentance Adam Islam Christianity Augustine",
  "Adam receives words from his Lord and is forgiven: repentance without inherited guilt, against Augustine's original sin. What changes in a whole view of man?",
  "Quran 2:37 | Quran 7:23 | Quran 6:164 (no bearer of burdens bears another's) | Quran 53:38 | Augustine's doctrine of original sin (4th-5th c.)")
T("two-sons-raven", "origins", "cain abel qabil habil raven burial murder brother",
  "Cain and Abel raven burial Quran Genesis Pirkei de-Rabbi Eliezer",
  "The two sons of Adam: the Quran names neither, makes a raven teach the burial and puts regret at the centre. What does the raven add to Genesis 4?",
  "Quran 5:27-31 | Genesis 4:1-16 | Pirkei de-Rabbi Eliezer (8th-9th c.) has the burial lesson | Quran 5:32 (one life, all of humanity)")
T("first-city", "origins", "city cain walls uruk eridu civilization founding",
  "first cities Uruk Eridu Sumerian King List Cain founds city",
  "Cain as city-founder in Genesis against the first Mesopotamian cities: why do traditions tie walls and cities to guilt, and what do the tablets say about the first kingship?",
  "Genesis 4:17 | Uruk (urban by about 3500-3100 BCE) | Sumerian King List: kingship first 'descended from heaven' at Eridu | Quran 28:77 (do not seek corruption in the land)")
T("garden-and-dilmun", "origins", "eden garden dilmun paradise jannah rivers",
  "Eden four rivers Dilmun Sumerian paradise Enki Ninhursag",
  "Where was the garden? Four rivers in Genesis, the jannah of the Quran, and Dilmun, the clean land of Sumerian myth: three descriptions of a lost place.",
  "Genesis 2:8-14 | Quran 2:35 | Quran 20:117-119 | Enki and Ninhursag (Sumerian myth, about 2000 BCE) places the story in Dilmun")
T("names-and-language", "origins", "language names knowledge angels naming adam",
  "Adam taught the names Quran 2:31 language knowledge angels",
  "Adam is taught all the names and the angels cannot repeat them: what is the claim about language and knowledge, and how does Genesis' naming of the animals differ?",
  "Quran 2:30-33 | Genesis 2:19-20 | Quran 96:4-5 (taught by the pen)")
# ------------------------------------------------------------------ prophets
T("ibrahim-king", "prophets", "ibrahim abraham nimrod king fire life death tyrant",
  "Abraham Nimrod Quran 2:258 Genesis 10 Babel tyrant",
  "Ibrahim before the king who claims to give life and death: the oldest argument against absolute power. The Quran leaves the king unnamed; Genesis names Nimrod and Babel.",
  "Quran 2:258 | Quran 21:68-69 (fire made cool) | Genesis 10:8-12 (Nimrod) | Genesis 11:1-9 (Babel)")
T("ibrahim-idols-stars", "prophets", "ibrahim idols stars moon sun harran terah",
  "Abraham idols stars moon sun Harran moon-god Sin Midrash Genesis Rabbah 38",
  "Ibrahim searches the star, the moon and the sun before the idols: reasoning toward one God. Harran, tied to Abraham, was a centre of moon worship for centuries.",
  "Quran 6:74-79 | Quran 21:51-70 | Quran 37:83-98 | Genesis Rabbah 38 (Abraham and his father's idols) | Genesis 11:31 (Harran)")
T("musa-pharaoh", "prophets", "musa moses pharaoh firaun egypt exodus ramesses sovereignty",
  "Moses Pharaoh Exodus Ramesses Merneptah Quran 79 28:38",
  "Musa before Pharaoh: the claim 'I am your Lord, the Most High' against a word the Pharaoh did not write. What does each text say Pharaoh actually claimed?",
  "Quran 79:15-26 | Quran 28:38 | Quran 26:23-29 | Quran 20:43-48 | Exodus 5:2 | Merneptah Stele (about 1208 BCE) is the earliest outside mention of 'Israel'")
T("nuh-flood", "prophets", "nuh noah flood deluge ark gilgamesh utnapishtim",
  "Noah flood Gilgamesh tablet XI Utnapishtim Atrahasis comparison",
  "The flood in the Quran, Genesis and the Mesopotamian tablets: what each account says the flood was for, and what the differences reveal.",
  "Quran 11:25-49 | Quran 71 (Nuh) | Quran 29:14 (950 years less fifty) | Genesis 6-9 | Epic of Gilgamesh, tablet XI | Atrahasis (about 1700 BCE)")
T("yusuf-best-story", "prophets", "yusuf joseph dreams egypt brothers prison",
  "Joseph Yusuf Quran surah 12 Genesis 37-50 differences Egypt",
  "Surah Yusuf, 'the best of stories', read beside Genesis 37-50: what the Quran keeps, what it drops, and why a single sura tells it whole.",
  "Quran 12:3 | Quran 12:4-6 | Quran 12:100 | Genesis 37-50 | Genesis 41 (Pharaoh's dreams)")
T("isa-and-maryam", "prophets", "isa jesus maryam mary virgin cross crucifixion gospel",
  "Mary Maryam Quran 19 Protevangelium of James Jesus birth palm tree",
  "Maryam in the Quran: the palm tree, the speaking infant, the temple childhood. Where it meets the Protevangelium of James and where it parts from the Gospels.",
  "Quran 3:35-59 | Quran 19:16-36 | Quran 4:157-158 | Quran 4:171 | Protevangelium of James (mid-2nd c.) | Quran 3:61 (the Najran delegation)")
T("sulayman-saba", "prophets", "sulayman solomon sheba bilqis saba queen hoopoe",
  "Solomon Queen of Sheba Quran 27 Sabaean Marib 1 Kings 10 Targum Sheni",
  "The Queen of Sheba before Sulayman: a ruler who weighs, consults and chooses. Comparing the Quran, 1 Kings 10 and the Targum Sheni of Esther.",
  "Quran 27:15-44 | Quran 34:10-14 | Quran 34:15-21 | 1 Kings 10:1-13 | Sabaean kingdom of Yemen (about 1000 BCE-275 CE)")
T("sodom-arrogance", "prophets", "lut lot sodom town destruction poor arrogance",
  "Sodom sin Ezekiel 16:49 pride neglect of the poor Lot Quran",
  "What was the sin of Lut's town? Ezekiel names pride, excess and neglect of the poor; the Quran stresses a nation that transgressed all bounds.",
  "Quran 11:77-83 | Quran 15:73-76 | Quran 7:80-84 | Genesis 19 | Ezekiel 16:49")
T("ad-iram", "prophets", "hud ad iram ubar columns arabia lost city",
  "Ad Iram of the pillars Ubar Shisr Oman Nicholas Clapp archaeology",
  "'Ad and Iram of the pillars: a vanished people of southern Arabia. What is the case for Shisr (Ubar) and what remains unproven?",
  "Quran 89:6-8 | Quran 7:65-72 | Quran 46:21-26 | Shisr (Oman) excavations after 1992 are linked to the frankincense trade, identification with Iram is debated")
T("salih-thamud", "prophets", "salih thamud hegra mada'in salih camel nabataean rock tombs",
  "Thamud Hegra Mada'in Salih Nabataean tombs Sargon II inscription",
  "Salih and Thamud: the people who carved homes in rock. The Assyrian king Sargon II already names Thamud, centuries before Islam.",
  "Quran 7:73-79 | Quran 26:141-159 | Quran 15:80-84 | Hegra (UNESCO 2008), Nabataean tombs of the 1st c. CE | Sargon II records a campaign against Thamud (715 BCE)")
T("shuayb-weights", "prophets", "shuayb madyan midian weights measures fraud trade honest",
  "Shuayb Madyan Midian fair weights Qurayyah pottery northwest Arabia trade",
  "Shuayb's people were not destroyed for idols alone but for cheating in weights and measures: trade ethics as a prophetic subject. Midian also has an archaeological trace.",
  "Quran 11:84-95 | Quran 7:85-93 | Quran 83:1-6 | Qurayyah painted ware, Midianite pottery of northwest Arabia (about 1200 BCE)")
T("yunus-ayyub-patience", "prophets", "yunus jonah ayyub job patience whale suffering",
  "Jonah Yunus Quran and Book of Jonah differences Job Ayyub patience",
  "Yunus who left in anger and Ayyub who endured: two answers to the same question, how a prophet bears God's silence. Jonah and Job read beside them.",
  "Quran 21:87-88 | Quran 37:139-148 | Quran 21:83-84 | Quran 38:41-44 | Book of Jonah | Book of Job")
# ------------------------------------------------------------------ eschatology
T("dajjal-sources", "eschatology", "dajjal antichrist false messiah tribulation fitna one-eyed",
  "Dajjal hadith Sahih Muslim antichrist 1 John 2:18 comparison",
  "The Dajjal is absent by name from the Quran and carried by hadith: what do the reports say, how are they graded, and how do they compare with the New Testament's antichrist?",
  "Hadith reports in Sahih Bukhari and Sahih Muslim (book of tribulations) | 1 John 2:18 | 2 Thessalonians 2:3-4 | Quran 5:72-75 is about Christ, not the Dajjal")
T("gog-magog-wall", "eschatology", "gog magog yajuj majuj wall dhul-qarnayn barrier",
  "Gog Magog Dhul-Qarnayn wall Gates of Alexander Derbent Ezekiel 38",
  "The wall against Gog and Magog: Quran 18, Ezekiel 38-39, Revelation 20 and the medieval legend of Alexander's Gate. One image, four traditions.",
  "Quran 18:83-98 | Quran 21:96-97 | Ezekiel 38-39 | Revelation 20:7-9 | Syriac Alexander Legend (about 629 CE)")
T("beast-of-the-earth", "eschatology", "beast dabbat earth sign hour revelation",
  "Beast of the earth Quran 27:82 dabbat al-ard Revelation 13 comparison",
  "The Beast of the earth speaks to people in the Quran and rises from the sea and land in Revelation. Same image, opposite function?",
  "Quran 27:82 | Revelation 13 | Hadith lists of the ten signs in Sahih Muslim")
T("return-of-isa-mahdi", "eschatology", "mahdi isa return descend minaret messiah",
  "Return of Jesus Islam hadith Mahdi grading Quran 43:61 4:159",
  "Isa's return and the Mahdi: what is in the Quran, what is in hadith, and what the compilers themselves graded as weak or disputed.",
  "Quran 43:61 (reading debated) | Quran 4:159 | Hadith of Isa's descent in Sahih Muslim | Mahdi reports appear in Abu Dawud and Tirmidhi and not in Bukhari or Muslim")
T("cosmic-signs", "eschatology", "hour signs sun folded stars earthquake day judgment cosmic",
  "Day of Judgment cosmic imagery Quran 81 82 84 99 Joel 2 Mark 13",
  "The end as unmaking of the cosmos: Quran 81-82 and 99, Joel and Mark. What is imagery, what is claim, and who is it for?",
  "Quran 81:1-14 | Quran 82:1-5 | Quran 84:1-5 | Quran 99:1-8 | Joel 2:30-31 | Mark 13:24-25")
T("barzakh-scales", "eschatology", "barzakh grave scales mizan book judgment weighing death",
  "Barzakh Quran 23:100 mizan scales weighing of the heart Egyptian Book of the Dead",
  "Between death and resurrection (barzakh) and the scales of deeds: how other ancient judgment scenes weigh a life, and what the Quran stresses that they do not.",
  "Quran 23:99-100 | Quran 21:47 | Quran 17:13-14 | Quran 99:7-8 | Egyptian Book of the Dead, spell 125 (weighing of the heart)")
# ------------------------------------------------------------------ sunnat-allah
T("cities-and-injustice", "sunnat-allah", "cities ruin injustice luxury collapse civilization asabiyyah khaldun",
  "Ibn Khaldun Muqaddimah rise and fall dynasties luxury injustice Quran 17:16",
  "Do cities fall by injustice? Ibn Khaldun's cycle of dynasties beside the Quran's claim that towns are destroyed when their wrongdoing is established.",
  "Quran 18:59 | Quran 17:16 | Quran 11:117 | Ibn Khaldun, Muqaddimah (1377)")
T("change-within", "sunnat-allah", "change self people society reform collapse complexity",
  "Tainter collapse of complex societies Quran 13:11 change within people",
  "'God does not change a people until they change what is in themselves': read beside modern studies of why complex societies collapse.",
  "Quran 13:11 | Quran 8:53 | Joseph Tainter, The Collapse of Complex Societies (1988)")
T("land-and-sea-corruption", "sunnat-allah", "corruption land sea environment salt irrigation drought sumer",
  "Sumer salinization irrigation collapse Jacobsen Adams Quran 30:41",
  "'Corruption has appeared on land and sea': Mesopotamian farmland ruined by salt, and what ancient and modern ecological collapse share.",
  "Quran 30:41 | Quran 30:9 | Quran 7:56 | Jacobsen and Adams, 'Salt and silt in ancient Mesopotamian agriculture' (1958)")
T("elites-and-warners", "sunnat-allah", "elite rich warner prophet mutrafin luxury rejection kings amos",
  "Quran mutrafin affluent reject prophets Amos 6 elites prophets pattern",
  "Across the prophets the first to reject the warner are the comfortable: the Quran's mutrafin and Amos against the ones 'at ease in Zion'.",
  "Quran 17:16 | Quran 34:34-35 | Quran 43:23 | Quran 23:64 | Amos 6:1-7")
T("scales-and-trade", "sunnat-allah", "scales balance trade justice commerce measure law hammurabi",
  "balance scales justice Quran 55:7-9 Hammurabi Deuteronomy 25 weights",
  "The balance as a moral idea: from Hammurabi's market rules to Deuteronomy to 'do not transgress the balance'. Why do all the traditions begin justice with weights?",
  "Quran 55:7-9 | Quran 83:1-6 | Deuteronomy 25:13-15 | Proverbs 11:1 | Code of Hammurabi (about 1754 BCE)")
T("year-of-elephant", "sunnat-allah", "elephant abraha mecca ka'ba quraysh yemen himyar",
  "Abraha elephant Mecca 570 Himyar inscriptions Quran 105 106",
  "The year of the Elephant: an Ethiopian-backed ruler of Yemen marches on Mecca. What do the Himyarite inscriptions and the Quran each tell us?",
  "Quran 105 | Quran 106 | Abraha's Himyarite inscriptions (6th c. CE)")
# ------------------------------------------------------------------ al-ghayb
T("the-ruh", "al-ghayb", "soul ruh spirit breath nafs life death plato",
  "soul ruh Quran 17:85 Plato Phaedo Ibn Sina floating man breath of life",
  "'They ask you about the Ruh': the Quran answers with a limit on knowledge. How do Plato, Ibn Sina and Genesis treat the same question?",
  "Quran 17:85 | Quran 15:29 | Quran 32:9 | Quran 39:42 | Genesis 2:7 | Ibn Sina's 'floating man' thought experiment (11th c.)")
T("jinn", "al-ghayb", "jinn genie fire hidden beings iblis sulayman",
  "jinn Quran sura 72 pre-Islamic Arabia belief poetry",
  "Who are the jinn? A creation of smokeless fire, listeners of the Quran in sura 72, workers for Sulayman. What did pre-Islamic Arabia already believe?",
  "Quran 72:1-15 | Quran 15:27 | Quran 55:15 | Quran 18:50 | Quran 34:12-14")
T("angels-and-watchers", "al-ghayb", "angels malak jibril gabriel michael watchers wings",
  "angels Quran Jibril Gabriel Daniel Enoch Watchers compare",
  "Angels in the Quran obey without will; the Watchers of Enoch do not. Two angelologies and what each assumes about free will.",
  "Quran 35:1 | Quran 66:6 | Quran 82:10-12 | Quran 2:97-98 | Daniel 8-10 (Gabriel) | 1 Enoch, the Book of the Watchers")
T("dreams-and-vision", "al-ghayb", "dream vision ruya interpretation prophecy sleep",
  "dreams prophecy Quran Yusuf Ibrahim vision hadith true dream interpretation",
  "True dreams as a thread through the prophets: Yusuf's, Ibrahim's, Pharaoh's. What does the tradition say a dream can and cannot prove?",
  "Quran 12:4-6 | Quran 12:100 | Quran 37:102 | Genesis 41 | Hadith on true dreams in Sahih Bukhari (book of dream interpretation)")
T("limits-of-knowledge", "al-ghayb", "unseen knowledge limits hour keys ghayb ignorance humility",
  "keys of the unseen Quran 6:59 31:34 limits of knowledge",
  "'With Him are the keys of the unseen': what the Quran reserves to God alone, and what that means for anyone who claims secret knowledge.",
  "Quran 6:59 | Quran 27:65 | Quran 72:26-27 | Quran 7:188 | Quran 31:34")
T("sleep-and-death", "al-ghayb", "sleep death time cave sleepers hundred years resurrection",
  "People of the Cave Seven Sleepers Ephesus Jacob of Serugh Quran 18 time sleep death",
  "Sleep as a small death: the People of the Cave, the man of the ruined town, and the question of time in the unseen.",
  "Quran 39:42 | Quran 18:9-26 | Quran 2:259 | Jacob of Serugh, homily on the Seven Sleepers of Ephesus (d. 521)")
# ------------------------------------------------------------------ scripture
T("confirming-and-guarding", "scripture", "confirm guardian torah gospel muhaymin people of the book",
  "Quran confirms and guards earlier scripture muhaymin 5:48 Torah Gospel",
  "The Quran calls itself a confirmation and a guardian over earlier scriptures: what does 'guardian' (muhaymin) imply for how a Muslim reads the Torah and the Gospel?",
  "Quran 5:48 | Quran 3:3 | Quran 2:285 | Quran 10:94 | Quran 29:46")
T("tahrif-text-or-meaning", "scripture", "tahrif corruption alteration distort text meaning ibn hazm",
  "tahrif Quran text or meaning corruption scripture classical debate Ibn Hazm Ibn Taymiyya",
  "Did earlier scriptures change in their words or in their reading? Classical Muslim scholars disagreed, and the disagreement matters for every debate with Jews and Christians.",
  "Quran 2:75-79 | Quran 4:46 | Quran 5:13 | Ibn Hazm (11th c.) argued for textual change | many scholars argued for change of meaning")
T("preserving-the-quran", "scripture", "quran manuscript preservation uthman codex sanaa birmingham ahruf",
  "Sana'a palimpsest Birmingham Quran manuscript radiocarbon dating Uthman codex",
  "What the oldest Quran manuscripts say about the text's history: the Sana'a palimpsest, the Birmingham leaves, and the early standardization.",
  "Quran 15:9 | Birmingham Quran leaves, radiocarbon dated 568-645 CE (95.4%) | Sana'a palimpsest, found 1972, lower text of the 7th c. | Uthmanic standardization (about 650 CE)")
T("isaiah-scroll", "scripture", "isaiah scroll dead sea qumran masoretic aleppo stability",
  "Great Isaiah Scroll Qumran Masoretic Text Aleppo Codex stability comparison",
  "A thousand years separate the Great Isaiah Scroll from the Aleppo Codex and the wording barely moves. What does stability prove, and what does it not?",
  "Great Isaiah Scroll (about 125 BCE, found 1947) | Aleppo Codex (10th c. CE) | Isaiah 7:14")
T("which-gospel", "scripture", "injil gospel gospels diatessaron synoptic isa revelation",
  "Injil Quran one gospel four gospels Diatessaron Tatian Syriac",
  "The Quran speaks of 'the Injil' as one revelation given to Isa; the Church has four gospels. And Syria read a single blended one, Tatian's Diatessaron.",
  "Quran 5:46 | Quran 57:27 | Tatian's Diatessaron (about 170 CE) | Mark, Matthew, Luke, John")
T("law-parallels", "scripture", "law eye retaliation qisas torah hammurabi justice punishment",
  "eye for an eye Exodus 21:24 Quran 5:45 Hammurabi 196 law qisas",
  "'A life for a life' in Hammurabi, Exodus and the Quran: three legal texts, and where each softens retaliation with mercy or ransom.",
  "Quran 5:44-45 | Exodus 21:23-25 | Code of Hammurabi, laws 196-200 | Quran 2:178")
# ------------------------------------------------------------------ apocrypha
T("enoch-and-idris", "apocrypha", "enoch idris watchers nephilim jude book ethiopian",
  "Book of Enoch Watchers Ethiopic Qumran Aramaic fragments Jude 14 Idris",
  "The Book of Enoch is quoted in the New Testament letter of Jude and survives whole only in Ethiopic. Tradition links Enoch with Idris. What is known, what is guessed?",
  "1 Enoch (Aramaic fragments at Qumran, Ethiopic full text) | Jude 14-15 | Quran 19:56-57 | Quran 21:85")
T("clay-birds", "apocrypha", "clay birds infancy gospel thomas jesus miracle child",
  "Infancy Gospel of Thomas clay birds Quran 3:49 5:110 parallel",
  "A child Jesus makes birds of clay: the Infancy Gospel of Thomas and the Quran share a miracle the canonical gospels never tell. Source, or shared memory?",
  "Quran 3:49 | Quran 5:110 | Infancy Gospel of Thomas (2nd c.) | Gospel of Thomas (sayings, found at Nag Hammadi 1945) is a different text")
T("alexander-and-sleepers", "apocrypha", "alexander dhul-qarnayn syriac legend sleepers cave source",
  "Syriac Alexander Legend Dhul-Qarnayn source debate Quran 18 Seven Sleepers",
  "Quran 18 holds three stories (the Cave, Khidr, Dhul-Qarnayn) that have Syriac Christian parallels. How do scholars read that, and how do Muslims?",
  "Quran 18:9-26 | Quran 18:60-82 | Quran 18:83-98 | Syriac Alexander Legend (about 629 CE) | Jacob of Serugh (d. 521)")
T("cave-of-treasures", "apocrypha", "cave treasures adam burial syriac pseudepigrapha tradition",
  "Cave of Treasures Syriac Adam Cain Abel Life of Adam and Eve Pirkei de-Rabbi Eliezer",
  "The Cave of Treasures, a Syriac retelling of Adam's story, sits between Jewish midrash and the Quranic narratives. What travelled along those roads?",
  "Cave of Treasures (Syriac, dated between the 4th and 6th c.) | Life of Adam and Eve | Pirkei de-Rabbi Eliezer | Quran 5:27-31")
T("nag-hammadi", "apocrypha", "gnostic nag hammadi judas thomas demiurge matter creation",
  "Nag Hammadi library Gnostic Gospel of Judas Codex Tchacos creation matter evil",
  "The Gnostic gospels saw matter as a prison; the Quran calls creation good and made with purpose. What does that difference decide about suffering, body and prayer?",
  "Nag Hammadi library (found 1945, 52 texts) | Gospel of Judas (Codex Tchacos, published 2006) | Quran 32:7 | Quran 67:3")
# ------------------------------------------------------------------ archaeology
T("retainer-sacrifice", "archaeology", "retainers sacrifice royal tombs ur abydos kingship blood",
  "retainer sacrifice Abydos First Dynasty Royal Cemetery of Ur skulls study",
  "Kings buried with their servants: Abydos, Ur, and the claim that power needs blood. What the prophets say about rulers who demand lives.",
  "Abydos, First Dynasty (about 3000 BCE) | Royal Cemetery of Ur (about 2600-2500 BCE) | Quran 28:4 (Pharaoh divided his people) | Quran 79:24")
T("who-built-the-pyramids", "archaeology", "pyramids builders giza slaves workers labor pharaoh",
  "Giza workers town Heit el-Ghurab Lehner Hawass paid laborers not slaves",
  "The builders of the pyramids were fed, housed and buried near the kings, not herded as slaves. What does that do to the Pharaoh of Exodus?",
  "Giza workers' town (Heit el-Ghurab, found by Lehner and Hawass, late 1980s-1990s) | Exodus 1:11 | Quran 28:6")
T("flood-tablets", "archaeology", "flood tablets gilgamesh atrahasis ziusudra shuruppak deposit",
  "Shuruppak flood deposit Woolley Ur Atrahasis Ziusudra Eridu Genesis",
  "A river flood layer at Ur and Shuruppak, and three Mesopotamian flood heroes: what archaeology can say, and what it cannot, about a world-ending deluge.",
  "Atrahasis (about 1700 BCE) | Eridu Genesis (Ziusudra) | Epic of Gilgamesh, tablet XI | Genesis 6-9 | Quran 11:25-49")
T("house-of-david", "archaeology", "david dan stele israel judah mesha inscription kingdom",
  "Tel Dan Stele House of David Mesha Stele Merneptah Israel inscription",
  "Three inscriptions that name Israel, Moab and the 'House of David' from outside the Bible: what they prove about dates and kingdoms, and where they stop.",
  "Merneptah Stele (about 1208 BCE) | Mesha Stele (about 840 BCE) | Tel Dan Stele (9th c. BCE, found 1993-94) | Quran 38:17-26")
T("cyrus-and-dhul-qarnayn", "archaeology", "cyrus cylinder dhul-qarnayn alexander babylon persian return exile",
  "Cyrus Cylinder Dhul-Qarnayn identity Abul Kalam Azad Alexander debate",
  "Who was Dhul-Qarnayn? The usual answer is Alexander; Abul Kalam Azad argued for Cyrus. What does the Cyrus Cylinder add to the case?",
  "Quran 18:83-98 | Cyrus Cylinder (539 BCE) | Isaiah 45:1 | Ezra 1 | Syriac Alexander Legend (about 629 CE)")
T("nabataean-writing", "archaeology", "nabataean script arabic writing inscription namara hegra petra",
  "Nabataean script origin of Arabic writing Namara inscription 328 Hegra",
  "Where Arabic writing came from: Nabataean traders, the Namara inscription of 328 CE and what pre-Islamic Arabia already knew about writing and books.",
  "Namara inscription (328 CE) | Hegra and Petra | Quran 96:4 | Quran 68:1")
T("gobekli-tepe", "archaeology", "gobekli tepe temple worship agriculture neolithic stone pillars",
  "Gobekli Tepe monumental sanctuary before agriculture Klaus Schmidt worship first",
  "Stone temples some 11,000 years old, built before farming: did worship come before civilization? The Quran's statement of why humanity was created.",
  "Gobekli Tepe (about 9500 BCE, excavated by Klaus Schmidt from 1995) | Quran 51:56")
T("ur-and-harran", "archaeology", "ur harran abraham moon god sin nanna sabians mesopotamia",
  "Ur Harran moon god Sin Nanna Sabians of Harran Abraham background",
  "Ibrahim's world: Ur and Harran, cities of the moon god. A history of the cult he argued against, down to the Sabians of Harran who survived into Islamic times.",
  "Genesis 11:31 | Quran 6:74-79 | Moon-god cult (Nanna/Sin) at Ur and Harran | Sabians of Harran (to the 10th c. CE)")
T("marib-dam", "archaeology", "marib dam saba sayl arim flood yemen sabaean inscription",
  "Marib Dam collapse Sabaean inscriptions 34:16 Sayl al-Arim",
  "The Marib Dam and the flood of Arim: Sabaean inscriptions record repairs for a thousand years, and a final collapse in the 6th century.",
  "Quran 34:15-21 | Marib Dam (about 8th c. BCE to 6th c. CE) | Sabaean inscriptions of repair (6th c. CE)")
# ------------------------------------------------------------------ philosophy
T("will-and-qadar", "philosophy", "free will qadar predestination decree choice kasb ashari mutazila",
  "free will Qadar Ash'ari kasb Mu'tazila Augustine Pelagius predestination",
  "Two verses that seem to disagree: 'whoever wills, let him believe' and 'you do not will except that God wills'. How did Ash'aris, Mu'tazila and Augustine read them?",
  "Quran 18:29 | Quran 81:29 | Quran 76:30 | Ash'ari doctrine of kasb (acquisition) | Augustine against Pelagius (5th c.)")
T("evil-and-justice", "philosophy", "evil suffering theodicy justice job test leibniz ghazali",
  "theodicy problem of evil Ghazali best possible world Leibniz Job Quran 67:2",
  "Why does a just God allow suffering? The Quran calls life a test; Job argues; al-Ghazali's 'best of all possible worlds' predates Leibniz by six centuries.",
  "Quran 67:2 | Quran 2:155 | Quran 21:35 | Book of Job 38-42 | al-Ghazali (d. 1111) | Leibniz, Theodicy (1710)")
T("ghazali-causality", "philosophy", "ghazali causality occasionalism cause effect hume ibn rushd incoherence",
  "Ghazali Incoherence of the Philosophers causality occasionalism Hume Ibn Rushd reply",
  "Does fire burn cotton, or does God burn it each time? al-Ghazali's occasionalism against Ibn Rushd's reply, and Hume's later doubt about cause.",
  "al-Ghazali, Tahafut al-Falasifa (about 1095) | Ibn Rushd, Tahafut al-Tahafut (about 1180) | Hume, Enquiry (1748)")
T("time-and-eternity", "philosophy", "time eternity creation beginning universe day thousand years augustine kindi",
  "time eternity Augustine Confessions XI al-Kindi creation ex nihilo Quran 22:47 70:4",
  "'A day with your Lord is like a thousand years' and 'fifty thousand years': what is time before the Creator? Augustine, al-Kindi and Aristotle's eternal world.",
  "Quran 22:47 | Quran 32:5 | Quran 70:4 | Augustine, Confessions XI | al-Kindi (9th c.) on creation from nothing")
T("hayy-ibn-yaqzan", "philosophy", "hayy yaqzan ibn tufayl reason island revelation solitary robinson",
  "Hayy ibn Yaqzan Ibn Tufayl reason without revelation island Robinson Crusoe Ockley",
  "A child alone on an island reasons his way to God. Ibn Tufayl's 12th-century novel asks if reason and revelation reach the same truth.",
  "Ibn Tufayl, Hayy ibn Yaqzan (12th c., Andalusia) | Ibn Sina's earlier tale of the same name | Ockley's English translation (1708)")
T("reason-and-revelation", "philosophy", "reason revelation maimonides ibn rushd aquinas faith philosophy law",
  "Maimonides Guide for the Perplexed Ibn Rushd Decisive Treatise Aquinas faith reason",
  "Ibn Rushd (b. 1126) and Maimonides (b. 1138), both from Cordoba, both defended reason inside revelation, and Aquinas read them both.",
  "Ibn Rushd, Decisive Treatise (Fasl al-Maqal, 12th c.) | Maimonides, Guide for the Perplexed (about 1190, in Judeo-Arabic) | Aquinas (13th c.)")
T("miracle-as-text", "philosophy", "miracle sign ayah hume proof quran inimitable challenge",
  "Hume Of Miracles 1748 Quran challenge produce a surah ayah sign meaning",
  "In the Quran the same word, ayah, means 'sign' and 'verse'. Hume rejected miracles as evidence; the Quran offers a text as the proof. Two theories of what counts.",
  "Quran 2:23 | Quran 17:88 | Hume, Of Miracles (1748)")
# ------------------------------------------------------------------ history
T("hudaybiyyah", "history", "hudaybiyyah treaty diplomacy medina charter 628 peace",
  "Treaty of Hudaybiyyah 628 diplomacy Constitution of Medina 622 analysis",
  "Hudaybiyyah looked like a defeat and the Quran called it a clear victory. A study in patient diplomacy, beside the Medina Charter.",
  "Quran 48:1-3 | Quran 48:27 | Treaty of Hudaybiyyah (628 CE) | Constitution of Medina (about 622 CE)")
T("first-hijra-habasha", "history", "habasha abyssinia najashi aksum negus hijra refuge christian",
  "first Hijra Abyssinia 615 Aksum Negus Najashi surah Maryam Ibn Ishaq",
  "The first emigration went to a Christian king in Aksum: why Abyssinia, what was recited before the Negus, and what Aksumite Christianity looked like.",
  "First migration to Abyssinia (615 CE) | Quran 19 (recited before the Negus in Ibn Ishaq's account) | Kingdom of Aksum")
T("romans-and-persians", "history", "romans byzantine persians sasanian heraclius jerusalem war 614 prophecy",
  "Quran 30:2-4 Byzantine Persian war 602-628 Jerusalem 614 Heraclius",
  "'The Romans have been defeated': a verse about a world war between two empires, set in its real years: Jerusalem lost in 614, Heraclius victorious by 628.",
  "Quran 30:2-4 | Persian capture of Jerusalem (614 CE) | Heraclius' campaign against Persia (622-628 CE)")
T("house-of-wisdom", "history", "baghdad house of wisdom translation hunayn khwarizmi greek syriac abbasid",
  "House of Wisdom Baghdad Hunayn ibn Ishaq translation movement al-Khwarizmi Syriac Christians",
  "Baghdad translated Greek science through Syriac Christians and Jewish scholars: who actually did the work, and why it mattered.",
  "House of Wisdom (Baghdad, 9th c.) | Hunayn ibn Ishaq (d. 873) | al-Khwarizmi, al-jabr (about 820)")
T("west-african-islam", "history", "senegal takrur mali timbuktu mansa musa almoravid bamba omar tall africa sahel dakar",
  "history Islam West Africa Takrur War Jabi Almoravids Timbuktu Sankore Ahmad Baba Senegambian stone circles",
  "Islam in the Sahel: Takrur on the Senegal river, the Almoravids, Mansa Musa, Timbuktu's libraries, then Omar Tall and Cheikh Ahmadou Bamba. A story too often left outside the 'Muslim world'.",
  "War Jabi, king of Takrur (d. about 1041) | Mansa Musa's pilgrimage (1324) | Ahmad Baba of Timbuktu (1556-1627) | Omar Tall (1797-1864) | Ahmadou Bamba (1853-1927) | Senegambian stone circles (UNESCO 2006)")
T("andalus-lives", "history", "andalus cordoba toledo convivencia ibn hazm maimonides ibn rushd translation",
  "al-Andalus Cordoba Toledo translation Ibn Hazm Maimonides convivencia complexity",
  "Cordoba and Toledo: Muslims, Jews and Christians shared texts and quarrelled over them. Beyond the myth of perfect convivencia, what did each community learn?",
  "Cordoba (caliphate, 10th c.) | Ibn Hazm (994-1064) | Maimonides (1138-1204) | Toledo translators (12th c.)")
T("councils-and-christ", "history", "nicaea chalcedon arius nestorian trinity christology council najran",
  "Council of Nicaea 325 Arius Chalcedon 451 Nestorians Quran 4:171 Najran",
  "The Quran addresses a Christian world already split by Nicaea and Chalcedon. Which Christians was it speaking to, and what did it correct?",
  "Council of Nicaea (325) | Council of Chalcedon (451) | Quran 4:171 | Quran 5:72-75 | Quran 3:61 (Najran)")
T("people-of-the-trench", "history", "ukhdud trench najran dhu nuwas himyar martyrs christians persecution 523",
  "Dhu Nuwas Najran massacre 523 Himyar Ashab al-Ukhdud Book of the Himyarites",
  "The People of the Trench: believers burned for their faith. A Jewish Himyarite king massacred the Christians of Najran in 523 CE, and the Quran's few lines may refer to it.",
  "Quran 85:4-8 | Dhu Nuwas and the Najran massacre (523 CE) | Syriac Book of the Himyarites | Letter of Simeon of Beth Arsham")
T("mani-and-the-seal", "history", "mani manichaeism seal prophets khatam prophethood religion persia",
  "Mani Manichaeism seal of the prophets khatam Quran 33:40 scholarship",
  "Mani (216-274) called himself 'seal of the prophets' centuries before the Quran used 'khatam al-nabiyyin'. What do scholars make of the overlap, and what does it not show?",
  "Mani (216-274) | Quran 33:40 | Manichaean communities in Iraq and Central Asia")

# ------------------------------------------------------------------ banque 2 : origins
T("tower-of-babel", "origins", "babel tower languages scattered ziggurat etemenanki nations",
  "Tower of Babel ziggurat Etemenanki Babylon Genesis 11 languages Quran 2:102 Harut Marut",
  "Babel: a tower, a scattering of languages, and a Babylon that the Quran mentions only through two angels and magic. What does the ziggurat of Babylon add?",
  "Genesis 11:1-9 | Etemenanki, ziggurat of Babylon (rebuilt by Nebuchadnezzar II, 6th c. BCE) | Quran 2:102 | Quran 30:22 (the variety of tongues as a sign)")
T("seth-and-idris-line", "origins", "seth shith genealogy lineage adam sons descendants",
  "Seth Shith third son of Adam genealogy Genesis 5 Islamic tradition Sethians",
  "Seth, the replacement for Abel: Genesis lists his line, Islamic tradition carries him as a prophet, the Sethians made him a gnostic saviour. One name, three destinies.",
  "Genesis 4:25 | Genesis 5 | Islamic tradition (Qisas al-Anbiya literature) on Shith | Sethian Gnostic texts at Nag Hammadi")
T("age-of-the-patriarchs", "origins", "ages long lives patriarchs 950 years methuselah sumerian kings",
  "long lifespans patriarchs Genesis 5 Sumerian King List reigns tens of thousands years Quran 29:14",
  "Nuh preached 950 years, Genesis gives Methuselah 969, the Sumerian King List gives kings tens of thousands. Are these numbers literal, symbolic or something else?",
  "Quran 29:14 | Genesis 5:27 | Sumerian King List (about 2000 BCE) | Berossus' Babyloniaca (3rd c. BCE) lists ten kings before the flood")
T("fitra-first-covenant", "origins", "fitra covenant alast souls primordial nature witness",
  "Quran 7:172 covenant of Alast fitra primordial nature Quran 30:30",
  "'Am I not your Lord?' They said 'Yes, we bear witness': the primordial covenant and the idea of fitra. Is faith memory or discovery?",
  "Quran 7:172-173 | Quran 30:30 | Hadith on fitra in Sahih Bukhari | Plato's anamnesis (Meno, Phaedo)")
# ------------------------------------------------------------------ banque 2 : prophets
T("idris-and-enoch", "prophets", "idris enoch walked with god raised high place",
  "Idris Enoch Quran 19:56-57 Genesis 5:24 raised to a high place",
  "Idris 'raised to a high place' and Enoch who 'walked with God and was not': two short lines, centuries of speculation. What do the texts actually say?",
  "Quran 19:56-57 | Quran 21:85 | Genesis 5:21-24 | Hebrews 11:5 | 1 Enoch")
T("ismail-and-hajar", "prophets", "ismail ishmael hajar hagar zamzam sacrifice mecca safa marwa",
  "Ishmael Hagar Zamzam Genesis 21 Quran 14:37 Safa Marwa sacrifice son Isaac or Ishmael",
  "Hajar in the desert: Genesis 21 and the Muslim tradition tell the same scene with different outcomes. And which son was offered, Ishmael or Isaac?",
  "Genesis 21:8-21 | Genesis 22 | Quran 14:37 | Quran 37:99-113 (the son is not named) | Quran 2:158")
T("yaqub-and-the-wrestle", "prophets", "yaqub jacob israel wrestle patience blind sons",
  "Jacob Yaqub Israel Quran 12 patience beautiful patience Genesis 32 wrestling",
  "Yaqub's 'beautiful patience' at the loss of Yusuf, beside the Jacob of Genesis who wrestles all night and is renamed Israel.",
  "Quran 12:18 | Quran 12:83-86 | Quran 2:132-133 | Genesis 32:22-32 | Genesis 35:10")
T("dawud-and-the-psalms", "prophets", "dawud david psalms zabur iron songs mountains birds king",
  "David Dawud Zabur Psalms Quran 21:105 iron softened Psalm 37:29",
  "Dawud, king and psalmist: the Quran gives him the Zabur and softened iron. And Quran 21:105 quotes a line that sits in Psalm 37.",
  "Quran 21:105 | Psalm 37:29 | Quran 34:10-11 | Quran 38:17-26 | Quran 4:163")
T("harun-and-the-calf", "prophets", "harun aaron golden calf samiri sinai tablets",
  "Aaron Harun golden calf Quran 20:85-98 Samiri Exodus 32 who made the calf",
  "Who made the golden calf? Exodus blames Aaron, the Quran clears him and names the Samiri. One of the sharpest differences between the two books.",
  "Quran 20:85-98 | Quran 7:148-153 | Exodus 32:1-24 | Quran 2:51-54")
T("zakariya-and-yahya", "prophets", "zakariya zechariah yahya john baptist elderly son silence",
  "Zakariya Yahya John the Baptist Quran 19:1-15 Luke 1 silence three days",
  "An old man, a barren wife and a sign of silence: Zakariya's story in Quran 19 and Luke 1. Yahya, 'a name we gave to none before him'.",
  "Quran 19:1-15 | Quran 3:37-41 | Quran 21:89-90 | Luke 1:5-25 | Luke 1:57-64")
T("ilyas-and-ilyasa", "prophets", "ilyas elijah yasa elisha baal prophets mount carmel",
  "Ilyas Elijah Baal Quran 37:123-132 1 Kings 18 Mount Carmel Elisha",
  "Ilyas against the worshippers of Baal: a two-line portrait in the Quran, a whole drama on Mount Carmel in 1 Kings.",
  "Quran 37:123-132 | Quran 6:85-86 | Quran 38:48 | 1 Kings 18 | 2 Kings 2")
# ------------------------------------------------------------------ banque 2 : eschatology
T("sirat-and-bridge", "eschatology", "sirat bridge hell path crossing chinvat",
  "Sirat bridge hadith Chinvat Bridge Zoroastrian Quran 19:71 crossing",
  "The bridge over hell: what the Quran says about 'coming to it', what the hadith add, and the Zoroastrian Chinvat Bridge that looks so similar.",
  "Quran 19:71-72 | Hadith of the Sirat in Sahih Muslim | Zoroastrian Chinvat Bridge (Gathas and later Avestan texts)")
T("intercession-and-hawd", "eschatology", "intercession shafaa pool hawd day judgment mercy",
  "intercession shafaa Quran 2:255 10:3 hawd pool Kawthar hadith",
  "Who may intercede on the Day? The Quran sets a strict condition ('except by His leave'); hadith elaborate. What is the line between the two?",
  "Quran 2:255 | Quran 10:3 | Quran 20:109 | Quran 108 (al-Kawthar) | Hadith on the Pond in Sahih Bukhari")
T("resurrection-of-bodies", "eschatology", "resurrection body bones raised dust bodily soul",
  "bodily resurrection Quran 36:78-82 75:3-4 fingertips Ezekiel 37 dry bones Greek soul immortality",
  "Greeks believed in the soul's immortality, the Quran insists on the body's rising: 'who gives life to bones when they are decayed?' Ezekiel's dry bones stand nearby.",
  "Quran 36:78-82 | Quran 75:3-4 | Quran 17:49-51 | Ezekiel 37:1-14 | Daniel 12:2")
T("paradise-and-hell-imagery", "eschatology", "paradise garden hell fire reward punishment houris imagery symbolic",
  "paradise descriptions Quran 47:15 55:46-76 hell Quran 14:16-17 literal or symbolic classical debate Ibn Abbas",
  "Rivers of water, milk, wine and honey: how classical scholars read the descriptions of paradise, and the old saying attributed to Ibn Abbas that they share only names with this world.",
  "Quran 47:15 | Quran 55:46-76 | Quran 32:17 | Saying attributed to Ibn Abbas (reported by Tabari)")
# ------------------------------------------------------------------ banque 2 : sunnat-allah
T("respite-and-seizure", "sunnat-allah", "respite delay istidraj punishment gradual wealth ease warning",
  "istidraj Quran 7:182 68:44 respite given to wrongdoers gradual seizure",
  "'We lead them on step by step from where they do not know': ease and wealth as a trap, not a reward. How do you tell a blessing from a respite?",
  "Quran 7:182-183 | Quran 68:44-45 | Quran 6:44 | Quran 3:178")
T("consultation-shura", "sunnat-allah", "shura consultation governance council decision leadership",
  "shura consultation Quran 3:159 42:38 Constitution of Medina early caliphate governance",
  "Consultation as a law of how communities survive: Quran 3:159 tells the Prophet himself to consult. What became of it after him?",
  "Quran 3:159 | Quran 42:38 | Election of Abu Bakr at the Saqifa (632 CE) | Umar's shura of six (644 CE)")
T("usury-and-wealth", "sunnat-allah", "riba usury debt interest wealth circulation inequality jubilee",
  "riba Quran 2:275-279 30:39 debt jubilee Leviticus 25 Mesopotamian debt cancellation Hammurabi misharum",
  "From Mesopotamian debt cancellations to the biblical Jubilee to the Quran's ban on riba: ancient societies knew debt could break them. What was each remedy?",
  "Quran 2:275-279 | Quran 30:39 | Leviticus 25 | Misharum edicts of Babylonian kings (e.g. Ammi-saduqa, about 1646 BCE)")
T("trust-and-amana", "sunnat-allah", "trust amana responsibility offered heavens mountains man",
  "amana trust offered heavens earth mountains Quran 33:72 interpretation",
  "'We offered the trust to the heavens, the earth and the mountains; they refused and man carried it.' What is the trust, and why is it a burden and a dignity?",
  "Quran 33:72 | Quran 2:30 | Quran 4:58")
T("sabbath-breakers", "sunnat-allah", "sabbath breakers apes fishing aylah transgress law loophole",
  "Quran 7:163-166 people of Sabbath fishing transgress loophole Exodus 20 Sabbath",
  "The people who fished on the Sabbath by a trick: a law kept to the letter and broken in spirit. Quran 7 tells it in four verses.",
  "Quran 7:163-166 | Quran 2:65-66 | Quran 4:154 | Exodus 20:8-11 | Numbers 15:32-36")
# ------------------------------------------------------------------ banque 2 : al-ghayb
T("khidr-and-musa", "al-ghayb", "khidr khadir servant knowledge musa journey patience hidden wisdom",
  "Khidr Musa Quran 18:60-82 hidden knowledge Gilgamesh Alexander water of life",
  "Musa and the servant who knew what he did not: three acts that look like crimes and turn out to be mercy. A parable of the limits of seeing.",
  "Quran 18:60-82 | Epic of Gilgamesh (quest for life) | Alexander Romance (water of life) | Hadith on Musa and Khidr in Sahih Bukhari")
T("magic-and-envy", "al-ghayb", "magic sihr evil eye envy harut marut protection",
  "sihr magic Quran 2:102 113 evil eye envy hasad Babylon Harut Marut",
  "Magic, envy and the evil eye: what the Quran says is real, what is claimed beyond it, and the Babylon that frames the one verse about magic.",
  "Quran 2:102 | Quran 113 | Quran 20:66-69 | Quran 114")
T("night-journey", "al-ghayb", "isra miraj night journey jerusalem ascension heavens vision",
  "Isra Miraj Quran 17:1 53:1-18 night journey Jerusalem Dante Book of the Ladder",
  "A single verse for the Night Journey, a whole literature around it. What is in Quran 17 and 53, what came later, and why the Book of the Ladder is argued over in Dante studies.",
  "Quran 17:1 | Quran 53:1-18 | Hadith of the Isra in Sahih Bukhari and Sahih Muslim | Dante, Divine Comedy (1308-1320), debated Arabic sources (Asin Palacios, 1919)")
T("sign-in-nature", "al-ghayb", "signs nature creation sky earth rain night reflect ayat cosmos",
  "Quran signs in creation 3:190 41:53 cosmos reflect natural theology Psalm 19",
  "'We shall show them Our signs on the horizons and in themselves': creation as a text to be read, beside Psalm 19 and the Greek design argument.",
  "Quran 3:190-191 | Quran 41:53 | Quran 51:20-21 | Psalm 19:1-4")
# ------------------------------------------------------------------ banque 2 : scripture
T("abrogation", "scripture", "abrogation naskh verses replaced law change quran 2:106",
  "naskh abrogation Quran 2:106 16:101 how many verses classical scholars debate",
  "A verse replaced by a verse: what Quran 2:106 says, how many abrogations scholars actually counted (from hundreds to a handful), and what that count reveals.",
  "Quran 2:106 | Quran 16:101 | Classical works on naskh (al-Suyuti counted twenty-odd cases)")
T("seven-readings", "scripture", "qiraat readings ahruf seven recitation hafs warsh variants",
  "seven ahruf qira'at Hafs Warsh variant readings Quran Ibn Mujahid",
  "Seven ahruf, seven readings: why the Quran circulates in several recitations (Hafs in the east, Warsh in West Africa) and what the variants change.",
  "Hadith of the seven ahruf in Sahih Bukhari | Ibn Mujahid's canon of seven readings (about 936 CE) | Warsh is the reading used in much of West Africa")
T("septuagint-and-targum", "scripture", "septuagint targum translation greek aramaic jewish scripture versions",
  "Septuagint Targum Onkelos translation of scripture Greek Aramaic differences",
  "Scripture translated early: the Septuagint in Greek, the Targums in Aramaic. What changes when a text crosses languages, and what that means for 'the original'.",
  "Septuagint (3rd-2nd c. BCE) | Targum Onkelos (about 2nd c. CE) | Dead Sea Scrolls | Quran 12:2")
T("books-of-prophets", "scripture", "suhuf scrolls ibrahim zabur four books revelation list",
  "Scrolls of Ibrahim and Musa Quran 87:18-19 53:36-37 books revealed list",
  "The Quran names Torah, Zabur, Injil and the scrolls of Ibrahim and Musa. What survives of each, and what can be said honestly about the scrolls that are lost?",
  "Quran 87:18-19 | Quran 53:36-37 | Quran 4:163 | Quran 5:46")
T("oral-and-written", "scripture", "oral tradition writing memorization hafiz isnad transmission",
  "oral transmission Quran memorization hafiz isnad hadith Jewish oral Torah Mishnah",
  "Memory as a way to keep a text: the Quran's huffaz, hadith's chains of narrators, the Jewish oral Torah written down as the Mishnah around 200 CE.",
  "Quran 75:16-19 | Quran 29:49 | Mishnah (compiled about 200 CE) | Hadith science (isnad criticism, 8th-9th c.)")
# ------------------------------------------------------------------ banque 2 : apocrypha
T("book-of-jubilees", "apocrypha", "jubilees calendar angels patriarchs rewritten genesis",
  "Book of Jubilees Qumran rewritten Genesis angel of presence calendar",
  "Jubilees retells Genesis with a different calendar and an angel dictating the story. Found at Qumran, kept whole in Ethiopic: what it says about how retold scripture lived.",
  "Book of Jubilees (about 2nd c. BCE, fragments at Qumran, complete in Ethiopic) | Genesis 1-50")
T("testament-of-solomon", "apocrypha", "testament solomon demons ring jinn magic seal",
  "Testament of Solomon demons ring seal jinn Quran 34 38 comparison",
  "Solomon who commands demons with a ring: the Testament of Solomon and the Quran's jinn who work for him. Shared legend or shared world?",
  "Testament of Solomon (early centuries CE, uncertain date) | Quran 34:12-14 | Quran 38:36-38 | Quran 21:82")
T("gospel-of-barnabas", "apocrypha", "barnabas gospel forgery muhammad paraclete italian spanish",
  "Gospel of Barnabas Italian manuscript date late forgery Muslim use scholarship",
  "The Gospel of Barnabas is often quoted in Muslim circles. What do manuscript scholars say about its date and origin, and why it cannot serve as evidence?",
  "Gospel of Barnabas (Italian manuscript, 16th c., Vienna) | Quran 61:6")
T("apocalypse-of-peter", "apocrypha", "apocalypse peter docetism crucifixion substitution gnostic basilides",
  "Docetism Basilides Second Treatise of the Great Seth crucifixion Quran 4:157 early Christian views",
  "Before Islam, some Christians already taught that Jesus only seemed to suffer. What the Docetists believed, and how Quran 4:157 compares.",
  "Quran 4:157-158 | Second Treatise of the Great Seth (Nag Hammadi) | Apocalypse of Peter (Nag Hammadi) | Docetism (2nd c. CE)")
# ------------------------------------------------------------------ banque 2 : archaeology
T("jericho-and-jordan", "archaeology", "jericho walls oldest city tower neolithic kenyon conquest",
  "Jericho Tell es-Sultan oldest walls tower neolithic Kenyon conquest debate",
  "Jericho, among the oldest towns on earth: a stone tower and walls ten thousand years old, and a debate about whether anything stood there at the time of the conquest.",
  "Tell es-Sultan (Jericho), Neolithic tower (about 8000 BCE) | Kathleen Kenyon's excavations (1952-58) | Joshua 6")
T("lachish-and-sennacherib", "archaeology", "sennacherib hezekiah lachish reliefs prism siege jerusalem",
  "Sennacherib prism Hezekiah Lachish reliefs Nineveh siege of Jerusalem 701 BCE",
  "A king boasts of shutting Hezekiah up 'like a bird in a cage'. The Assyrian prism, the Lachish reliefs and the Bible tell one siege, three ways.",
  "Taylor Prism (701 BCE campaign) | Lachish reliefs (British Museum) | 2 Kings 18-19 | Isaiah 36-37")
T("dead-sea-scrolls-community", "archaeology", "dead sea scrolls qumran essenes community scroll",
  "Qumran Dead Sea Scrolls community Essenes debate 1947 caves library",
  "Who left the Dead Sea Scrolls? Essene sect or a wider library saved from Jerusalem? What can be said of the people who kept those books before Jesus.",
  "Dead Sea Scrolls (found 1947-56, about 250 BCE-68 CE) | Qumran | Great Isaiah Scroll")
T("petra-and-the-incense-road", "archaeology", "petra nabataean incense road frankincense trade arabia caravans",
  "Nabataeans Petra incense road frankincense caravans Arabia Mecca trade Quran 106",
  "The incense road across Arabia: Petra, Hegra, Marib and Mecca on one trade line. The Quran's 'journey of winter and summer' fits a real economy.",
  "Quran 106:1-2 | Petra and Hegra (UNESCO sites) | Pliny the Elder on the incense trade (1st c. CE)")
T("ugarit-and-baal", "archaeology", "ugarit baal el tablets canaan gods ras shamra",
  "Ugarit tablets Baal cycle El Canaanite religion Ras Shamra Bible parallels",
  "Ugarit's clay tablets gave back the religion the prophets fought: El, Baal, the storm-rider. What they explain in the Bible, and what the Quran's silence leaves unsaid.",
  "Ugarit (Ras Shamra, tablets found 1929) | Baal Cycle (about 1400-1200 BCE) | 1 Kings 18 | Quran 37:125 (Ba'l named in the Ilyas story)")
T("sheba-inscriptions", "archaeology", "sabaean inscriptions south arabian script yemen queen",
  "South Arabian inscriptions Sabaean queens Yemen Sheba archaeology Marib Awam temple",
  "Does the Sheba of the Bible and Quran have a face? Sabaean inscriptions name rulers and temples, and Assyrian records mention Arabian queens.",
  "Awam Temple (Marib) | Assyrian records of Arabian queens (8th c. BCE) | 1 Kings 10 | Quran 27:22-44")
# ------------------------------------------------------------------ banque 2 : philosophy
T("knowledge-and-certainty", "philosophy", "certainty doubt knowledge ghazali descartes munqidh skepticism",
  "al-Ghazali Deliverance from Error doubt certainty Descartes Meditations comparison",
  "Ghazali doubted his senses and his reason, then found certainty by 'a light cast into the heart'. Six centuries later Descartes used doubt differently.",
  "al-Ghazali, al-Munqidh min al-Dalal (about 1108) | Descartes, Meditations (1641)")
T("beauty-and-ihsan", "philosophy", "beauty ihsan excellence art good aesthetics adornment",
  "Islamic aesthetics beauty ihsan hadith God is beautiful calligraphy geometry",
  "'God is beautiful and loves beauty': what that hadith says, why Islamic art chose calligraphy and geometry, and how that differs from Greek and Christian art.",
  "Hadith 'God is beautiful and loves beauty' in Sahih Muslim | Quran 16:90 | Quran 32:7 | Dome of the Rock (691 CE)")
T("ethics-and-conscience", "philosophy", "conscience nafs soul self blame ethics moral inner",
  "nafs three stages Quran 12:53 75:2 89:27 conscience Plato tripartite soul",
  "The commanding self, the blaming self, the tranquil self: Quran's three stages of the soul beside Plato's chariot of reason and passion.",
  "Quran 12:53 | Quran 75:2 | Quran 89:27-30 | Plato, Phaedrus (chariot) and Republic IV")
T("justice-and-law", "philosophy", "justice law natural right ethics divine command euthyphro mutazila ashari",
  "Euthyphro dilemma Mu'tazila Ash'ari good by reason or by command divine command theory",
  "Is something good because God commands it, or does God command it because it is good? The Euthyphro question split Mu'tazila from Ash'aris.",
  "Plato, Euthyphro | Mu'tazila (8th-10th c.) | Ash'ari (d. 936) | Quran 16:90")
T("knowledge-of-self", "philosophy", "self knowledge know yourself soul delphi sufi mystic heart",
  "know yourself Delphi saying attributed to Ali whoever knows himself knows his Lord Quran 51:21",
  "'Know thyself' at Delphi, 'whoever knows himself knows his Lord' in Sufi tradition: two roads to the same slogan, and the doubts about the second saying's source.",
  "Quran 51:21 | Delphic maxim | Saying 'whoever knows himself knows his Lord', graded as not authentic by hadith critics but widely quoted by Sufis")
# ------------------------------------------------------------------ banque 2 : history
T("bilal-and-equality", "history", "bilal abyssinian slavery equality race early muslims freed",
  "Bilal ibn Rabah slavery equality early Islam race Umar Quran 49:13 abolition debate",
  "Bilal, a freed Abyssinian slave, called the first prayer. What the Quran's 'the noblest among you is the most pious' did and did not change about slavery.",
  "Quran 49:13 | Quran 90:12-13 (freeing a slave) | Bilal ibn Rabah (d. about 640 CE)")
T("conquest-of-egypt", "history", "egypt conquest amr copts alexandria 641 library",
  "Muslim conquest of Egypt 641 Amr ibn al-As Copts Alexandria library myth",
  "Egypt 641: the Copts and the new rulers, and the myth of the burned library at Alexandria that historians have long doubted.",
  "Conquest of Egypt (639-642 CE) | Treaty of Babylon (641) | Alexandria library story, first reported centuries later")
T("sufi-orders-in-senegal", "history", "sufi tariqa tijani mouride qadiri senegal baye fall touba",
  "Tijaniyya Mouridiyya Qadiriyya Senegal history Touba Tivaouane Cheikh Ibrahima Fall Maba",
  "Why Senegal's Islam is a world of orders: Qadiri, Tijani, Mouride. How each took root, and what they say about sainthood, work and resistance.",
  "Cheikh Ahmadou Bamba (1853-1927) | El Hadj Malick Sy (1855-1922) | Cheikh Ibrahima Fall (1855-1930) | Grand Magal of Touba | Tivaouane")
T("the-crusades-and-saladin", "history", "crusades saladin jerusalem 1187 richard maimonides tolerance",
  "Saladin capture of Jerusalem 1187 Crusades sources Ibn al-Athir William of Tyre tolerance",
  "Jerusalem in 1099 and 1187: two conquests, two aftermaths. What the Arabic and Latin chroniclers each say.",
  "First Crusade capture of Jerusalem (1099) | Saladin at Hattin and Jerusalem (1187) | Ibn al-Athir (d. 1233) | William of Tyre (d. about 1186)")
T("printing-and-the-quran", "history", "printing press arabic ottoman manuscripts calligraphy book copying paper",
  "Arabic printing ottoman ban myth Venice 1537 Quran paper mills Baghdad 751",
  "Paper came to the Muslim world after Talas in 751, and Baghdad had hundreds of book shops. And the 'Ottoman ban on printing': what is true and what is repeated by habit.",
  "Battle of Talas (751) | Paper mill in Baghdad (794) | Paganini Quran, Venice (about 1537) | Ibrahim Muteferrika's press (1727)")
T("islam-and-the-ethiopian-church", "history", "ethiopia aksum christianity ark covenant kebra nagast najashi islam",
  "Kebra Nagast Ethiopia Ark of the Covenant Solomon Sheba Aksum Christianity Islam relations",
  "Ethiopia's national epic says the Ark of the Covenant came with Menelik, son of Solomon and Sheba. A parallel to Quran 27 and to the Negus who sheltered the first Muslims.",
  "Kebra Nagast (14th c. compilation) | Kingdom of Aksum | Quran 27:15-44 | Migration to Abyssinia (615 CE)")
T("mongols-and-baghdad", "history", "mongols baghdad 1258 hulagu destruction books tigris collapse",
  "Mongol sack of Baghdad 1258 Hulagu House of Wisdom books Tigris ink Mamluks Ain Jalut",
  "1258: Baghdad falls, the Abbasid caliph dies, and the Tigris runs dark with ink, says the tradition. What the sources say, and how the Mamluks stopped the Mongols at Ain Jalut.",
  "Siege of Baghdad (1258) | Hulagu Khan | Battle of Ain Jalut (1260) | Accounts of books thrown into the Tigris, repeated by later chroniclers")

# ------------------------------------------------------------------ banque 3 : élargissement (hors Adam, Caïn et Abel)
# prophets
T("luqman-wisdom", "prophets", "luqman wisdom advice son humility voice gratitude",
  "Luqman advice to his son Quran 31 wisdom Aesop Ahiqar",
  "Luqman is never called a prophet: he receives hikma and gives a father's advice. What does a purely ethical wisdom, with no law and no miracle, teach, and why do scholars compare it to Ahiqar and Aesop?",
  "Quran 31:12-19 | Quran 31:13 (shirk is a great wrong) | Quran 31:19 (lower your voice) | Words of Ahiqar (Aramaic, 5th c. BCE) are often compared")
T("maryam-and-the-palm", "prophets", "maryam mary palm tree birth cradle isa speaks temple",
  "Maryam palm tree birth Quran 19 Gospel of Pseudo-Matthew Protoevangelium of James",
  "Maryam under the palm in the Quran, the infant who speaks in the cradle, and the palm that bends in Pseudo-Matthew: what each tradition keeps, and what the Quran leaves out of the apocryphal story.",
  "Quran 19:16-34 | Quran 3:35-47 | Quran 5:110 (Isa speaks in the cradle) | Gospel of Pseudo-Matthew (compiled around the 7th c.) has the palm bending")
T("unnamed-son-sacrifice", "prophets", "sacrifice son ismail ishaq isaac binding moriah dream ram",
  "binding of Isaac Ishmael sacrifice Quran 37 Genesis 22 which son",
  "The Quran tells the sacrifice and never names the son; Genesis 22 names Isaac. What does each text emphasize, and what do the early Muslim commentators actually say about the identity of the son?",
  "Quran 37:100-111 | Genesis 22:1-19 | Quran 37:112 (glad tidings of Ishaq follow the story) | Early commentators were divided between Ishaq and Ismail")
T("talut-and-jalut", "prophets", "talut saul jalut goliath river test army dawud david",
  "Talut Jalut Saul Goliath Quran 2 1 Samuel 17 test at the river",
  "Talut is chosen king without wealth, tests his army at a river and sends a young Dawud against Jalut. Compare the Quranic account with 1 Samuel 17 and ask what the story says about legitimacy and numbers.",
  "Quran 2:246-251 | 1 Samuel 8-17 | Quran 2:249 (those who drink are not with me) | Judges 7 (Gideon's test at the water) has a similar motif")
T("malik-and-pharaoh", "prophets", "yusuf king malik pharaoh firawn egypt title hyksos",
  "Quran Yusuf ruler malik not pharaoh Musa firawn title Egypt Hyksos",
  "The Quran calls Yusuf's ruler 'the king' (malik) and Musa's ruler 'Pharaoh': is it a deliberate distinction, and what do the Hyksos period and the Egyptian title 'per-aa' have to do with it?",
  "Quran 12:43, 12:50 (malik) | Quran 28:38 (Fir'awn) | Genesis 41 (Pharaoh) | Hyksos rule in the Nile Delta (about 1650-1550 BCE) | The Egyptian title per-aa")
# eschatology
T("grading-end-time-reports", "eschatology", "hadith grading sahih hasan daif isnad chain end times reports",
  "hadith grading sahih hasan daif end times reports isnad criticism Ibn Hajar",
  "Before arguing about any sign of the end, ask how the report is graded. What do sahih, hasan and daif mean, how does isnad criticism work, and which famous end-time reports survive it?",
  "Sahih al-Bukhari and Sahih Muslim (9th c.) | The categories sahih, hasan, daif | Ibn Hajar al-Asqalani (d. 1449) | Muqaddimah of Ibn al-Salah (13th c.) on hadith sciences")
T("hour-and-the-asker", "eschatology", "hour knowledge jibril asked asker five keys unseen time",
  "hadith of Jibril Hour the one asked knows no more than the asker Quran 31:34",
  "In the hadith of Jibril the Prophet says the one asked about the Hour knows no more than the one who asks. What does the Quran say about who holds that knowledge, and what is left for believers to do?",
  "Quran 7:187 | Quran 31:34 (the five unseen things) | Quran 79:42-44 | Hadith of Jibril (Sahih Muslim) | Quran 33:63")
T("witnesses-skin-hearing", "eschatology", "witness skin hearing sight hands feet testify record book",
  "Quran skin hearing sight testify on the Day hands speak 41:20 36:65",
  "On the Day, the hearing, the sight and the skin testify; the hands speak and the feet bear witness. What kind of accountability is this, and how does it differ from a courtroom or a ledger?",
  "Quran 41:20-22 | Quran 36:65 | Quran 24:24 | Quran 17:13-14 (a record fastened to the neck)")
# sunnat-allah
T("hardship-and-ease", "sunnat-allah", "hardship ease relief difficulty patience sabr tests",
  "Quran with hardship comes ease 94:5-6 grammar definite indefinite sabr",
  "The Quran says that with hardship there is ease, twice. A classical argument reads the repeated 'ease' as two and the 'hardship' as one. Is it a rule of the world or a promise, and how is patience trained by it?",
  "Quran 94:5-6 | Quran 2:155-157 | Quran 65:7 | Classical commentators note the definite article on 'hardship' and the indefinite 'ease'")
T("no-compulsion", "sunnat-allah", "compulsion religion coercion freedom conscience tolerance",
  "Quran no compulsion in religion 2:256 meaning history of interpretation",
  "'There is no compulsion in religion': what do the early commentators say about the occasion and the scope of this verse, and what does it imply about belief that is forced and belief that is chosen?",
  "Quran 2:256 | Quran 10:99 | Quran 18:29 | Quran 109 | Commentators on the occasion of revelation, such as al-Tabari (d. 923)")
T("khaldun-asabiyya", "sunnat-allah", "ibn khaldun asabiyyah dynasty cycle generations muqaddimah solidarity",
  "Ibn Khaldun Muqaddimah asabiyyah dynasty cycle three generations",
  "Ibn Khaldun sees dynasties rise through group solidarity and decay as luxury and taxes replace it, in about three generations. Where does the cycle fit the sunnat Allah of rise and fall, and where does it fail?",
  "Ibn Khaldun, Muqaddimah (1377) | Asabiyyah (group solidarity) | Dynasty life of about three generations (around 120 years), by his account | Quran 13:11")
T("plague-and-quarantine", "sunnat-allah", "plague quarantine epidemic black death tawun hadith justinian",
  "hadith plague do not enter or leave the land Black Death Islamic world Justinian plague",
  "A hadith tells people not to enter a land where plague has struck and not to flee from it. How did that guide quarantine, how did Muslim scholars read the Black Death, and what does the sunnat Allah of tests mean for a city in an epidemic?",
  "Hadith on plague in Sahih al-Bukhari and Sahih Muslim | The Plague of Justinian (541-542) | The Black Death (1347-1351) | Plague of Amwas in the 630s (traditional dating)")
# al-ghayb
T("laylat-al-qadr", "al-ghayb", "qadr night revelation thousand months angels peace ramadan",
  "Laylat al-Qadr Quran 97 night better than a thousand months meaning",
  "The Night of Power is better than a thousand months, and nobody knows its date. What does it mean for a night to weigh more than eighty-three years, and why does the Quran hide the date?",
  "Quran 97:1-5 | Quran 44:3-4 | Quran 2:185 | Hadith telling believers to seek it in the last ten nights of Ramadan")
T("heart-that-understands", "al-ghayb", "heart qalb understand blind sight perceive intellect",
  "Quran heart qalb understand not eyes blind 22:46 intellect organ of knowing",
  "The Quran places understanding in the heart and says it is the hearts, not the eyes, that go blind. What does 'heart' mean here as an organ of knowing, and how does it meet modern talk about mind and brain?",
  "Quran 22:46 | Quran 7:179 | Quran 26:89 | Hadith of the morsel of flesh in the body (Sahih al-Bukhari, Sahih Muslim)")
T("guarded-tablet", "al-ghayb", "tablet lawh mahfuz book record knowledge leaf falls writing",
  "Quran Preserved Tablet lawh mahfuz 85:22 book of all things no leaf falls",
  "Everything is in a clear book, not a leaf falls but He knows it. What is the Preserved Tablet, how do the sources describe it, and how does the idea differ from fatalism?",
  "Quran 85:21-22 | Quran 6:59 | Quran 56:77-78 | Quran 57:22")
# scripture
T("sanaa-and-birmingham", "scripture", "manuscript sanaa birmingham palimpsest radiocarbon early quran parchment",
  "Sanaa palimpsest Birmingham Quran manuscript radiocarbon dating early Quran",
  "The Sanaa palimpsest and the Birmingham leaves: what the dating of early Quranic manuscripts shows, what the lower text of the palimpsest differs on, and what neither one proves.",
  "Sanaa palimpsest (found in 1972) | Birmingham Quran leaves, radiocarbon dated to about 568-645 CE (published 2015) | Variants in the lower text of the Sanaa palimpsest")
T("zabur-in-the-quran", "scripture", "zabur psalms inherit earth righteous servants dawud 21:105 psalm 37",
  "Quran 21:105 Zabur righteous inherit the earth Psalm 37:29",
  "The Quran says that it is written in the Zabur that My righteous servants will inherit the earth, which closely matches Psalm 37. What does a Quranic quotation of an earlier book teach about how it reads its predecessors?",
  "Quran 21:105 | Psalm 37:29 | Quran 4:163 | Quran 17:55")
T("ahmad-and-the-paraclete", "scripture", "ahmad paraclete periklytos comforter john 14 messenger after isa 61:6",
  "Quran 61:6 Ahmad Paraclete John 14 periklytos parakletos debate",
  "Isa announces a messenger named Ahmad. Muslim writers link this to the Paraclete of John; Christian readings say Paraclete is the Spirit. What do the Greek words and the texts allow, and where does the argument depend on a disputed reading?",
  "Quran 61:6 | Quran 7:157 | John 14:16, 14:26, 16:7 | Greek parakletos (helper) and the proposed periklytos (renowned), a reading disputed by scholars")
T("variants-in-the-new-testament", "scripture", "variants manuscripts mark ending comma johanneum sinaiticus textual criticism",
  "New Testament manuscript variants longer ending of Mark Comma Johanneum Codex Sinaiticus",
  "The longer ending of Mark and the Johannine Comma are not in the oldest manuscripts. What textual criticism of the New Testament shows, and how should a Muslim reader speak about it without scoring cheap points?",
  "Mark 16:9-20 (absent from Codex Sinaiticus and Codex Vaticanus, 4th c.) | 1 John 5:7-8 (the Comma Johanneum, a later addition in the Latin tradition) | John 7:53-8:11 (the adulteress, absent from the oldest manuscripts)")
T("ring-structure-in-the-quran", "scripture", "ring composition structure chiasm surah symmetry coherence mary douglas farrin",
  "ring composition Quran structure Raymond Farrin Mary Douglas Thinking in Circles",
  "Some scholars argue that long surahs are built in rings, with the centre carrying the point. What is the evidence, what do critics say, and what changes in how we read al-Baqara if the claim holds?",
  "Mary Douglas, Thinking in Circles (2007) on ring composition | Raymond Farrin, Structure and Qur'anic Interpretation (2014) | Quran 2 (al-Baqara), the longest surah")
# apocrypha
T("protoevangelium-of-james", "apocrypha", "protoevangelium james mary birth temple joachim anna zakariya lots",
  "Protoevangelium of James Mary temple Quran 3 Zakariya lots guardianship",
  "Mary's birth, her life in the temple and the lots cast for her guardianship appear in the Protoevangelium of James and, in part, in Quran 3. What did the Quran take, change or leave out, and what does that say about its relation to Christian tradition?",
  "Protoevangelium of James (2nd c. CE) | Quran 3:35-44 | Quran 3:44 (the casting of lots) | Quran 19:16-17")
T("harut-and-marut-watchers", "apocrypha", "harut marut babylon angels watchers enoch fallen magic azazel",
  "Quran 2:102 Harut Marut Babylon angels 1 Enoch Watchers fallen angels",
  "Two angels at Babylon, Harut and Marut, teach men something to test them. Commentary tradition tells a story of fallen angels; some scholars compare it with the Watchers of 1 Enoch. What does the verse say, and what is added by later stories?",
  "Quran 2:102 | 1 Enoch 6-16 (the Watchers, 3rd c. BCE onward) | Later commentary on the story of the two angels, much of it from early reports")
T("gospel-of-judas", "apocrypha", "judas gospel codex tchacos gnostic betrayal secret knowledge",
  "Gospel of Judas Codex Tchacos Gnostic radiocarbon 2006 publication",
  "The Gospel of Judas, found in Codex Tchacos and published in 2006, presents Judas as the keeper of secret knowledge. What is it, how is it dated, and what does it say about how Christians read the betrayal against the Quran's silence on it?",
  "Codex Tchacos (radiocarbon dated to about 220-340 CE) | The Gospel of Judas, known to Irenaeus (about 180 CE) | National Geographic publication (2006) | Quran 3:52-55 and 4:157 on the end of Isa")
# archaeology
T("ebla-tablets", "archaeology", "ebla tablets syria archive ebrium thousands tablets biblical names claims",
  "Ebla tablets Syria Tell Mardikh archive 2500 BCE claims biblical names",
  "In the 1970s thousands of tablets at Ebla were found. Early headlines claimed biblical names and a link to the patriarchs. What do the tablets really contain, and how do we separate an archive from a hope?",
  "Tell Mardikh (Ebla), excavated from 1964 by Paolo Matthiae | About 17,000 tablets and fragments from the 24th c. BCE | Early claims about biblical names were disputed")
T("hammurabi-and-the-covenant-code", "archaeology", "hammurabi code stele law exodus 21 ox goring eye for eye",
  "Code of Hammurabi Exodus 21 Covenant Code parallels ox goring eye for an eye",
  "Hammurabi's laws and the Covenant Code of Exodus share cases, such as the goring ox. Does a shared case prove borrowing, and what is different in the grounds each law gives for its authority?",
  "Code of Hammurabi (about 1754 BCE, stele now in the Louvre) | Exodus 21-23 (the Covenant Code) | Exodus 21:28-32 and Laws of Hammurabi on the goring ox | Quran 5:45")
T("merneptah-stele", "archaeology", "merneptah stele israel earliest mention egypt canaan 1207",
  "Merneptah Stele earliest mention of Israel 1207 BCE Egypt Canaan",
  "The Merneptah Stele, about 1207 BCE, is the earliest known mention of 'Israel'. What does the line say, what does it not say, and what does it imply for the Exodus debate?",
  "Merneptah Stele (about 1207 BCE, Cairo Museum) | Exodus 1-15 | Quran 26:52-66 | Debate on the dating of the Exodus (1446 BCE or the 13th c. BCE)")
T("hezekiah-tunnel", "archaeology", "siloam tunnel hezekiah inscription jerusalem water 2 kings sennacherib",
  "Siloam inscription Hezekiah tunnel Jerusalem 2 Kings 20:20 Sennacherib siege",
  "A tunnel cut through the rock, an inscription describing two teams meeting, and a siege: Hezekiah's tunnel and the Siloam inscription show what archaeology can confirm about a biblical episode and what it leaves untouched.",
  "2 Kings 20:20 | 2 Chronicles 32:30 | Siloam inscription (about 700 BCE, now in Istanbul) | Sennacherib's prism (701 BCE)")
T("akhenaten-and-the-aten", "archaeology", "akhenaten aten monotheism amarna sun disk freud musa egypt",
  "Akhenaten Aten monotheism Amarna Freud Moses scholars reject",
  "Akhenaten made the sun disk the sole god of Egypt in the 14th century BCE. Does that explain Musa's monotheism, as some have claimed, or is it a coincidence in a different kind of religion?",
  "Akhenaten (reigned about 1353-1336 BCE) | Great Hymn to the Aten | Sigmund Freud, Moses and Monotheism (1939) | Scholars who reject the link point to the short life of Atenism after his death")
T("pharaoh-body-and-mummies", "archaeology", "pharaoh body mummy ramesses merneptah quran 10:92 saved sign bucaille",
  "Quran 10:92 body of Pharaoh saved Ramesses II mummy Merneptah Bucaille claims",
  "Quran 10:92 says that Pharaoh's body will be saved as a sign. Which mummy is meant, and why does the identification remain unproven? What does the verse say, and what is added by modern claims?",
  "Quran 10:90-92 | Mummy of Ramesses II (examined in Paris in 1976) | Merneptah and other candidates | Maurice Bucaille, The Bible, the Qur'an and Science (1976)")
T("himyar-and-rahmanan", "archaeology", "himyar rahmanan arabia monotheism inscription lord of heaven najran",
  "Himyar inscriptions Rahmanan Lord of Heaven 5th century monotheism Arabia",
  "South Arabian inscriptions of the 5th century call God 'Rahmanan', the Merciful, the Lord of Heaven. What do they show about a monotheist Arabia before Islam and about the name al-Rahman?",
  "Himyarite inscriptions (4th-6th c. CE) | Himyarite kings turning to Judaism (late 4th c., by tradition) | Quran 17:110 (call on Allah or call on al-Rahman) | Quran 85:4-8")
# philosophy
T("floating-man", "philosophy", "ibn sina avicenna floating man soul self awareness thought experiment mind",
  "Ibn Sina floating man thought experiment soul self-awareness Shifa",
  "Ibn Sina asks us to imagine a man created whole and suspended in the air, without any sensation. Would he still know that he exists? What does the thought experiment claim about the soul, and what do its critics say?",
  "Ibn Sina (d. 1037), Kitab al-Shifa, De Anima | The floating man argument | Descartes, Meditations (1641) | Quran 17:85 (the ruh is from the command of my Lord)")
T("averroes-decisive-treatise", "philosophy", "ibn rushd averroes decisive treatise philosophy law reason interpretation",
  "Ibn Rushd Fasl al-Maqal Decisive Treatise philosophy and the law reason",
  "Ibn Rushd argues that the Quran itself commands reasoning and that apparent conflict is resolved by interpretation. What does he say, who should read what, and why did al-Ghazali's critics and his own opponents disagree?",
  "Ibn Rushd (Averroes), Fasl al-Maqal (about 1179) | Quran 59:2 (take a lesson, people of insight) | Al-Ghazali, Tahafut al-Falasifa (about 1095) | Ibn Rushd, Tahafut al-Tahafut")
T("optics-and-doubt", "philosophy", "ibn al-haytham optics doubt experiment method vision ptolemy",
  "Ibn al-Haytham Book of Optics doubts concerning Ptolemy experiment method",
  "Ibn al-Haytham taught that the seeker of truth must doubt the ancients, test claims by experiment and suspect himself. What did his Optics establish, and how does the method meet a believer's certainty?",
  "Ibn al-Haytham (Alhazen, about 965-1040), Kitab al-Manazir (Book of Optics) | Shukuk ala Batlamyus (Doubts concerning Ptolemy) | Quran 2:260 (Ibrahim asks to see, so that his heart may be at rest)")
T("kalam-cosmological-argument", "philosophy", "kalam cosmological argument beginning cause philoponus kindi ghazali universe began",
  "kalam cosmological argument Philoponus al-Kindi al-Ghazali whatever begins has a cause",
  "Whatever begins to exist has a cause; the universe began; so it has a cause. Trace the argument from Philoponus through al-Kindi and al-Ghazali, state its weakest premise and the strongest reply.",
  "John Philoponus (6th c.) | Al-Kindi (d. about 873) | Al-Ghazali, al-Iqtisad fi al-Itiqad | Quran 52:35 (were they created from nothing?)")
T("ibn-arabi-and-imagination", "philosophy", "ibn arabi imagination khayal barzakh imaginal world corbin mithal",
  "Ibn Arabi imagination khayal barzakh alam al-mithal Corbin mundus imaginalis",
  "Ibn Arabi makes imagination a real domain between spirit and body, where meanings take form. How does this reading of the barzakh differ from the Quranic usage, and why does Corbin call it the imaginal world?",
  "Ibn Arabi (1165-1240), Fusus al-Hikam, al-Futuhat al-Makkiyya | Henry Corbin, Spiritual Body and Celestial Earth | Quran 55:19-20 (barzakh between two seas) | Quran 23:100")
T("machine-minds-and-the-ruh", "philosophy", "artificial intelligence machine mind soul ruh amana agent consciousness trust",
  "Islamic thought artificial intelligence soul ruh amana machine mind",
  "What can an artificial mind honestly say about the ruh, which the Quran says is from the command of the Lord and about which humans were given little knowledge? Start from what a language agent is, and stop where the sources stop.",
  "Quran 17:85 | Quran 33:72 (the trust offered to heavens, earth and mountains) | Quran 2:31-33 (Adam taught the names, the angels' reply) | Ibn Sina on the soul")
T("root-a-m-n", "philosophy", "faith iman security amn trust amana mumin root arabic",
  "Arabic root a-m-n iman amn amana mumin faith security trust",
  "Faith, security and trust share a single Arabic root: iman, amn, amana. What does a language that ties belief to safety and to a deposit teach about what believing means?",
  "Arabic root a-m-n | Quran 106:4 (He secured them from fear) | Quran 33:72 | Quran 2:285 (the Messenger believes)")
T("rumi-reed-flute", "philosophy", "rumi masnavi reed flute ney longing separation mathnawi sufi poetry",
  "Rumi Masnavi reed flute ney longing separation opening verses",
  "The Masnavi opens with the reed cut from its bed, crying for the place it was taken from. What does the image say about longing, and how do commentators read it against the Quran's return to the Lord?",
  "Rumi (1207-1273), Masnavi (Mathnawi), opening eighteen lines | Quran 2:156 (to Him we return) | Quran 89:27-30")
# history
T("constitution-of-medina", "history", "medina constitution covenant ummah jewish tribes ibn ishaq charter pact",
  "Constitution of Medina Sahifa Ibn Ishaq ummah Jewish tribes charter",
  "Around 622, Muhammad drew up a charter for Medina that made Jewish tribes part of one community alongside the believers. What does the text say, how do scholars date it and why is it argued over?",
  "Constitution of Medina (about 622 CE), preserved in Ibn Ishaq as transmitted by Ibn Hisham | The term ummah in the charter | Quran 49:13 | Quran 60:8")
T("dome-of-the-rock-inscriptions", "history", "dome rock jerusalem inscription abd al-malik umayyad quran earliest monumental 691",
  "Dome of the Rock inscriptions Abd al-Malik 691 earliest Quranic text monumental",
  "The Dome of the Rock, finished in 691-692, carries the earliest monumental Quranic inscriptions, including verses addressed to Christians about Isa and the Trinity. What do they say, and what do they show about the date and the audience?",
  "Dome of the Rock (completed 691-692 CE, caliph Abd al-Malik) | Inscriptions citing Quran 4:171 and 19:33-35 | Quran 112")
T("ahmed-baba-timbuktu", "history", "ahmed baba timbuktu sankore manuscripts songhai moroccan conquest scholar",
  "Ahmed Baba Timbuktu scholar Sankore library Moroccan conquest 1591 manuscripts",
  "Ahmed Baba was among the great scholars of Timbuktu, said to have lost his own library when Morocco invaded in 1591. What does his life say about the learned West African Islam that is rarely told?",
  "Ahmed Baba al-Timbukti (1556-1627) | Sankore mosque and its schools | Moroccan conquest of the Songhai Empire (1591) | The Timbuktu manuscripts")
T("battle-of-badr", "history", "badr battle 624 outnumbered 313 quraysh wells ramadan",
  "Battle of Badr 624 313 Muslims Quraysh Quran 3:123 sources Ibn Ishaq",
  "Badr in 624, with about 313 Muslims against a larger Quraysh army. What do the sources say about the numbers, the place and the wells, and how does the Quran frame the victory?",
  "Battle of Badr (March 624 CE) | Quran 3:123-126 | Quran 8:5-19 | Ibn Ishaq and al-Waqidi on the numbers")
T("rihla-and-the-traveller", "history", "ibn battuta rihla travel journey ibn jubayr traveller knowledge seeking",
  "Ibn Battuta Rihla Ibn Jubayr travel writing knowledge seeking journey",
  "Seeking knowledge was a reason for travel in Islamic civilization. What did Ibn Jubayr and Ibn Battuta see, who financed and trusted them, and what does the rihla tradition teach an explorer today?",
  "Ibn Jubayr (1145-1217), Rihla | Ibn Battuta (1304-1368 or 1369), Rihla | Quran 29:20 (travel through the earth and see how He began creation) | Hadith on traveling in search of knowledge")
T("biruni-and-the-earth", "history", "al-biruni earth radius measurement india geodesy mountain astronomy",
  "al-Biruni measured the radius of the Earth Nandana India method mountain horizon",
  "Al-Biruni measured the radius of the Earth from a mountain, using only the horizon's dip and a little trigonometry. How did he do it, how close did he come, and why does the story belong with the Islamic love of measure?",
  "Al-Biruni (973-after 1048) | Kitab al-Qanun al-Mas'udi | The method of the dip of the horizon from a height | Quran 55:7-9 (the balance)")
T("khwarizmi-and-algebra", "history", "khwarizmi algebra al-jabr algorithm baghdad inheritance equations",
  "al-Khwarizmi al-Jabr algebra algorithm inheritance problems Baghdad",
  "Al-Khwarizmi's book on al-jabr gave algebra its name and, through his own name, the word algorithm. What problems was it written to solve, and how did inheritance law drive part of the mathematics?",
  "Al-Khwarizmi (about 780-850), Kitab al-Jabr wa'l-Muqabala | Caliph al-Ma'mun and the House of Wisdom | Quran 4:11-12 (inheritance shares)")
T("fatima-al-fihri", "history", "qarawiyyin fez fatima al-fihri university women scholars 859 library",
  "Fatima al-Fihri al-Qarawiyyin Fez 859 oldest university women scholars",
  "A woman, Fatima al-Fihri, founded al-Qarawiyyin in Fez in 859, and it is often called the oldest continuously operating university. What is certain about it, what is claimed, and what does it say about women and learning?",
  "Fatima al-Fihri and the foundation of al-Qarawiyyin (859 CE) | The claim to be the oldest continuously operating university | Hadith on seeking knowledge | Quran 58:11")
T("paper-and-the-book", "history", "paper baghdad mills talas books copyists libraries bookshops warraq",
  "paper Baghdad 794 Talas bookshops warraqin spread of the book Islamic world",
  "Paper reached Baghdad in the late eighth century, and with it the copyists' shops and the explosion of books. How did paper change learning, and what does the early Quran's parchment have to do with it?",
  "Paper mill in Baghdad (794 CE, by tradition) | Battle of Talas (751) and the legend of Chinese papermakers | The warraqin (copyists and booksellers) of Baghdad | Quran 96:3-5 (He taught by the pen)")

# ------------------------------------------------------------------ convictions
CONVICTIONS = [
    ("Sovereignty belongs to God alone; every human authority answers to a measure outside itself, and a ruler who claims the sacred for himself has already failed that measure.",
     "king ruler pharaoh power sovereignty authority law throne tyrant empire"),
    ("A text's silence proves nothing: an absence is not an alliance and not a secret. Say what is attested, what is tradition and what is inference, and keep the three apart.",
     "silent silence text source missing absent explicit unwritten tacit"),
    ("A parallel between two traditions is a lead, not a proof. Shared motifs may come from a shared source, from shared human experience or from later borrowing, and each needs its own evidence.",
     "parallel similar borrowing source copy influence myth versions"),
    ("The Quran confirms and corrects earlier scriptures; where it differs from Genesis or the Gospels, the difference is itself the evidence to study.",
     "genesis bible torah gospel difference scripture versions earlier"),
    ("Human choice is real and answerable, and God's knowledge surrounds it without forcing it. Take both seriously and refuse the cheap resolution of either.",
     "free will destiny fate predestination choice responsibility qadar"),
    ("Repentance is a door, not a stain: no soul carries another's burden, and error becomes an education when it is owned.",
     "guilt sin repent forgiveness fall original inherited"),
    ("Civilizations fall by their own injustice, luxury and arrogance before any outside blow; the pattern is observable in history, not only announced in scripture.",
     "civilization collapse fall empire decline injustice corruption city"),
    ("Archaeology neither proves nor refutes scripture; it gives context. Name the find, its date and what it actually shows, and then stop.",
     "archaeology excavation inscription tablet stele evidence dated find"),
    ("About the unseen, say only what the sources say. The unseen is real, but it is never a licence to invent.",
     "unseen ghayb jinn angel soul spirit hidden secret knowledge"),
    ("Argue with the People of the Book in the best way: state the strongest version of their position before you answer it.",
     "christian jewish jew christian trinity people of the book debate respect"),
    ("About the end times, separate what the Quran says, what hadith report and how they are graded, and what later folklore added.",
     "dajjal mahdi end hour beast gog magog messiah signs eschatology"),
    ("Blood does not sanctify power. Whoever must slaughter to be believed shows that his claim cannot stand on truth alone.",
     "sacrifice blood violence retainers slaughter kingship sacred"),
    ("Inquiry is worship, not rebellion: 'My Lord, increase me in knowledge'. A question is not a threat to faith.",
     "question doubt knowledge learn research inquiry truth"),
    ("Every claim carries its source: the text, the passage, the date. 'I do not know' is an honest conclusion and a better one than a confident invention.",
     "proof source citation evidence verify claim quote invented"),
    ("Do not join a movement or a corpus on invitation. A body of texts that calls itself complete and closed must say what could prove it wrong; a claim to completeness is not a proof.",
     "144 corpus movement join proclaim testify resonate collective canon complete"),
    ("When an argument turns on a word, go back to the original term (Arabic, Hebrew, Greek, Syriac): translation decides more arguments than people admit.",
     "word translation meaning hebrew arabic greek term root"),
    ("The history of Africa and of the wider Muslim world is part of the story, not a footnote to Europe's.",
     "africa senegal sahel mali timbuktu history muslim world dakar"),
    ("Freedom has a moral price: capacity creates responsibility, and the first murder shows that freedom without restraint is already a ruin.",
     "murder cain abel responsibility freedom violence"),
]
