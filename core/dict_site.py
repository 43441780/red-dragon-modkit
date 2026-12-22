"""Build a standalone, searchable Chinese NDF field dictionary (single HTML file).

Input : data/reports/schema_reference.json  (375 classes / 1,996 properties)
Output: docs/ndf_dict.html                   (self-contained, works offline via file://)
        data/reports/ndf_dictionary.json     (compact export for other tools)

    python core\\dict_site.py
    python core\\dict_site.py --open   # try to open in the default browser
"""
import argparse
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REF = os.path.join(ROOT, "data", "reports", "schema_reference.json")
OUT_HTML = os.path.join(ROOT, "docs", "ndf_dict.html")
OUT_JSON = os.path.join(ROOT, "data", "reports", "ndf_dictionary.json")

HTML_HEAD = """<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8">
<title>WGRD NDF 字段词典</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
:root{--bg:#12161c;--panel:#1a2029;--panel2:#222a36;--line:#2d3948;--fg:#dbe3ee;--dim:#8b98aa;--acc:#5aa9ff;--gold:#e9c46a}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--fg);font:13px/1.55 "Segoe UI",system-ui,sans-serif}
header{position:sticky;top:0;z-index:5;background:var(--panel);border-bottom:1px solid var(--line);padding:10px 16px;display:flex;gap:14px;align-items:center;flex-wrap:wrap}
header h1{font-size:16px;margin:0}
header .stat{color:var(--dim);font-family:ui-monospace,Consolas,monospace;font-size:12px}
header input{flex:1;min-width:220px;background:var(--panel2);border:1px solid var(--line);color:var(--fg);border-radius:5px;padding:6px 10px;font:inherit}
header label{color:var(--dim);font-size:12px;display:flex;gap:4px;align-items:center}
main{padding:10px 16px 60px}
.cls{margin:12px 0 4px;padding:6px 10px;background:var(--panel);border:1px solid var(--line);border-radius:6px;display:flex;gap:10px;align-items:baseline}
.cls .name{font-family:ui-monospace,Consolas,monospace;font-size:14px;color:var(--acc)}
.cls .obj{color:var(--dim);font-size:12px}
table{width:100%;border-collapse:collapse;margin:0 0 14px}
th,td{padding:5px 8px;border-bottom:1px solid var(--line);vertical-align:top;text-align:left}
th{color:var(--dim);font-weight:500;font-size:12px;background:#161c24}
td.prop{font-family:ui-monospace,Consolas,monospace;white-space:nowrap;width:24%}
td.type{font-family:ui-monospace,Consolas,monospace;font-size:12px;color:var(--dim);white-space:nowrap}
td.fill{white-space:nowrap;font-family:ui-monospace,Consolas,monospace;font-size:12px;color:var(--dim)}
td.mean{width:38%}
td.samp{font-family:ui-monospace,Consolas,monospace;font-size:11px;color:var(--dim);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:320px}
.tag-auto{color:var(--gold)}
.more{color:var(--acc);cursor:pointer;padding:4px 8px;font-size:12px}
.empty{color:var(--dim);padding:20px}
footer{position:fixed;bottom:0;left:0;right:0;background:var(--panel);border-top:1px solid var(--line);padding:4px 16px;color:var(--dim);font-size:11px;font-family:ui-monospace,Consolas,monospace}
</style></head><body>
<header>
  <h1>WGRD NDF 字段词典</h1>
  <span class="stat" id="stat"></span>
  <input id="q" placeholder="搜索 类名 / 属性名 / 含义 / 样例…（例：Ammunition、装甲、turret）" autofocus>
  <label><input type="checkbox" id="onlycur"> 只看人工确认</label>
</header>
<main id="out"></main>
<footer>来源：everything.ndfbin 的 375 类 / 1996 属性全量统计 · 无标记=人工确认，带（直译）标记=按名直译待验证 · 生成自 core/dict_site.py</footer>
<script id="data" type="application/json">__DATA__</script>
<script>
"""

HTML_JS = r"""
let D = JSON.parse(document.getElementById('data').textContent);
const out = document.getElementById('out');
const q = document.getElementById('q');
const onlycur = document.getElementById('onlycur');
function esc(s){return String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]))}
function render(){
  const s = q.value.trim().toLowerCase();
  let rows=0, cls=0;
  let html='';
  for (const c of D.classes) {
    const cm = !s || c.n.toLowerCase().includes(s);
    const ps = c.p.filter(p => {
      if (onlycur.checked && p[6] !== 'curated') return false;
      if (!s || cm) return true;
      return (p[0]+' '+p[4]+' '+p[7]).toLowerCase().includes(s);
    });
    if (!ps.length) continue;
    cls++; rows += ps.length;
    const show = ps.slice(0, 60);
    html += '<div class="cls"><span class="name">'+esc(c.n)+'</span><span class="obj">'+c.o+' 个实例 · '+c.p.length+' 个属性 · 命中 '+ps.length+'</span></div>';
    html += '<table><tr><th>属性</th><th>类型</th><th>使用率</th><th>含义</th><th>样例</th></tr>';
    for (const p of show) {
      const auto = p[6] !== 'curated';
      const m = esc(p[4]).replace(/（直译[^）]*）/g, x => '<span class="tag-auto">'+x+'</span>');
      html += '<tr><td class="prop">'+esc(p[0])+'</td><td class="type">'+esc(p[1])+'</td>'+
              '<td class="fill">'+p[2]+'%</td><td class="mean">'+(auto?m:esc(p[4]))+'</td>'+
              '<td class="samp">'+esc((p[5]||[]).join('; '))+'</td></tr>';
    }
    html += '</table>';
    if (ps.length > show.length) html += '<div class="more">… 还有 '+(ps.length-show.length)+' 个属性（搜索缩小范围）</div>';
  }
  out.innerHTML = html || '<div class="empty">没有匹配</div>';
  document.getElementById('stat').textContent = D.classes.length+' 类 · '+D.total+' 属性 · 命中 '+rows+' 行';
}
q.addEventListener('input', render);
onlycur.addEventListener('change', render);
render();
</script></body></html>
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--open", action="store_true")
    args = ap.parse_args()
    ref = json.load(open(REF, encoding="utf-8"))
    classes = []
    total = 0
    for cname, d in sorted(ref.items(), key=lambda kv: -kv[1]["objects"]):
        rows = []
        for r in d["props"]:
            src = r.get("meaning_source", "auto-partial")
            rows.append([r["prop"], r["type"], int(round(r["fill"] * 100)), "",
                         r["meaning"], r.get("samples", [])[:2], src,
                         " ".join((r.get("samples") or [])[:2])[:120]])
            total += 1
        classes.append({"n": cname, "o": d["objects"], "p": rows})
    data = {"classes": classes, "total": total}
    blob = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    blob = blob.replace("</", "<\\/")
    html = HTML_HEAD.replace("__DATA__", blob) + HTML_JS
    os.makedirs(os.path.dirname(OUT_HTML), exist_ok=True)
    open(OUT_HTML, "w", encoding="utf-8").write(html)
    json.dump(data, open(OUT_JSON, "w", encoding="utf-8"), ensure_ascii=False,
              separators=(",", ":"))
    print("classes: %d  props: %d  -> %s (%.0f KB)" % (
        len(classes), total, OUT_HTML, os.path.getsize(OUT_HTML) / 1024.0))
    if args.open:
        import webbrowser
        webbrowser.open("file:///" + OUT_HTML.replace("\\", "/"))


if __name__ == "__main__":
    main()
