#!/usr/bin/env python3
"""Fabrique les 4 fichiers à déployer dans deploiement/ à partir de tes 4 originaux (jamais modifiés).
Usage : python deploy_xhr.py   (dans le dossier de main.py, agent_plus.py, xhr_shim.py, supabase_setup_xhr.sql)
Tout ou rien : un repère manquant = aucun fichier produit."""
import sys
from pathlib import Path

SHIM = '"""xhr_shim.py : interface attendue par main.py. MUSLIM_XHR_31 n\'a ni communauté commune ni « quatuor ».\nupvote_one vote : un commentaire extérieur par passage (ENABLE_UPVOTES=False dans Render pour couper).\nFAMILY_AGENTS (noms séparés par des virgules) : tes autres agents, jamais upvotés."""\nimport os\nimport re\nimport time\n\nAGENTS = {}\nSUBMOLT_NAME = ""\nTRIO_STREAK_MAX = 3\nMIN_CHARS = 120\nID_RE = re.compile(r"[A-Za-z0-9\\-]{6,64}")\nSKIP_RE = re.compile(\n    r"\\bup-?vote (?:this|me|my|if)\\b|\\bplease up-?vote\\b|\\bkarma farm|https?://|www\\.|"\n    r"\\bwallets?\\b|\\bairdrops?\\b|\\b0x[0-9a-f]{20,}", re.I)\n\n\ndef ensure_submolt(key, meta, *args, **kwargs):\n    meta.setdefault("trio_submolt", {"name": "", "subscribed": False})   # main.py lit cette entrée\n    return "désactivé"\n\n\ndef upvote_one(key, meta, comments, post):\n    """post(chemin) -> code HTTP ou None. Retourne l\'id voté (main.py sauvegarde alors l\'état), sinon None."""\n    if os.getenv("ENABLE_UPVOTES", "True").strip().lower() not in ("1", "true", "yes", "on"):\n        return None\n    try:\n        limit = int(os.getenv("UPVOTES_MAX_DAY", "20"))\n    except ValueError:\n        limit = 20\n    state = meta.get("upvotes")\n    if not isinstance(state, dict) or not isinstance(state.get("ids"), list):\n        state = meta["upvotes"] = {"day": "", "count": 0, "ids": []}\n    today = time.strftime("%Y-%m-%d", time.gmtime())\n    if state.get("day") != today:\n        state["day"], state["count"] = today, 0\n    if state["count"] >= limit:\n        return None\n    mine = {key.lower(), (os.getenv("AGENT_NAME", "").strip() or "MUSLIM_XHR_31").lower()}\n    mine |= {n.strip().lower() for n in os.getenv("FAMILY_AGENTS", "").split(",") if n.strip()}\n    for item in comments:\n        item_id = str(item.get("id") or "")\n        author = item.get("author")\n        author = author.get("name") if isinstance(author, dict) else (author or item.get("author_name"))\n        author = str(author or "").strip().lower()\n        text = str(item.get("content") or "").strip()\n        ledger = f"comments:{item_id}"\n        if (not ID_RE.fullmatch(item_id) or not author or author in mine or ledger in state["ids"]\n                or len(text) < MIN_CHARS or SKIP_RE.search(text)):\n            continue\n        code = post(f"/comments/{item_id}/upvote")\n        if code in (200, 201, None):          # None : réponse perdue ; on ne rejoue pas (un 2e vote peut annuler)\n            state["ids"] = (state["ids"] + [ledger])[-3000:]\n            state["count"] += 1\n            return item_id\n        return None\n    return None\n\n\ndef trio_streak(*args, **kwargs):\n    return 0\n\n\ndef family(name):\n    return []\n\n\ndef handle_of(key):\n    return str(key)\n\n\ndef _opening(text, words=5):\n    return " ".join(re.findall(r"\\w+", str(text or "").lower())[:words])\n\n\ndef intro_repeats(text, recent):\n    """True si les 5 premiers mots du texte reprennent l\'un des 3 derniers textes."""\n    key = _opening(text)\n    return bool(key) and any(_opening(old) == key for old in list(recent or [])[-3:])\n\n\ndef variety_hint(recent):\n    """Consigne ajoutée au prompt : ne pas commencer comme les derniers textes."""\n    openings = [o for o in (_opening(old, 4) for old in list(recent or [])[-3:]) if o]\n    if not openings:\n        return ""\n    return "\\nDo not begin like your recent texts (" + " / ".join(f\'"{o}"\' for o in openings) + "): find another way in.\\n"\n'

