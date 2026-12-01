#!/usr/bin/env python3
"""Monta guia/index.html (PT), guia/en/ e guia/es/ a partir de conteudo/<lang>.json.
Uso: python3 scripts/build.py [pt en es]   (sem argumento: todos os idiomas cujo JSON existir)
Também gera uma página por pergunta em guia/[<lang>/]p/<id>/ quando a pergunta tem "detalhe"."""
import json, html, pathlib

RAIZ = pathlib.Path(__file__).resolve().parent.parent
SLUG = "ia-20-respostas"
REPO = f"https://github.com/linnoff88-dev/{SLUG}"
BASE = f"https://linnoff88-dev.github.io/arckhe-ia-20-respostas/
LANGS = {"pt": ("pt-BR", "guia/index.html", ""), "en": ("en", "guia/en/index.html", "en"), "es": ("es", "guia/es/index.html", "es")}
E = html.escape

CSS = r"""
:root{--bg:#0a0a14;--bg2:#14141f;--card:#1a1a2e;--line:#26263a;--txt:#e8e6e0;--mut:#9a97a8;--amb:#FACC15;--amb2:#fde68a;--sky:#697B93;--pro:#cbd5e1;--ok:#34d399;--bad:#f87171;color-scheme:dark}
body.light{--bg:#0a0a14;--bg2:#14141f;--card:#fff;--line:#e1e3ea;--txt:#1a1a22;--mut:#5b5b68;--amb:#854d0e;--amb2:#AA85B1;--sky:#697B93;--pro:#b45309;--ok:#047857;--bad:#b91c1c;color-scheme:light}
body.light .hero .glow{opacity:.5}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--txt);font:16px/1.65 Inter,system-ui,sans-serif;-webkit-font-smoothing:antialiased}
h1,h2,h3{font-family:Sora,sans-serif;line-height:1.15;margin:0}
a{color:var(--amb);text-decoration:none}
.wrap{max-width:1160px;margin:0 auto;padding:0 22px}
.mut{color:var(--mut)}.amb{color:var(--amb)}
body.light .amb{color:var(--txt);background:linear-gradient(transparent 55%,#FACC15 55%)}
.chip{display:inline-block;font-size:.75rem;letter-spacing:.14em;text-transform:uppercase;color:var(--amb);font-weight:600;font-family:Sora}
nav{position:sticky;top:0;z-index:30;backdrop-filter:blur(12px);background:rgba(12,12,16,.78);border-bottom:1px solid var(--line)}
body.light nav{background:rgba(246,247,249,.85)}
nav .wrap{display:flex;align-items:center;gap:22px;height:60px}
nav .brand{display:flex;align-items:center;gap:8px;font-family:Sora;font-weight:800;letter-spacing:-.02em;color:var(--amb);white-space:nowrap}
nav .sep{color:var(--mut);opacity:.45}
nav .ARCKHÉ{color:var(--sky);font-weight:600;font-size:.88rem;font-family:Sora}
nav .pro{color:var(--pro);font-weight:600;font-size:.88rem;font-family:Sora}
nav .clubpro{display:inline-flex;align-items:center;gap:6px}
nav .links{margin-left:auto;display:flex;align-items:center;gap:20px;font-size:.92rem}
nav .links a.sec{color:var(--mut)}nav .links a.sec:hover{color:var(--txt)}
.lang{display:inline-flex;gap:2px;font-family:Sora;font-size:.78rem}
.lang a{color:var(--mut);padding:.2em .45em;border-radius:6px}.lang a.on{color:var(--amb);background:rgba(250,204,21,.12)}
.tgl{background:var(--bg2);border:1px solid var(--line);color:var(--txt);width:38px;height:38px;border-radius:10px;cursor:pointer;display:inline-flex;align-items:center;justify-content:center;font-size:1.05rem}
.btn{display:inline-block;background:#FACC15;color:#1a1206;font-weight:600;padding:.6em 1.05em;border-radius:10px;font-family:Sora}
.btn.ghost{background:transparent;color:var(--txt);border:1px solid var(--line)}
@media(max-width:860px){nav .links a.sec{display:none}}
@media(max-width:560px){nav .wrap{gap:8px;padding:8px 14px;height:auto;flex-wrap:wrap}nav .links{gap:8px;margin-left:0;width:100%;justify-content:space-between}nav .btn{padding:.45em .7em;font-size:.82rem}.tgl{width:34px;height:34px}}
.hero{position:relative;overflow:hidden;border-bottom:1px solid var(--line)}
.hero .glow{position:absolute;inset:-40% -20% auto auto;width:70%;height:600px;background:radial-gradient(closest-side,rgba(250,204,21,.16),transparent 70%);pointer-events:none}
.hero .wrap{display:grid;grid-template-columns:1.05fr .95fr;gap:40px;align-items:center;padding:70px 22px}
.hero h1{font-size:clamp(2.1rem,5vw,3.4rem);font-weight:800;letter-spacing:-.025em}
.hero p.lead{font-size:1.15rem;color:var(--mut);margin:1.1em 0 1.6em;max-width:38ch}
.hero .cta{display:flex;gap:12px;flex-wrap:wrap}
.hero figure{margin:0;border-radius:16px;overflow:hidden;border:1px solid var(--line);box-shadow:0 30px 80px -30px #000}
.hero figure img{width:100%;height:auto;display:block}
@media(max-width:780px){.hero .wrap{grid-template-columns:1fr;padding:44px 22px}}
.resumo{padding:38px 0 34px;border-bottom:1px solid var(--line)}
.resumo p{font-size:1.1rem;line-height:1.7;max-width:74ch;margin:.55em 0 0}
section{padding:60px 0;border-bottom:1px solid var(--line)}
section h2{font-size:clamp(1.5rem,3.4vw,2.1rem);font-weight:800;letter-spacing:-.02em}
section .sub{color:var(--mut);margin:.6em 0 2em;max-width:62ch}
.grid{display:grid;gap:16px}.g4{grid-template-columns:repeat(4,1fr)}.g2{grid-template-columns:repeat(2,1fr)}
@media(max-width:900px){.g4{grid-template-columns:1fr 1fr}}
@media(max-width:540px){.g2,.g4{grid-template-columns:1fr}}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:20px;min-width:0}
a.card{color:var(--txt);transition:border-color .2s,transform .2s}a.card:hover{border-color:var(--amb);transform:translateY(-2px)}
.card h3{font-size:1.02rem;margin-bottom:.4em}.card p{color:var(--mut);font-size:.92rem;margin:0}
.card .ic{font-size:1.4rem;display:block;margin-bottom:.4em}
.card .n{font-family:Sora;font-size:.75rem;color:var(--amb);letter-spacing:.1em;text-transform:uppercase}
.big{margin:0 0 26px;border-radius:16px;overflow:hidden;border:1px solid var(--line)}.big img{width:100%;display:block}
.rapido ol{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:1fr 1fr;gap:10px 22px;counter-reset:q}
@media(max-width:760px){.rapido ol{grid-template-columns:1fr}}
.rapido li{counter-increment:q;display:grid;grid-template-columns:38px minmax(0,1fr);gap:12px;padding:12px 0;border-bottom:1px solid var(--line)}
.rapido li:before{content:counter(q,decimal-leading-zero);font-family:Sora;font-weight:800;color:var(--amb);font-size:.95rem}
.rapido a{color:var(--txt);font-weight:600;font-family:Sora;font-size:.95rem;line-height:1.35}.rapido a:hover{color:var(--amb)}
.rapido span{display:block;color:var(--mut);font-size:.9rem;margin-top:.25em}
.rapido span a.det{display:inline;font-family:Inter;font-weight:600;font-size:.85rem;color:var(--amb);white-space:nowrap}
.sec-h{display:flex;align-items:center;gap:12px;margin-bottom:1.6em}.sec-h .ic{font-size:1.8rem}
.q{display:grid;grid-template-columns:minmax(0,.95fr) minmax(0,1.05fr);gap:34px;padding:34px 0;border-top:1px solid var(--line);scroll-margin-top:70px}
.q:first-of-type{border-top:none}
@media(max-width:880px){.q{grid-template-columns:1fr;gap:20px}}
.q figure{margin:0;border-radius:14px;overflow:hidden;border:1px solid var(--line);aspect-ratio:16/9;background:var(--bg2)}
.q figure img{width:100%;height:100%;object-fit:cover;display:block}
.q .side{position:sticky;top:80px;align-self:start;display:flex;flex-direction:column;gap:16px}
@media(max-width:880px){.q .side{position:static;order:2}}
.q h3{font-size:clamp(1.2rem,2.4vw,1.5rem);font-weight:800;letter-spacing:-.015em;margin:.35em 0 .8em}
.q .curta{background:rgba(250,204,21,.08);border:1px solid rgba(250,204,21,.35);border-left:4px solid #FACC15;border-radius:12px;padding:14px 16px;font-weight:600;font-size:1.04rem}
body.light .q .curta{background:#fff8d6;border-color:#f3d97a}
.q .curta small{display:block;font-family:Sora;font-size:.72rem;letter-spacing:.12em;text-transform:uppercase;color:var(--amb);font-weight:600;margin-bottom:.3em}
.q .lbl{font-family:Sora;font-size:.75rem;letter-spacing:.12em;text-transform:uppercase;color:var(--mut);font-weight:600;margin:1.4em 0 .4em}
.q .texto p{margin:.5em 0;max-width:68ch}
.q ul.pontos{margin:.4em 0 0;padding:0;list-style:none}
.q ul.pontos li{padding:.35em 0 .35em 1.6em;position:relative}
.q ul.pontos li:before{content:"→";position:absolute;left:0;color:var(--amb);font-weight:700}
.diag{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:18px;overflow:hidden}
.diag .dt{font-family:Sora;font-size:.72rem;letter-spacing:.12em;text-transform:uppercase;color:var(--mut);font-weight:600;margin-bottom:12px}
.diag [data-i]{opacity:0;transform:translateY(10px);transition:opacity .5s ease,transform .5s ease;transition-delay:calc(var(--i)*220ms)}
.diag.vis [data-i]{opacity:1;transform:none}
/* fluxo */
.df{display:flex;flex-direction:column;gap:0}
.df .st{display:flex;align-items:center;gap:12px;background:var(--bg2);border:1px solid var(--line);border-radius:10px;padding:10px 12px;font-family:Sora;font-weight:600;font-size:.9rem}
.df .st b{flex:0 0 26px;height:26px;border-radius:8px;background:#FACC15;color:#1a1206;display:flex;align-items:center;justify-content:center;font-size:.8rem}
.df .ar{height:22px;width:2px;margin-left:24px;background:repeating-linear-gradient(to bottom,var(--amb) 0 4px,transparent 4px 8px);background-size:2px 8px;animation:dash 1s linear infinite}
@keyframes dash{to{background-position:0 8px}}
/* compara */
.dc{display:grid;gap:12px}.dc.c2{grid-template-columns:1fr 1fr}.dc.c3{grid-template-columns:1fr 1fr 1fr}
@media(max-width:520px){.dc.c2,.dc.c3{grid-template-columns:1fr}}
.dc .col{background:var(--bg2);border:1px solid var(--line);border-radius:10px;padding:12px;min-width:0}
.dc .col h4{margin:0 0 .5em;font-family:Sora;font-size:.92rem;display:flex;gap:6px;align-items:center}
.dc .col.bom{border-color:var(--ok)}.dc .col.bom h4 .t{color:var(--ok)}
.dc .col.alerta{border-color:var(--bad)}.dc .col.alerta h4 .t{color:var(--bad)}
.dc .col ul{margin:0;padding:0;list-style:none;font-size:.88rem;color:var(--mut)}
.dc .col li{padding:.25em 0}
/* camadas */
.dl{display:flex;justify-content:center}
.dl .ly{border:1px dashed var(--line);border-radius:16px;padding:26px 12px 12px;position:relative;width:100%;text-align:center}
.dl .ly>span{position:absolute;top:6px;left:0;right:0;font-family:Sora;font-size:.8rem;font-weight:600;color:var(--mut)}
.dl .core{border:none;padding:16px;background:#FACC15;color:#1a1206;border-radius:12px;font-family:Sora;font-weight:800;animation:pulse 2.4s ease-in-out infinite}
@keyframes pulse{50%{box-shadow:0 0 0 10px rgba(250,204,21,.12)}}
/* ciclo */
.dy{position:relative;width:min(340px,100%);aspect-ratio:1;margin:0 auto}
.dy .ring{position:absolute;inset:18%;border:2px dashed var(--line);border-radius:50%}
.dy .orb{position:absolute;inset:18%;animation:spin 6s linear infinite}
.dy .orb:after{content:"";position:absolute;top:-7px;left:calc(50% - 7px);width:14px;height:14px;border-radius:50%;background:#FACC15;box-shadow:0 0 14px #FACC15}
@keyframes spin{to{transform:rotate(360deg)}}
.dy .nd{position:absolute;width:40%;translate:-50% -50%;background:var(--bg2);border:1px solid var(--line);border-radius:10px;padding:7px 8px;font-family:Sora;font-weight:600;font-size:.78rem;text-align:center;line-height:1.25}
.dy .nd b{color:var(--amb)}
/* tempo */
.dtm{position:relative;display:grid;gap:10px}
.dtm .mk{display:grid;grid-template-columns:20px minmax(0,1fr);gap:12px;align-items:start}
.dtm .mk i{width:16px;height:16px;border-radius:50%;border:3px solid #FACC15;margin-top:4px;background:var(--bg)}
.dtm .mk:last-child i{border-style:dashed}
.dtm .mk strong{font-family:Sora;display:block}.dtm .mk span{color:var(--mut);font-size:.88rem}
/* barras */
.db .br{margin:8px 0}.db .br .l{display:flex;justify-content:space-between;font-size:.86rem;font-family:Sora;font-weight:600}
.db .br .tr{height:14px;background:var(--bg2);border-radius:999px;overflow:hidden;margin-top:4px}
.db .br .fl{height:100%;width:0;background:#FACC15;border-radius:999px;transition:width 1.1s cubic-bezier(.2,.7,.2,1);transition-delay:calc(var(--i)*250ms)}
.db .br:nth-child(3) .fl{background:var(--ok)}
.diag.vis .db .fl{width:var(--w)}
.db .nota{margin-top:10px;font-size:.86rem;color:var(--mut)}
@media(prefers-reduced-motion:reduce){.diag [data-i]{opacity:1;transform:none;transition:none}.df .ar,.dy .orb,.dl .core{animation:none}.db .fl{width:var(--w)!important;transition:none}}
.aviso{border:1px solid var(--line);border-left:4px solid var(--bad);border-radius:12px;padding:14px 16px;color:var(--mut);font-size:.92rem;margin-top:22px}
.topo{display:inline-block;margin-top:10px;font-size:.85rem;color:var(--mut)}
footer{padding:46px 0;text-align:center;color:var(--mut);font-size:.9rem}
.pill{display:inline-block;border:1px solid var(--line);border-radius:999px;padding:.3em .8em;font-size:.78rem;color:var(--mut);margin:3px}
/* detalhe + relacionados */
.q .acoes{display:flex;flex-wrap:wrap;gap:12px;align-items:center;margin-top:1.4em}
.btn.mais{font-size:.92rem}
ul.rel{list-style:none;margin:.4em 0 0;padding:0;display:grid;gap:8px}
ul.rel li a{display:flex;gap:10px;align-items:baseline;background:var(--card);border:1px solid var(--line);border-radius:10px;padding:9px 12px;color:var(--txt);transition:border-color .2s}
ul.rel li a:hover{border-color:var(--amb)}
ul.rel .tp{flex:0 0 auto;font-family:Sora;font-size:.66rem;letter-spacing:.1em;text-transform:uppercase;font-weight:700;color:#1a1206;background:#FACC15;border-radius:6px;padding:.15em .5em}
ul.rel .tp.curso{background:var(--sky);color:#04121c}
ul.rel .nm{font-family:Sora;font-weight:600;font-size:.92rem}
ul.rel .ds{display:block;color:var(--mut);font-size:.86rem;font-weight:400;font-family:Inter;margin-top:.15em}
.rel-vazio,.rel-nota{color:var(--mut);font-size:.88rem;margin:.4em 0 0}
.det{max-width:820px;margin:0 auto;padding:0 22px}
.det .volta{display:inline-block;margin:28px 0 18px;color:var(--mut);font-size:.9rem}.det .volta:hover{color:var(--amb)}
.det h1{font-size:clamp(1.7rem,4.4vw,2.5rem);font-weight:800;letter-spacing:-.02em;margin:.35em 0 .7em}
.det .curta{background:rgba(250,204,21,.08);border:1px solid rgba(250,204,21,.35);border-left:4px solid #FACC15;border-radius:12px;padding:14px 16px;font-weight:600;font-size:1.06rem}
body.light .det .curta{background:#fff8d6;border-color:#f3d97a}
.det .curta small{display:block;font-family:Sora;font-size:.72rem;letter-spacing:.12em;text-transform:uppercase;color:var(--amb);font-weight:600;margin-bottom:.3em}
.det figure{margin:24px 0;border-radius:16px;overflow:hidden;border:1px solid var(--line);aspect-ratio:16/9;background:var(--bg2)}
.det figure img{width:100%;height:100%;object-fit:cover;display:block}
.det .intro{font-size:1.12rem;line-height:1.7}
.det h2{font-size:clamp(1.25rem,2.8vw,1.55rem);font-weight:800;letter-spacing:-.015em;margin:1.8em 0 .5em}
.det p{margin:.6em 0;max-width:70ch}
.det .lbl{font-family:Sora;font-size:.75rem;letter-spacing:.12em;text-transform:uppercase;color:var(--mut);font-weight:600;margin:2em 0 .5em}
.det .ex{background:var(--card);border:1px solid var(--line);border-left:4px solid var(--sky);border-radius:12px;padding:14px 16px;margin:1em 0}
.det .ex small{display:block;font-family:Sora;font-size:.72rem;letter-spacing:.12em;text-transform:uppercase;color:var(--sky);font-weight:600;margin-bottom:.3em}
.det ol.passos{counter-reset:p;list-style:none;padding:0;margin:.4em 0}
.det ol.passos li{counter-increment:p;position:relative;padding:.55em 0 .55em 2.6em;border-bottom:1px solid var(--line)}
.det ol.passos li:before{content:counter(p);position:absolute;left:0;top:.5em;width:1.8em;height:1.8em;border-radius:8px;background:#FACC15;color:#1a1206;font-family:Sora;font-weight:800;font-size:.85rem;display:flex;align-items:center;justify-content:center}
.det ul.erros,.det ul.pontos{list-style:none;padding:0;margin:.4em 0}
.det ul.erros li,.det ul.pontos li{position:relative;padding:.4em 0 .4em 1.7em}
.det ul.erros li:before{content:"✗";position:absolute;left:0;color:var(--bad);font-weight:700}
.det ul.pontos li:before{content:"→";position:absolute;left:0;color:var(--amb);font-weight:700}
.det .diag{margin:1.4em 0}
.det .pn{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:40px 0 50px}
.det .pn a{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px 14px;color:var(--txt);font-family:Sora;font-weight:600;font-size:.9rem;line-height:1.35}
.det .pn a:hover{border-color:var(--amb)}.det .pn a small{display:block;color:var(--mut);font-weight:400;font-size:.75rem;margin-bottom:.2em}
.det .pn a.nx{text-align:right;grid-column:2}
@media(max-width:560px){.det .pn{grid-template-columns:1fr}.det .pn a.nx{grid-column:1}}
"""

