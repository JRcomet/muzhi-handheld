"""Checks the Chinese words of the app.

    python3 tests/zh_words.py <superdream source> [--story <imported pack.json>]

Every entry of localization/zh-Hans.json goes through the real I18n.swift, the way the
game asks for it: gaps filled with names and numbers, line breaks in odd places. Every
word that the source asks for must have an entry.
"""
import json, os, pathlib, random, re, shutil, subprocess, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parent
SOURCE = pathlib.Path(sys.argv[1]).resolve()
STORY = pathlib.Path(sys.argv[3]).resolve() if "--story" in sys.argv else None
PACK = SOURCE / "ios/Console/Localization/zh-Hans.json"
pack = json.loads(PACK.read_text(encoding="utf-8"))
game = pack["games"]["emerald"]
random.seed(3)

def plain(text):
    text = " ".join(text.split())
    for a, b in (("’", "'"), ("‘", "'"), ("“", '"'), ("”", '"'), ("…", "..."), ("é", "e"), ("É", "e"), ("₽", "¥"), ("$", "¥")):
        text = text.replace(a, b)
    return text.lower()

def fnv(text):
    value = 14695981039346656037
    for byte in text.encode(): value = ((value ^ byte) * 1099511628211) & (2**64 - 1)
    return f"{value:016x}"

SAMPLES = {
    "species": [("ZIGZAGOON", "蛇纹熊"), ("Foe POOCHYENA", "对手的土狼犬"), ("Wild WURMPLE", "野生的刺尾虫"), ("BUDDY", "BUDDY"), ("Mr. Fluff", "Mr. Fluff")],
    "moves": [("TACKLE", "撞击"), ("FAINT ATTACK", "出奇一击"), ("PSYCHIC", "精神强念")],
    "items": [("POTION", "伤药"), ("POKé BALL", "精灵球"), ("ORAN BERRY", "橙橙果"), ("TM39", "招式学习器39")],
    "abilities": [("INTIMIDATE", "威吓"), ("SAND VEIL", "沙隐")],
    "types": [("FIRE", "火"), ("PSYCHIC", "超能力")],
    "natures": [("BOLD", "大胆")],
    "places": [("PETALBURG CITY", "橙华市"), ("ROUTE 101", "101号道路")],
    "trainers": [("YOUNGSTER CALVIN", "短裤小子 CALVIN"), ("LEADER ROXANNE", "道馆馆主杜娟"), ("TEAM AQUA GRUNT", "海洋队手下"), ("SR. AND JR. ANNA & MEG", "学姐与学妹 ANNA & MEG")],
    "stats": [("ATTACK", "攻击"), ("SP. DEF", "特防"), ("accuracy", "命中率")],
    "statuses": [("poison", "中毒"), ("confusion", "混乱")],
    "any": [("ZIGZAGOON", "蛇纹熊"), ("POTION", "伤药"), ("RUSTBORO CITY", "卡那兹市")],
    "raw": [("27", "27")],
}

def broken(text):
    """The cartridge breaks its lines where they are full, not where we would."""
    return "".join("\n" if c == " " and random.random() < 0.2 else c for c in text)

cases = []
def case(kind, english, chinese, **more): cases.append(dict(kind=kind, english=english, chinese=chinese, **more))
for key, value in pack["ui"].items(): case("app", key, value)
for key, value in game["ui"].items(): case("word", key, value)
for kind in ("species", "moves", "items", "abilities", "natures", "types", "places", "trainers", "stats", "statuses"):
    for key, value in game[kind].items(): case("name", key, value, term=kind)
for english, chinese in SAMPLES["species"][:4]: case("name", english, chinese, term="species")
for english, chinese in SAMPLES["trainers"]: case("name", english, chinese, term="trainers")
for key, value in game["exact"].items():
    case("text", broken(key.replace("{PLAYER}", "HARRY")), value.replace("{PLAYER}", "HARRY"))
for item in game["templates"]:
    args = item["args"]
    for turn in range(3):
        picks = [SAMPLES[a][(turn + n) % len(SAMPLES[a])] for n, a in enumerate(args)]
        if "[TH]M" in item["pattern"]: picks[0] = ("TM39", "招式学习器39")
        fill = iter(picks)
        english = re.sub(
            r"(\(\.\+\?\)|\(\[0-9\]\[0-9,\]\*\)|\(\[TH\]M\[0-9\]\+\))|(\\\{PLAYER\\\})|\\(.)|([\^$])",
            lambda m: next(fill)[0] if m.group(1) else "HARRY" if m.group(2) else m.group(3) or "", item["pattern"])
        chinese = item["replace"].replace("{PLAYER}", "HARRY")
        for n, pick in enumerate(picks, 1): chinese = chinese.replace("{%d}" % n, pick[1])
        case("text", broken(english), chinese)
# Nothing is half translated, and nothing is invented.
for text in ("I finally obtained the thing that I have always wanted.", "My brother used the whole afternoon!", "Hey, HARRY! Let's go!",
             "ZIGZAGOON and I are best friends!", "HELLO WORLD", "…"): case("text", text, text)