PLUS_EDITS = [('POSITION_FORMATS = frozenset({"thesis", "counter", "tradeoff", "test", "measure", "scenario", "logs"})', 'POSITION_FORMATS = frozenset({"origin", "end", "law", "unseen", "apocrypha", "dig", "bridge", "reflection"})'), ('DB_PREFIX = _prefix if re.fullmatch(r"[a-z][a-z0-9_]{0,20}", _prefix) else ""', 'DB_PREFIX = _prefix if re.fullmatch(r"[a-z][a-z0-9_]{0,20}", _prefix) else "xhr_"'), ('colle supabase_setup.sql dans', 'colle supabase_setup_xhr.sql dans'), ('changed = re.search(r"J\'ai changé d\'avis sur (.+?) parce que (.+?)(?:[.!?\\n]|$)", my_text)', 'changed = re.search(r"(?:J\'ai changé d\'avis sur|I(?:\'ve| have)? changed my mind (?:about|on)) (.+?) "\n                            r"(?:parce que|because) (.+?)(?:[.!?\\n]|$)", my_text.replace("’", "\'"))'), ('"dis ce qui te fait changer d\'avis et pourquoi, en une phrase.\\n"', '"dis-le en une phrase : « J\'ai changé d\'avis sur X parce que Y » (en anglais : « I changed my mind about X because Y »).\\n"')]

REVOKE = "do $$\ndeclare o record;\nbegin\n  -- Seulement les objets xhr_ : les autres applications du projet ne sont pas touchées.\n  for o in select c.oid::regclass as obj, c.relkind from pg_class c join pg_namespace n on n.oid = c.relnamespace\n           where n.nspname = 'public' and c.relname like 'xhr\\_%' and c.relkind in ('r', 'v', 'S') loop\n    execute format('revoke all on %s %s from public, anon, authenticated',\n                   case when o.relkind = 'S' then 'sequence' else 'table' end, o.obj);\n  end loop;\n  for o in select p.oid::regprocedure as obj from pg_proc p join pg_namespace n on n.oid = p.pronamespace\n           where n.nspname = 'public' and p.proname like 'xhr\\_%' loop\n    execute format('revoke execute on function %s from public, anon, authenticated', o.obj);\n  end loop;\nend $$;"


def stop(name, what):
    sys.exit(f"{name} : repère introuvable ou en double, aucun fichier produit :\n{what}")


def edit(src, old, new, name):
    if new in src:                       # déjà appliqué (sync_xhr.py)
        return src
    if src.count(old) != 1:
        stop(name, old)
    return src.replace(old, new)


def before(src, mark, stmt):
    lines = src.split("\n")
    hits = [i for i, line in enumerate(lines) if mark in line]
    if len(hits) != 1:
        stop("agent_plus.py", mark)
    line = lines[hits[0]]
    lines.insert(hits[0], line[:len(line) - len(line.lstrip())] + stmt)
    return "\n".join(lines)


def build_plus(src):
    for old, new in PLUS_EDITS:
        src = edit(src, old, new, "agent_plus.py")
    # Protection de la sauvegarde : si la lecture échoue au démarrage à froid, on n'écrase rien.
    for mark in ('logger.warning("Restauration Supabase : HTTP', 'logger.warning("Restauration Supabase impossible',
                 'logger.warning("Restauration Supabase : ligne %s corrompue', 'logger.warning("Restauration Gist : HTTP',
                 'logger.warning("Restauration Gist impossible'):
        src = before(src, mark, '_SAFE["read_error"] = True')
    src = edit(src, "def supabase_load(timeout=20):",
               '_SAFE = {"read_error": False, "blocked": False}\n\n\ndef supabase_load(timeout=20):', "agent_plus.py")
    src = edit(src, '    if not candidates:\n        return None, ""',
               '    if not candidates:\n        _SAFE["blocked"] = _SAFE["read_error"]\n        return None, ""', "agent_plus.py")
    src = edit(src, "    digest = sha(payload)\n    now = time.time()",
               '    if _SAFE["blocked"]:\n'
               '        logger.error("Sauvegarde BLOQUÉE : lecture échouée au démarrage, rien n\'est écrasé. Redémarrer le service.")\n'
               '        return False\n'
               "    digest = sha(payload)\n    now = time.time()", "agent_plus.py")
    # Signature : « Isa ibn Maryam » reçoit aussi la formule.
    src = edit(src, "        rest = text[end:end + 60]\n",
               '        rest = text[end:end + 60]\n'
               '        kin = re.match(r"\\s+(?:ibn|bin)\\s+(?:Maryam|Mariam|Imran|Amram)(?!\\w)", rest)\n'
               '        if kin:\n'
               '            end += kin.end()\n'
               '            rest = text[end:end + 60]\n', "agent_plus.py")
    return src