JS = r"""
(function(){var K='%s-theme',b=document.body,t=document.getElementById('themeToggle');
if(localStorage.getItem(K)==='light'){b.classList.add('light');t.textContent='☀️';}
t.addEventListener('click',function(){var l=b.classList.toggle('light');t.textContent=l?'☀️':'🌙';localStorage.setItem(K,l?'light':'dark');});
var ds=document.querySelectorAll('.diag');
if(!('IntersectionObserver' in window)){ds.forEach(function(d){d.classList.add('vis')});return;}
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('vis');io.unobserve(e.target);}})},{threshold:.25});
ds.forEach(function(d){io.observe(d)});})();
""" % SLUG

MARCA = {"bom": "✓", "alerta": "✗", "neutro": "•"}


def diag(d, ui):
    t = d["tipo"]
    h = f'<div class="diag"><div class="dt">{E(ui["ilustra"])}</div>'
    if t == "fluxo":
        parts = []
        for i, p in enumerate(d["passos"]):
            if i:
                parts.append(f'<div class="ar" data-i style="--i:{i}" aria-hidden="true"></div>')
            parts.append(f'<div class="st" data-i style="--i:{i}"><b>{i+1}</b>{E(p)}</div>')
        h += '<div class="df">' + "".join(parts) + "</div>"
    elif t == "compara":
        cols = d["cols"]
        h += f'<div class="dc c{len(cols)}">'
        for i, c in enumerate(cols):
            tom = c.get("tom", "neutro")
            lis = "".join(f"<li>{E(x)}</li>" for x in c["itens"])
            h += f'<div class="col {tom}" data-i style="--i:{i}"><h4><span class="t" aria-hidden="true">{MARCA[tom]}</span>{E(c["t"])}</h4><ul>{lis}</ul></div>'
        h += "</div>"
    elif t == "camadas":
        cs = d["camadas"]
        inner = f'<div class="ly core" data-i style="--i:0">{E(cs[0])}</div>'
        for i, c in enumerate(cs[1:], 1):
            inner = f'<div class="ly" data-i style="--i:{i}"><span>{E(c)}</span>{inner}</div>'
        h += f'<div class="dl">{inner}</div>'
    elif t == "ciclo":
        ps = d["passos"]; n = len(ps)
        pos = [(50, 10), (79, 50), (50, 90), (21, 50)] if n == 4 else None
        h += '<div class="dy"><div class="ring"></div><div class="orb" aria-hidden="true"></div>'
        for i, p in enumerate(ps):
            x, y = pos[i]
            h += f'<div class="nd" data-i style="--i:{i};left:{x}%;top:{y}%"><b>{i+1}.</b> {E(p)}</div>'
        h += "</div>"
    elif t == "tempo":
        h += '<div class="dtm">' + "".join(
            f'<div class="mk" data-i style="--i:{i}"><i></i><div><strong>{E(m["t"])}</strong><span>{E(m["d"])}</span></div></div>'
            for i, m in enumerate(d["marcos"])) + "</div>"
    elif t == "barras":
        mx = max(b["v"] for b in d["barras"]); u = d.get("unidade", "")
        h += '<div class="db">' + "".join(
            f'<div class="br"><div class="l"><span>{E(b["t"])}</span><span>{b["v"]} {E(u)}</span></div><div class="tr"><div class="fl" style="--i:{i};--w:{b["v"]/mx*100:.0f}%"></div></div></div>'
            for i, b in enumerate(d["barras"])) + f'<div class="nota">{E(d.get("nota",""))}</div></div>'
    return h + "</div>"