case("text", "HARRY found one POTION!", "MAY找到了1个伤药！".replace("MAY", "HARRY"))
case("text", "MAY used\nPOTION!", "MAY使用了伤药！", player="MAY")

problems = []
if not any(c["kind"] == "text" for c in cases): problems.append("no sentences in the pack")
known = {plain(k) for k in pack["ui"]} | {plain(k) for k in game["ui"]} | {plain(k) for k in game["exact"]}
asked = {}
for path in sorted(SOURCE.glob("ios/**/*.swift")):
    if "/Tests/" in str(path) or "/build/" in str(path): continue
    for name, text, place in re.findall(r'(I18n\.ui|emUI|\bwords)\(\s*"((?:\\.|[^"\\])*)"(?:,\s*in:\s*"(\w+)")?', path.read_text(encoding="utf-8")):
        # A word with its own meaning on one screen is listed as "style: Shift".
        if place and plain(f"{place}: {text}") in known: text = f"{place}: {text}"
        if "\\(" not in text: asked.setdefault(text.encode().decode("unicode_escape").encode("latin-1", "ignore").decode("utf-8", "ignore") if "\\u" in text else text, path.name)
missing = sorted((file, text) for text, file in asked.items() if plain(text) not in known)
for file, text in missing: problems.append(f"no Chinese for {text!r} in {file}")

with tempfile.TemporaryDirectory() as folder:
    folder = pathlib.Path(folder)
    (folder / "Localization").mkdir()
    shutil.copy(PACK, folder / "Localization")
    support = folder / "support"
    (support / "Languages").mkdir(parents=True)
    # The same code as in the app. Only the folder of imported packs is ours, so that a Mac
    # neither misses the packs of this test nor shows us the packs of its owner.
    code = (SOURCE / "ios/Platform/Engine/I18n.swift").read_text(encoding="utf-8")
    home = "URL.applicationSupportDirectory"
    if code.count(home) != 1: sys.exit(f"I18n.swift should name {home} once")
    (folder / "I18n.swift").write_text(code.replace(home, f'URL(fileURLWithPath: "{support}")'), encoding="utf-8")
    files = [folder / "I18n.swift", ROOT / "zh/main.swift"]
    if sys.platform != "darwin": files.append(ROOT / "zh/Linux.swift")
    swiftc = os.environ.get("SWIFTC", "swiftc")
    subprocess.run([swiftc, "-swift-version", "5", "-O", "-o", folder / "words", *files], check=True)
    for story in [None] + ([STORY] if STORY else []):
        todo = cases
        if story:
            shutil.copy(story, support / "Languages/zh-Hans.json")
            # A whole sentence of the story pack goes before a sentence with gaps of ours.
            told = json.loads(story.read_text(encoding="utf-8"))["games"]["emerald"].get("hashes", {})
            todo = [c for c in cases if c["kind"] != "text" or fnv(plain(c["english"])) not in told]
        (folder / "cases.json").write_text(json.dumps(todo, ensure_ascii=False), encoding="utf-8")
        print("with an imported story pack:" if story else "the app's own words:", end=" ", flush=True)
        run = subprocess.run([folder / "words", folder / "cases.json"])
        if run.returncode: problems.append("some entries come out wrong")

    # A made-up pack with the names that fan translations use. The right name of one twin is the
    # wrong name of the other, and a sentence of our own pack keeps its names.
    told = {"TATE: We are the twins!": "小南：我们是双胞胎！", "LIZA: We are the twins!": "小兰：我们是双胞胎！",
            "GLACIA: Come in, {PLAYER}.": "小枫：进来吧，{PLAYER}。", "MR. BRINEY: To BRINEY'S ship!": "布里尼先生：上布里尼的船！"}
    want = ["小枫：我们是双胞胎！", "小南：我们是双胞胎！", "波妮：进来吧，HARRY。", "哈奇老人：上哈奇的船！"]
    gaps = [{"pattern": "^TATE has seen (.+?) and told LIZA\\.$", "replace": "小南见到了{1}，告诉了小兰。", "args": ["species"]}]
    made = {"schema": 1, "code": "zh-Hans", "nativeName": "test", "isCJK": True,
            "games": {"emerald": {"exact": told, "templates": gaps}}}
    (support / "Languages/zh-Hans.json").write_text(json.dumps(made, ensure_ascii=False), encoding="utf-8")
    todo = [dict(kind="text", english=broken(a.replace("{PLAYER}", "HARRY")), chinese=b) for a, b in zip(told, want)]
    todo += [dict(kind="text", english="TATE has seen ZIGZAGOON and told LIZA.", chinese="小枫见到了蛇纹熊，告诉了小南。"),
             dict(kind="name", english="TATE&LIZA", chinese=game["trainers"]["TATE&LIZA"], term="trainers")]
    (folder / "cases.json").write_text(json.dumps(todo, ensure_ascii=False), encoding="utf-8")
    print("names of an imported pack:", end=" ", flush=True)
    run = subprocess.run([folder / "words", folder / "cases.json"])
    if run.returncode: problems.append("a name of an imported pack comes out wrong")

print(f"{len(asked)} words asked for in the source, {len(missing)} without Chinese")
if problems: sys.exit("\n".join(problems))
