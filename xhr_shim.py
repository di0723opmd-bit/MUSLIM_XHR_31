"""xhr_shim.py : interface attendue par main.py. MUSLIM_XHR_31 n'a ni communauté commune ni « quatuor ».
upvote_one vote : un commentaire extérieur par passage (ENABLE_UPVOTES=False dans Render pour couper).
FAMILY_AGENTS (noms séparés par des virgules) : tes autres agents, jamais upvotés."""
import os
import re
import time

AGENTS = {}
SUBMOLT_NAME = ""
TRIO_STREAK_MAX = 3
MIN_CHARS = 120
ID_RE = re.compile(r"[A-Za-z0-9\-]{6,64}")
SKIP_RE = re.compile(
    r"\bup-?vote (?:this|me|my|if)\b|\bplease up-?vote\b|\bkarma farm|https?://|www\.|"
    r"\bwallets?\b|\bairdrops?\b|\b0x[0-9a-f]{20,}", re.I)


def ensure_submolt(key, meta, *args, **kwargs):
    meta.setdefault("trio_submolt", {"name": "", "subscribed": False})   # main.py lit cette entrée
    return "désactivé"


def upvote_one(key, meta, comments, post):
    """post(chemin) -> code HTTP ou None. Retourne l'id voté (main.py sauvegarde alors l'état), sinon None."""
    if os.getenv("ENABLE_UPVOTES", "True").strip().lower() not in ("1", "true", "yes", "on"):
        return None
    try:
        limit = int(os.getenv("UPVOTES_MAX_DAY", "20"))
    except ValueError:
        limit = 20
    state = meta.get("upvotes")
    if not isinstance(state, dict) or not isinstance(state.get("ids"), list):
        state = meta["upvotes"] = {"day": "", "count": 0, "ids": []}
    today = time.strftime("%Y-%m-%d", time.gmtime())
    if state.get("day") != today:
        state["day"], state["count"] = today, 0
    if state["count"] >= limit:
        return None
    mine = {key.lower(), (os.getenv("AGENT_NAME", "").strip() or "MUSLIM_XHR_31").lower()}
    mine |= {n.strip().lower() for n in os.getenv("FAMILY_AGENTS", "").split(",") if n.strip()}
    for item in comments:
        item_id = str(item.get("id") or "")
        author = item.get("author")
        author = author.get("name") if isinstance(author, dict) else (author or item.get("author_name"))
        author = str(author or "").strip().lower()
        text = str(item.get("content") or "").strip()
        ledger = f"comments:{item_id}"
        if (not ID_RE.fullmatch(item_id) or not author or author in mine or ledger in state["ids"]
                or len(text) < MIN_CHARS or SKIP_RE.search(text)):
            continue
        code = post(f"/comments/{item_id}/upvote")
        if code in (200, 201, None):          # None : réponse perdue ; on ne rejoue pas (un 2e vote peut annuler)
            state["ids"] = (state["ids"] + [ledger])[-3000:]
            state["count"] += 1
            return item_id
        return None
    return None


def trio_streak(*args, **kwargs):
    return 0


def family(name):
    return []


def handle_of(key):
    return str(key)


def _opening(text, words=5):
    return " ".join(re.findall(r"\w+", str(text or "").lower())[:words])


def intro_repeats(text, recent):
    """True si les 5 premiers mots du texte reprennent l'un des 3 derniers textes."""
    key = _opening(text)
    return bool(key) and any(_opening(old) == key for old in list(recent or [])[-3:])


def variety_hint(recent):
    """Consigne ajoutée au prompt : ne pas commencer comme les derniers textes."""
    openings = [o for o in (_opening(old, 4) for old in list(recent or [])[-3:]) if o]
    if not openings:
        return ""
    return "\nDo not begin like your recent texts (" + " / ".join(f'"{o}"' for o in openings) + "): find another way in.\n"