FONTES = '<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n<link href="https://fonts.googleapis.com/css2?family=Sora:wght@400;600;800&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;600&display=swap" rel="stylesheet">'
TIPO = {"projeto": "rel_projeto", "curso": "rel_curso"}


def carrega_rel(lang):
    base = json.loads((RAIZ / "conteudo/relacionados.json").read_text())
    tr = RAIZ / f"conteudo/relacionados.{lang}.json"
    if lang != "pt" and tr.exists():
        t = json.loads(tr.read_text())
        for qid, itens in base.items():
            for x, y in zip(itens, t.get(qid, [])):
                x["nome"], x["d"] = y.get("nome", x["nome"]), y.get("d", x["d"])
    if lang != "pt":
        for itens in base.values():
            for x in itens:
                if x.get("i18n"):
                    x["url"] = x["url"] + lang + "/"
    return base


def rel_html(itens, ui, lang, desc=True):
    if not itens:
        return f'<p class="rel-vazio">{ui["rel_vazio"]}</p>'
    lis = "".join(
        f'<li><a href="{E(x["url"])}" target="_blank" rel="noopener"><span class="tp {x["t"]}">{E(ui[TIPO[x["t"]]])}</span>'
        f'<span><span class="nm">{E(x["nome"])}</span>' + (f'<span class="ds">{E(x["d"])}</span>' if desc else "") + "</span></a></li>"
        for x in itens)
    nota = ""
    if lang != "pt" and any(not x.get("i18n") for x in itens):
        nota = f'<p class="rel-nota">{E(ui["rel_nota"])}</p>'
    return f'<ul class="rel">{lis}</ul>{nota}'