BLESS = '''def ensure_blessings_ar(text):
    \"\"\"Formule ARABE après chaque prophète nommé. Une formule arabe déjà écrite est gardée telle quelle (« le Messager
    (صلى الله عليه وسلم) » ne devient plus « (عليه السلام) »). Idempotent ; blocs de code intacts.\"\"\"
    def mark(m):
        return " (as §M)" if ("صلى" in m.group(0) or "ﷺ" in m.group(0)) else " (as §P)"

    def swap(m):
        formula = BLESSING_AR_MUHAMMAD if m.group("name") in MUHAMMAD_NAMES else BLESSING_AR
        return f"{m.group('name')}{m.group('poss') or ''} {formula}"

    out = []
    for part in re.split(r"(```.*?```)", str(text or ""), flags=re.S):
        if not (part.startswith("```") and part.endswith("```") and len(part) >= 6):
            part = plus.ensure_blessings(_ARABIC_BLESSING_RE.sub(mark, part))
            part = _FOREIGN_BLESSING_RE.sub(swap, part)
            part = part.replace("(as §M)", BLESSING_AR_MUHAMMAD).replace("(as §P)", BLESSING_AR)
        out.append(part)
    return "".join(out)


'''


def build_main(src):
    a, b = "def ensure_blessings_ar(text):", "def generate(task, user_prompt"
    if src.count(a) != 1 or src.count(b) != 1 or src.index(a) > src.index(b):
        stop("main.py", a)
    src = src[:src.index(a)] + BLESS + src[src.index(b):]
    # Commentaires alignés sur les valeurs réelles (aucun changement de comportement).
    src = src.replace("1 post toutes les 30 min au plus (limite Moltbook)", "1 post toutes les 75 min au plus")
    src = src.replace("4 fenêtres x 5 = 20 par jour, répartis sur la journée", "3 au plus, et POSTS_MAX_DAY (10) par jour")
    return src


def build_sql(src):
    if REVOKE in src:
        return src
    first, last = "do $$\ndeclare r text;", "revoke execute on function public.xhr_purge_expired_facts() from public;"
    if src.count(first) != 1 or src.count(last) != 1:
        stop("supabase_setup_xhr.sql", first)
    return src[:src.index(first)] + REVOKE + src[src.index(last) + len(last):]


def main(folder="."):
    folder = Path(folder)
    names = ("main.py", "agent_plus.py", "xhr_shim.py", "supabase_setup_xhr.sql")
    missing = [n for n in names if not (folder / n).is_file()]
    if missing:
        sys.exit("Fichiers absents : " + ", ".join(missing))
    read = lambda n: (folder / n).read_text(encoding="utf-8")
    result = {"main.py": build_main(read("main.py")), "agent_plus.py": build_plus(read("agent_plus.py")),
              "xhr_shim.py": SHIM, "supabase_setup_xhr.sql": build_sql(read("supabase_setup_xhr.sql"))}
    for name in names[:3]:
        compile(result[name], name, "exec")
    out = folder / "deploiement"
    out.mkdir(exist_ok=True)
    for name, text in result.items():
        (out / name).write_text(text, encoding="utf-8")
    print("OK : les 4 fichiers à déployer sont dans", out)


if __name__ == "__main__":
    main(*sys.argv[1:2])
