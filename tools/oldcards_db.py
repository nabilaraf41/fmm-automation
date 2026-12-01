"""Owner 2 Dec: archive of old FIFA Mobile 17-20 card art (renders per season + every archived card) on the PC.
Output: assets/oldcards/db/<player>/... (gitignored, ~MBs) + content/oldcards_db.json index (committed)."""
import json, re, sys, time, requests
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "assets" / "oldcards" / "db"
IDX = ROOT / "content" / "oldcards_db.json"
CDN = "https://cdn-p2.frzdb.net/fifamobile/images/"
PLAYERS = {  # EA ids
 "Messi": 158023, "Cristiano Ronaldo": 20801, "Modric": 177003, "Van Dijk": 203376, "Salah": 209331, "Mbappe": 231747,
 "Griezmann": 194765, "Neymar": 190871, "Lewandowski": 188545, "De Bruyne": 192985, "Hazard": 183277, "Kane": 202126,
 "Mane": 208722, "Alisson": 212831, "Varane": 201535, "Benzema": 165153, "Sterling": 202652, "Suarez": 176580,
 "Courtois": 192119, "Ramos": 155862, "Ibrahimovic": 41236, "Reus": 188350, "Robben": 9014, "Bale": 173731,
 # Real Madrid 2017-19
 "Marcelo": 176676, "Kroos": 182521, "Isco": 197781, "Casemiro": 200145, "Carvajal": 204963, "Asensio": 220834,
 "Keylor Navas": 193041, "Vinicius Jr": 238794, "Valverde": 239053, "Nacho": 199304, "Lucas Vazquez": 208618,
 # Barcelona 2017-19
 "Pique": 152729, "Busquets": 189511, "Rakitic": 168651, "Jordi Alba": 189332, "Coutinho": 189242, "Dembele": 231443,
 "Ter Stegen": 192448, "Iniesta": 41, "Umtiti": 213331, "Sergi Roberto": 199564, "Arthur": 230658, "Frenkie de Jong": 228702,
 "Lenglet": 220793, "Vidal": 181872, "Semedo": 227928, "Paulinho": 184943, "Ansu Fati": 253004,
}
SEARCH = ["messi", "Ronaldo", "modric", "Rona", "mess", "Son", "henry", "Pele", "carles%20puyol", "Dybala", "Mba",
          "mertens", "traore", "gnabry", "Alexander-arnold"]
SEARCH_TS = {}


def get(url, f):
    if f.exists():
        return True
    m = re.search(r"((?:players|backgrounds|clubLogos)_\d\d/[^?]+\.png)", url)  # dead hosts -> the live card CDN
    if m:
        url = CDN + m.group(1)
    try:
        r = requests.get(url, timeout=60)
    except Exception:
        return False
    if r.status_code != 200 or len(r.content) < 500 or not r.content[:4] == b"\x89PNG":
        return False
    f.parent.mkdir(parents=True, exist_ok=True); f.write_bytes(r.content); return True


def main():
    idx = {}
    eid_name = {v: k for k, v in PLAYERS.items()}
    for name, eid in PLAYERS.items():  # base renders every season
        d = DB / name.replace(" ", "_"); got = []
        for s in ("17", "18", "19", "20"):
            for suf in ("", "_AS"):
                if get(f"{CDN}players_{s}/p{eid}{suf}.png", d / f"fm{s}_p{eid}{suf}.png"):
                    got.append(f"fm{s}_p{eid}{suf}.png")
        idx[name] = {"ea_id": eid, "files": got, "cards": []}
        print(name, len(got)); time.sleep(0.2)
    cdx = requests.get("https://web.archive.org/cdx/search/cdx", params={"url": "fifarenderz.com/advanced_search.php*",
          "fl": "timestamp,original", "filter": "statuscode:200", "collapse": "urlkey", "limit": 500}, timeout=60).text.split("\n")
    for line in filter(None, cdx):  # every archived search: all its cards for our players
        ts, url = line.split(" ", 1)
        try:
            cards = requests.get(f"https://web.archive.org/web/{ts}id_/{url}", timeout=60).json()
        except Exception:
            continue
        for c in cards if isinstance(cards, list) else []:
            pid = int(c.get("playerId") or 0); name = eid_name.get(pid)
            if not name:
                continue
            season = re.search(r"players_(\d\d)", c.get("image", "")) or re.search(r"_(\d\d)/", c.get("background", ""))
            s = season.group(1) if season else "19"
            d = DB / name.replace(" ", "_")
            bg = d / f"fm{s}_{c['id']}_bg.png"; pl = d / f"fm{s}_{c['id']}_player.png"
            if get(re.sub(r"^.*?(https://)", r"\1", c["background"]).split("?")[0], bg) and \
               get(re.sub(r"^.*?(https://)", r"\1", c["image"]).split("?")[0], pl):
                entry = {"id": c["id"], "season": f"FIFA Mobile {s}", "ovr": c.get("rating"), "pos": c.get("position"),
                         "program": c.get("program"), "club": c.get("club"), "bg": bg.name, "player": pl.name}
                if entry not in idx[name]["cards"]:
                    idx[name]["cards"].append(entry)
        time.sleep(0.5)
    IDX.write_text(json.dumps(idx, indent=1, ensure_ascii=False), encoding="utf-8")
    print("cards:", sum(len(v["cards"]) for v in idx.values()), "renders:", sum(len(v["files"]) for v in idx.values()))


if __name__ == "__main__":
    main()