def seletor(sub, para):
    """para(lang) -> href relativo para o mesmo conteúdo noutro idioma"""
    return "".join(f'<a{" class=\"on\"" if (l or "") == sub else ""} href="{para(l)}">{l.upper() if l else "PT"}</a>' for l in ("", "en", "es"))


def cabeca(ui, hl, title, desc, og, alt_rel):
    alts = "".join(f'<link rel="alternate" hreflang="{h}" href="{BASE}{p}{alt_rel}">' for h, p in (("pt-BR", ""), ("en", "en/"), ("es", "es/")))
    return f"""<!DOCTYPE html>
<html lang="{hl}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:image" content="{og}">
{alts}
{FONTES}
<style>{CSS}</style>
</head>
<body>"""


def barra(ui, sel, inicio, links=""):
    return f"""<nav><div class="wrap">
  <a class="brand" href="{inicio}"><span class="emoji">💬</span> {E(ui["brand"])}</a>
  <span class="sep">|</span>
  <span class="clubpro"><a class="ARCKHÉ" href="https://ARCKHÉ AI" target="_blank" rel="noopener">ARCKHÉ AI</a><span class="sep">-</span><a class="pro" href="https://ARCKHÉ.pro" target="_blank" rel="noopener">PRO</a></span>
  <div class="links">
    {links}
    <span class="lang">{sel}</span>
    <button class="tgl" id="themeToggle" aria-label="{E(ui["toggle"])}" title="{E(ui["toggle"])}">🌙</button>
    <a class="btn" href="{REPO}" target="_blank" rel="noopener">GitHub</a>
  </div>
</div></nav>"""


