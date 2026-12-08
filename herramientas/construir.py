#!/usr/bin/env python3
"""Genera index.html a partir de herramientas/apps.json i recursos/miniaturas.
Ús: python3 herramientas/construir.py   (des de l'arrel del repositori)"""
import json, html, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
apps = json.loads((R/'herramientas/apps.json').read_text(encoding='utf-8'))
CATS = [("aula","Per a l'aula","#ffd27a","#fff3d4"),
        ("jocs","Jocs","#f6b7c4","#fde7ec"),
        ("edutictac","Plataforma EduTicTac","#9fdcc0","#e3f6ec"),
        ("mobil","Per al mòbil","#c9bdf0","#efeafc"),
        ("eines","Eines i utilitats","#ff9d7e","#ffe9e1")]
cmap = {c[0]: c for c in CATS}
e = html.escape

def card(a):
    c = cmap[a['cat']]
    thumb = R/f"recursos/miniaturas/{a['id']}.webp"
    if thumb.exists():
        img = f'<img src="recursos/miniaturas/{a["id"]}.webp" alt="" width="640" height="400" loading="lazy">'
    else:
        img = f'<span class="inicial" aria-hidden="true">{e(a["nom"][0])}</span>'
    main = a.get('url') or a.get('repo')
    links = []
    if a.get('url'): links.append(f'<a class="btn prim" href="{e(a["url"])}">Obri</a>')
    if a.get('repo'): links.append(f'<a class="btn" href="{e(a["repo"])}">Codi</a>')
    clau = e((a['nom']+' '+a['desc']).lower())
    return (f'<article class="targeta" data-cat="{a["cat"]}" data-q="{clau}" style="--pared:{c[2]}">'
            f'<a class="peu" href="{e(main)}" tabindex="-1" aria-hidden="true">{img}</a>'
            f'<div class="cos"><h3><a href="{e(main)}">{e(a["nom"])}</a></h3><p>{e(a["desc"])}</p>'
            f'<div class="accions">{"".join(links)}</div></div></article>')

nav = ['<a href="#totes" data-f="totes" class="act">Totes <b>%d</b></a>' % len(apps)]
for k, t, col, _ in CATS:
    n = sum(1 for a in apps if a['cat'] == k)
    nav.append(f'<a href="#{k}" data-f="{k}"><i style="background:{col}"></i>{t} <b>{n}</b></a>')

cards = "\n".join(card(a) for a in apps)
page = (R/'herramientas/plantilla.html').read_text(encoding='utf-8')
page = page.replace('{{NAV}}', "\n".join(nav)).replace('{{CARDS}}', cards).replace('{{N}}', str(len(apps)))
(R/'index.html').write_text(page, encoding='utf-8')
print('index.html generat amb', len(apps), 'aplicacions')
