#!/usr/bin/env python3
"""マップ診断の公開ページを作り直す。
使い方: python3 build.py <recordsの書き出し.txt> <actsの書き出し.txt>
書き出しは db_list の as_file で作ったもの（1行1JSON）。"""
import json, sys, os, datetime

HERE = os.path.dirname(os.path.abspath(__file__))

STORES = [{"id":"s_esaka","name":"江坂"},{"id":"s_esakaminami","name":"江坂南"},
          {"id":"s_fukushima","name":"福島"},{"id":"s_honmachi","name":"本町"},
          {"id":"s_ibaraki","name":"茨木"},{"id":"s_katsuragawa","name":"桂川"},
          {"id":"s_moriguchi","name":"守口"},{"id":"s_sumiyoshi","name":"住吉"}]

def load(path):
    rows = []
    for line in open(path, encoding="utf-8"):
        line = line.strip()
        if not line:
            continue
        o = json.loads(line)
        rows.append({"id": o["id"], **o["data"]})
    return rows

def main():
    if len(sys.argv) < 3:
        sys.exit("使い方: python3 build.py <records.txt> <acts.txt>")
    recs = load(sys.argv[1])
    acts = load(sys.argv[2])
    actmap = {a["id"]: {k: v for k, v in a.items() if k != "id"} for a in acts}
    payload = {"stores": STORES, "records": recs, "acts": actmap,
               "builtAt": datetime.date.today().isoformat()}
    blob = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")

    tpl = open(os.path.join(HERE, "template.html"), encoding="utf-8").read()
    marker = '<script src="data.js"></script>'
    if marker not in tpl:
        sys.exit("template.html に差し込み口がありません")
    out = tpl.replace(marker, "<script>window.MAPDATA=" + blob + ";</script>")
    open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(out)

    months = sorted({r["ym"] for r in recs})
    print("店舗 %d ／ 記録 %d ／ やったこと %d" % (len(STORES), len(recs), len(actmap)))
    print("月:", months)
    print("index.html %d バイト" % os.path.getsize(os.path.join(HERE, "index.html")))

main()