def rodape(ui):
    return f"""<footer><div class="wrap">
  <span class="pill">HTML + CSS</span><span class="pill">PT · EN · ES</span>
  <p style="margin-top:18px">{E(ui["brand"])} · {E(ui["rodape"])} · <a href="{REPO}">linnoff88-dev/{SLUG}</a> · <a href="https://ARCKHÉ AI">ARCKHÉ AI</a></p>
</div></footer>
<script>{JS}</script>
</body>
</html>
"""


def pagina_detalhe(c, q, i, qs, rel, lang, sub, secs):
    ui = c["ui"]; hl = LANGS[lang][0]; n = i + 1; qid = q["id"]
    suf = f"-{sub}" if sub else ""
    raiz_lang = "../../"                      # volta para guia/ ou guia/<lang>/
    a = ("../../../" if sub else "../../") + "assets"
    para = lambda l: ("../../" if sub else "../../") + ("" if not sub else "../") + (f"{l}/" if l else "") + f"p/{qid}/"
    sel = seletor(sub, para)
    dt = q.get("detalhe") or {}
    s = secs[q["secao"]]
    corpo = "".join(f'<h2>{E(x["t"])}</h2>' + "".join(f"<p>{E(y)}</p>" for y in x["p"]) for x in dt.get("secoes", []))
    ex = f'<div class="ex"><small>{E(ui["det_exemplo"])}</small>{E(dt["exemplo"])}</div>' if dt.get("exemplo") else ""
    passos = ("<div class=\"lbl\">" + E(ui["det_passos"]) + '</div><ol class="passos">' + "".join(f"<li>{E(x)}</li>" for x in dt["passos"]) + "</ol>") if dt.get("passos") else ""
    erros = ("<div class=\"lbl\">" + E(ui["det_erros"]) + '</div><ul class="erros">' + "".join(f"<li>{E(x)}</li>" for x in dt["erros"]) + "</ul>") if dt.get("erros") else ""
    pt = "".join(f"<li>{E(x)}</li>" for x in q["pontos"])
    tx = "".join(f"<p>{E(x)}</p>" for x in q["texto"])
    pn = ""
    if i > 0:
        pv = qs[i - 1]; pn += f'<a class="pv" href="../{pv["id"]}/"><small>← {E(ui["det_anterior"])}</small>{E(pv["p"])}</a>'
    if i < len(qs) - 1:
        nx = qs[i + 1]; pn += f'<a class="nx" href="../{nx["id"]}/"><small>{E(ui["det_proxima"])} →</small>{E(nx["p"])}</a>'
    title = f'{q["p"]} — {ui["brand"]}'
    doc = cabeca(ui, hl, title, q["curta"], f"{BASE}assets/img/{qid}.jpg", f"p/{qid}/")
    doc += barra(ui, sel, f"{raiz_lang}#top", f'<a class="sec" href="{raiz_lang}#rapido">{E(ui["nav_perguntas"])}</a>')
    doc += f"""
<main class="det">
  <a class="volta" href="{raiz_lang}#{qid}">← {E(ui["det_voltar"])}</a><br>
  <span class="chip">{E(ui["pergunta"])} {n:02d} · {s["emoji"]} {E(s["titulo"])}</span>
  <h1>{E(q["p"])}</h1>
  <div class="curta"><small>{E(ui["curta"])}</small>{E(q["curta"])}</div>
  <figure><img src="{a}/img/{qid}.jpg" alt="{E(ui["img_alt"])} {n}: {E(q["p"])}" width="1280" height="720"></figure>
  {f'<p class="intro">{E(dt["intro"])}</p>' if dt.get("intro") else ""}
  <div class="lbl">{E(ui["det_resposta"])}</div>{tx}
  {corpo}
  {ex}
  {diag(q["diag"], ui)}
  {passos}
  {erros}
  <div class="lbl">{E(ui["guardar"])}</div><ul class="pontos">{pt}</ul>
  <div class="lbl">{E(ui["rel_titulo"])}</div>{rel_html(rel.get(qid, []), ui, lang)}
  <nav class="pn" aria-label="{E(ui["nav_perguntas"])}">{pn}</nav>
</main>
"""
    doc += rodape(ui)
    out = RAIZ / ("guia/" + (f"{sub}/" if sub else "") + f"p/{qid}/index.html")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(doc)


def build(lang):
    src = RAIZ / f"conteudo/{lang}.json"
    if not src.exists():
        return None
    c = json.loads(src.read_text()); ui = c["ui"]
    hl, out, sub = LANGS[lang]
    pre = "../" if sub else ""
    suf = f"-{sub}" if sub else ""
    a = f"{pre}assets"
    sel = seletor(sub, lambda l: (pre + (f"{l}/" if l else "")) if l != sub else "./")
    secs = {s["id"]: s for s in c["secoes"]}
    qs = c["perguntas"]
    num = {q["id"]: i + 1 for i, q in enumerate(qs)}
    rel = carrega_rel(lang)

    cards = ""
    for s in c["secoes"]:
        ids = [q["id"] for q in qs if q["secao"] == s["id"]]
        rng = f'{ui["pergunta"]} {num[ids[0]]}' + (f'–{num[ids[-1]]}' if len(ids) > 1 else "") if ids else ""
        alvo = f"#sec-{s['id']}" if ids else "#recursos"
        cards += f'<a class="card" href="{alvo}"><span class="ic">{s["emoji"]}</span><span class="n">{E(rng)}</span><h3>{E(s["titulo"])}</h3><p>{E(s["resumo"])}</p></a>'

    rap = "".join(f'<li><div><a href="#{q["id"]}">{E(q["p"])}</a><span>{E(q["curta"])}' + (f' <a class="det" href="p/{q["id"]}/">{E(ui["det_rapido"])} →</a>' if q.get("detalhe") else "") + '</span></div></li>' for q in qs)

    blocos = ""
    for s in c["secoes"]:
        sq = [q for q in qs if q["secao"] == s["id"]]
        if not sq:
            continue
        blocos += f'<section id="sec-{s["id"]}"><div class="wrap"><div class="sec-h"><span class="ic">{s["emoji"]}</span><div><span class="chip">{E(s["resumo"])}</span><h2>{E(s["titulo"])}</h2></div></div>'
        for q in sq:
            n = num[q["id"]]
            tx = "".join(f"<p>{E(p)}</p>" for p in q["texto"])
            pt = "".join(f"<li>{E(p)}</li>" for p in q["pontos"])
            mais = f'<div class="acoes"><a class="btn mais" href="p/{q["id"]}/">{E(ui["det_link"])} →</a><a class="topo" href="#rapido">↑ {E(ui["rapido_titulo"])}</a></div>' if q.get("detalhe") else f'<a class="topo" href="#rapido">↑ {E(ui["rapido_titulo"])}</a>'
            blocos += (f'<article class="q" id="{q["id"]}"><div class="side">'
                       f'<figure><img src="{a}/img/{q["id"]}.jpg" alt="{E(ui["img_alt"])} {n}: {E(q["p"])}" loading="lazy" width="1280" height="720"></figure>'
                       f'{diag(q["diag"], ui)}</div><div>'
                       f'<span class="chip">{E(ui["pergunta"])} {n:02d}</span><h3>{E(q["p"])}</h3>'
                       f'<div class="curta"><small>{E(ui["curta"])}</small>{E(q["curta"])}</div>'
                       f'<div class="lbl">{E(ui["explica"])}</div><div class="texto">{tx}</div>'
                       f'<div class="lbl">{E(ui["guardar"])}</div><ul class="pontos">{pt}</ul>'
                       f'<div class="lbl">{E(ui["rel_titulo"])}</div>{rel_html(rel.get(q["id"], []), ui, lang, desc=False)}'
                       f'{mais}</div></article>')
        blocos += "</div></section>"

    ferr = "".join(f'<div class="card"><h3>{E(f["t"])}</h3><p>{E(f["d"])}</p></div>' for f in c["ferramentas"])
    rec = secs["recursos"]

    doc = cabeca(ui, hl, ui["title"], ui["description"], f"{BASE}assets/banner{suf}.jpg", "")
    doc += barra(ui, sel, "#top", f'<a class="sec" href="#secoes">{E(ui["nav_secoes"])}</a>\n    <a class="sec" href="#rapido">{E(ui["nav_perguntas"])}</a>\n    <a class="sec" href="#recursos">{E(ui["nav_ferramentas"])}</a>')
    doc += f"""

<header class="hero" id="top"><div class="glow"></div><div class="wrap">
  <div>
    <span class="chip">{E(ui["hero_chip"])}</span>
    <h1>{ui["hero_titulo"]}</h1>
    <p class="lead">{E(ui["hero_lead"])}</p>
    <div class="cta"><a class="btn" href="#rapido">{E(ui["cta1"])}</a><a class="btn ghost" href="{REPO}" target="_blank" rel="noopener">{E(ui["cta2"])}</a></div>
  </div>
  <figure><img src="{a}/banner{suf}.jpg" alt="{E(ui["hero_alt"])}"></figure>
</div></header>

<section id="resumo" class="resumo"><div class="wrap">
  <span class="chip">{E(ui["resumo_chip"])}</span>
  <p>{E(ui["resumo"])}</p>
</div></section>

<section id="secoes"><div class="wrap">
  <span class="chip">{E(ui["secoes_chip"])}</span>
  <h2>{E(ui["secoes_titulo"])}</h2>
  <p class="sub">{E(ui["secoes_sub"])}</p>
  <figure class="big"><img src="{a}/banner-grade{suf}.jpg" alt="{E(ui["grade_alt"])}" loading="lazy"></figure>
  <div class="grid g4">{cards}</div>
</div></section>

<section id="rapido" class="rapido"><div class="wrap">
  <span class="chip">{E(ui["rapido_chip"])}</span>
  <h2>{E(ui["rapido_titulo"])}</h2>
  <p class="sub">{E(ui["rapido_sub"])}</p>
  <ol>{rap}</ol>
</div></section>

{blocos}

<section id="recursos"><div class="wrap">
  <span class="chip">{E(ui["ferramentas_chip"])}</span>
  <h2>{rec["emoji"]} {E(ui["ferramentas_titulo"])}</h2>
  <p class="sub">{E(ui["ferramentas_sub"])}</p>
  <div class="grid g4">{ferr}</div>
  <div class="aviso">{E(ui["aviso"])}</div>
</div></section>

"""
    doc += rodape(ui)
    p = RAIZ / out
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(doc)
    for i, q in enumerate(qs):
        if q.get("detalhe"):
            pagina_detalhe(c, q, i, qs, rel, lang, sub, secs)
    return out


if __name__ == "__main__":
    import sys
    for l in (sys.argv[1:] or LANGS):
        r = build(l)
        print(("ok  " + r) if r else f"--  {l} (sem conteudo/{l}.json)")
