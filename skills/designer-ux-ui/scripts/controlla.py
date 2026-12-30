#!/usr/bin/env python3
"""Controllo automatico di una schermata: misura ciò che a occhio sfugge.

Uso:  python3 controlla.py <file.html | URL> [--out CARTELLA] [--larghezze 320,390,1280]
Serve Playwright con Chromium. Apre la pagina in sola lettura: non clicca e non invia moduli.
Trova solo una parte dei problemi: un esito pulito non significa "accessibile".
"""
import argparse, os, pathlib, sys

JS = r"""
() => {
  const out = [];
  const add = (g, t, e, d) => out.push({g, t, dove: e ? nome(e) : '', d: d || ''});
  const nome = e => {
    let s = e.tagName.toLowerCase();
    if (e.id) s += '#' + e.id; else if (typeof e.className === 'string' && e.className.trim()) s += '.' + e.className.trim().split(/\s+/)[0];
    const x = (e.innerText || e.getAttribute('aria-label') || e.placeholder || '').trim().replace(/\s+/g, ' ').slice(0, 40);
    return x ? `${s} "${x}"` : s;
  };
  const vis = e => e.checkVisibility({checkOpacity: true, checkVisibilityCSS: true}) && e.getBoundingClientRect().width > 0;
  const srOnly = e => { const r = e.getBoundingClientRect(); return r.width <= 1 || r.height <= 1; };
  // canvas: converte qualunque formato CSS (oklch, color-mix...) in RGBA
  const cx = Object.assign(document.createElement('canvas'), {width: 1, height: 1}).getContext('2d', {willReadFrequently: true});
  const rgba = c => { cx.clearRect(0,0,1,1); cx.fillStyle = '#000'; cx.fillStyle = c; cx.fillRect(0,0,1,1); const d = cx.getImageData(0,0,1,1).data; return [d[0], d[1], d[2], d[3]/255]; };
  const mix = (a, b) => [0,1,2].map(i => a[i]*a[3] + b[i]*(1-a[3])).concat(1);
  const lum = c => { const f = v => (v/=255) <= .04045 ? v/12.92 : ((v+.055)/1.055)**2.4; return .2126*f(c[0]) + .7152*f(c[1]) + .0722*f(c[2]); };
  const rap = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x,y)+.05)/(Math.min(x,y)+.05); };
  const sfondo = e => { // null = immagine, gradiente o trasparenza: non misurabile qui
    const strati = [];
    for (let n = e; n; n = n.parentElement) {
      const s = getComputedStyle(n);
      if (s.backgroundImage !== 'none' || +s.opacity < 1) return null;
      const c = rgba(s.backgroundColor);
      if (c[3] > 0) strati.push(c);
      if (c[3] === 1) break;
    }
    return strati.reverse().reduce((b, c) => mix(c, b), [255,255,255,1]);
  };
  const tutti = [...document.body.querySelectorAll('*')].filter(vis);

  if (!document.documentElement.lang) add('Grave', 'Manca lang su <html>', null, 'WCAG 3.1.1');
  if (!document.title.trim()) add('Grave', 'Manca il titolo della pagina', null, 'WCAG 2.4.2');
  const vp = document.querySelector('meta[name=viewport]');
  if (!vp) add('Grave', 'Manca meta viewport', null, 'su telefono la pagina resta rimpicciolita');
  else if (/user-scalable\s*=\s*(no|0)|maximum-scale\s*=\s*1(\.0*)?\s*(,|$)/i.test(vp.content)) add('Grave', 'Zoom bloccato', null, 'WCAG 1.4.4');

  const largo = document.documentElement.clientWidth;
  if (document.documentElement.scrollWidth > largo + 1) {
    const dentroScroll = e => { for (let n = e.parentElement; n && n !== document.body; n = n.parentElement) { const s = getComputedStyle(n); if (s.overflowX !== 'visible' && !(getComputedStyle(e).position === 'absolute' && s.position === 'static')) return true; } return false; };
    const col = tutti.filter(e => e.getBoundingClientRect().right > largo + 1 && !dentroScroll(e));
    const c = col[0];
    add('Grave', 'La pagina scorre in orizzontale', c, `${document.documentElement.scrollWidth}px su ${largo}px, WCAG 1.4.10`);
  }

  let nonMis = 0;
  for (const e of tutti) {
    const testo = [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
    if (!testo || srOnly(e) || e.closest('[disabled],[aria-disabled=true]')) continue;
    const s = getComputedStyle(e), px = parseFloat(s.fontSize), b = sfondo(e);
    if (px < 12) add('Minore', 'Testo sotto 12px', e, `${px}px`);
    if (s.overflowX !== 'visible' && e.scrollWidth > e.clientWidth + 1 && !/auto|scroll/.test(s.overflowX)) add('Minore', 'Testo tagliato', e, 'verifica che si possa leggere intero');
    if (!b) { nonMis++; continue; }
    const r = rap(mix(rgba(s.color), b), b), min = px >= 24 || (px >= 18.66 && +s.fontWeight >= 700) ? 3 : 4.5;
    if (r < min) add('Grave', 'Contrasto insufficiente', e, `${r.toFixed(2)}:1, serve ${min}:1, WCAG 1.4.3`);
  }
  if (nonMis) add('Nota', `${nonMis} testi su immagini, gradienti o trasparenze: contrasto da guardare a occhio`, null);

  const nomeAcc = e => {
    const rif = (e.getAttribute('aria-labelledby') || '').split(/\s+/).map(i => i && document.getElementById(i)?.textContent).join('');
    const pulito = n => { const c = n.cloneNode(true); c.querySelectorAll('[aria-hidden=true],[hidden]').forEach(x => x.remove()); return c.textContent + [...c.querySelectorAll('img[alt],svg[aria-label],[aria-label]')].map(x => x.alt || x.getAttribute('aria-label') || '').join(''); };
    return (rif || e.getAttribute('aria-label') || (e.labels && [...e.labels].map(pulito).join('')) || (/^(submit|button|reset)$/.test(e.type) && e.tagName === 'INPUT' ? e.value || (e.type !== 'button' ? e.type : '') : '') || (e.type === 'image' ? e.alt : '') || (/^(A|BUTTON|SUMMARY)$/.test(e.tagName) || e.getAttribute('role') ? pulito(e) : '') || e.title || '').trim();
  };
  const sel = 'a[href],button,input:not([type=hidden]),select,textarea,summary,[role=button],[role=link],[role=checkbox],[role=switch],[role=tab],[role=menuitem]';
  const contr = [...document.querySelectorAll(sel)].filter(vis);
  for (const e of contr) {
    const campo = /^(INPUT|SELECT|TEXTAREA)$/.test(e.tagName) && !/^(submit|button|reset|image)$/.test(e.type);
    if (!nomeAcc(e)) add('Bloccante', campo ? (e.placeholder ? 'Campo con solo placeholder' : 'Campo senza etichetta') : 'Controllo senza nome', e, 'WCAG 4.1.2 / 1.3.1');
    else if (!campo && !/[\p{L}\p{N}]/u.test(nomeAcc(e))) add('Grave', 'Controllo il cui nome è solo un simbolo', e, `"${nomeAcc(e)}"`);
    if (campo && largo < 600 && !/^(checkbox|radio|range|color|file)$/.test(e.type) && parseFloat(getComputedStyle(e).fontSize) < 16) add('Minore', 'Campo sotto 16px: iPhone ingrandisce la pagina', e);
    const r = e.getBoundingClientRect();
    const inTesto = e.tagName === 'A' && getComputedStyle(e).display === 'inline' && e.parentElement.textContent.trim().length > e.textContent.trim().length;
    const et = e.labels && e.labels[0] ? e.labels[0].getBoundingClientRect() : null;
    if (!inTesto && !srOnly(e) && (r.width < 24 || r.height < 24) && !(et && Math.max(r.right, et.right) - Math.min(r.left, et.left) >= 24 && Math.max(r.bottom, et.bottom) - Math.min(r.top, et.top) >= 24)) {
      const cx0 = r.x + r.width/2, cy0 = r.y + r.height/2; // eccezione WCAG: cerchio di 24px libero
      const vicino = contr.some(o => { if (o === e || o.contains(e) || e.contains(o)) return false; const q = o.getBoundingClientRect(); const dx = Math.max(q.left - cx0, 0, cx0 - q.right), dy = Math.max(q.top - cy0, 0, cy0 - q.bottom); return Math.hypot(dx, dy) < 12; });
      add(vicino ? 'Grave' : 'Minore', 'Bersaglio piccolo', e, `${Math.round(r.width)}×${Math.round(r.height)}px` + (vicino ? ', troppo vicino a un altro, WCAG 2.5.8' : ''));
    }
    if (e.tabIndex > 0) add('Grave', 'tabindex positivo: ordine di tastiera alterato', e, 'WCAG 2.4.3');
  }
  for (const e of tutti) if ((e.hasAttribute('onclick') || e.onclick) && !e.matches(sel + ',label') && !e.closest('a[href],button') && e.tabIndex < 0) add('Bloccante', 'Elemento cliccabile non raggiungibile da tastiera', e, 'WCAG 2.1.1');
  for (const e of document.images) if (vis(e) && !e.hasAttribute('alt')) add('Grave', 'Immagine senza alt', e, (e.getAttribute('src') || '').slice(-40));

  const tit = [...document.querySelectorAll('h1,h2,h3,h4,h5,h6')].filter(vis);
  if (!tit.some(h => h.tagName === 'H1')) add('Minore', 'Nessun titolo h1', null);
  tit.forEach((h, i) => { if (i && +h.tagName[1] > +tit[i-1].tagName[1] + 1) add('Minore', 'Salto nei livelli dei titoli', h, `${tit[i-1].tagName} poi ${h.tagName}`); });
  const ids = {}; document.querySelectorAll('[id]').forEach(e => ids[e.id] = (ids[e.id] || 0) + 1);
  for (const i in ids) if (ids[i] > 1) add('Minore', `id ripetuto: ${i}`, null, 'può collegare un\'etichetta al campo sbagliato');
  return out;
}
"""

FOCUS = r"""
() => { const e = document.activeElement; if (!e || e === document.body) return null;
  const s = getComputedStyle(e), r = e.getBoundingClientRect();
  e.dataset.dcId ??= String(window.__dc = (window.__dc || 0) + 1);
  const foto = JSON.stringify([s.outlineStyle === 'none' || parseFloat(s.outlineWidth) === 0 ? 0 : [s.outlineWidth, s.outlineColor], s.boxShadow, s.borderColor, s.borderWidth, s.backgroundColor, s.color, s.textDecorationLine]);
  const punti = [[.5,.5],[.1,.2],[.9,.2],[.1,.8],[.9,.8]].map(([x,y]) => document.elementFromPoint(r.left + r.width*x, r.top + r.height*y));
  const coperto = r.width > 0 && r.bottom > 0 && r.top < innerHeight && punti.every(p => p && p !== e && !e.contains(p) && !p.contains(e) && !(e.labels && [...e.labels].some(l => l.contains(p))));
  return {id: e.dataset.dcId, foto, coperto, frame: e.tagName === 'IFRAME', nome: e.tagName.toLowerCase() + ' "' + (e.innerText || e.getAttribute('aria-label') || e.name || e.id || '').trim().slice(0, 40) + '"'}; }
"""
RIPOSO = r"""
id => { const e = document.querySelector(`[data-dc-id="${id}"]`); if (!e) return null; e.blur(); const s = getComputedStyle(e);
  return JSON.stringify([s.outlineStyle === 'none' || parseFloat(s.outlineWidth) === 0 ? 0 : [s.outlineWidth, s.outlineColor], s.boxShadow, s.borderColor, s.borderWidth, s.backgroundColor, s.color, s.textDecorationLine]); }
"""

def main():
    a = argparse.ArgumentParser(); a.add_argument('pagina'); a.add_argument('--out', default='controllo-schermata'); a.add_argument('--larghezze', default='320,390,1280')
    a = a.parse_args()
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        sys.exit('Playwright non disponibile: fai il controllo a mano e dillo nel rapporto.')
    url = a.pagina if '://' in a.pagina else pathlib.Path(a.pagina).resolve().as_uri()
    out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)
    trovati = {}
    with sync_playwright() as p:
        try: b = p.chromium.launch()
        except Exception:
            exe = next((x for x in ('/usr/bin/google-chrome', '/usr/bin/chromium', '/opt/pw-browsers/chromium') if os.path.isfile(x)), None)
            if not exe: sys.exit('Nessun browser disponibile: fai il controllo a mano e dillo nel rapporto.')
            b = p.chromium.launch(executable_path=exe)
        larg = [int(x) for x in a.larghezze.split(',')]
        for w in larg:
            pg = b.new_page(viewport={'width': w, 'height': 800}, reduced_motion='reduce')
            r = pg.goto(url, wait_until='load', timeout=30000)
            if r and r.status >= 400: sys.exit(f'La pagina risponde {r.status}: niente da controllare.')
            pg.wait_for_timeout(600)
            pg.screenshot(path=str(out / f'schermata-{w}.png'), full_page=True)
            # prima schermata sfocata e in grigio: mostra che cosa emerge davvero
            pg.evaluate("document.documentElement.style.filter='grayscale(1) blur(9px)'")
            pg.screenshot(path=str(out / f'sfocata-{w}.png'))
            pg.evaluate("document.documentElement.style.filter=''")
            for x in pg.evaluate(JS): trovati.setdefault((x['g'], x['t'], x['dove'], x['d']), []).append(w)
            if w == larg[-1]:
                visti = []
                for _ in range(60):
                    pg.keyboard.press('Tab'); pg.wait_for_timeout(30); f = pg.evaluate(FOCUS)
                    if not f or f['id'] in [v['id'] for v in visti]: break
                    visti.append(f)
                for f in visti:
                    if f['coperto']: trovati.setdefault(('Grave', 'Focus coperto da un altro elemento', f['nome'], 'WCAG 2.4.11'), []).append(w)
                    if f['frame']: continue
                    rip = pg.evaluate(RIPOSO, f['id'])
                    if rip == f['foto']: trovati.setdefault(('Grave', 'Focus da tastiera invisibile', f['nome'], 'WCAG 2.4.7'), []).append(w)
                print(f'Tastiera: {len(visti)} elementi raggiunti a {w}px' + (' (limite di 60)' if len(visti) == 60 else ''))
            pg.close()
        b.close()
    ordine = ['Bloccante', 'Grave', 'Minore', 'Nota']; gruppi = {}
    for (g, t, dove, d), ww in trovati.items(): gruppi.setdefault((ordine.index(g), t), []).append((dove, d, sorted(set(ww))))
    print(f'Screenshot in {out}/\n')
    for (g, t), v in sorted(gruppi.items()):
        print(f'[{ordine[g]}] {t}' + (f' ({len(v)})' if len(v) > 1 else ''))
        for dove, d, ww in v[:8]:
            q = '' if len(ww) == len(larg) else ' a ' + ', '.join(map(str, ww)) + 'px'
            if dove or d or q: print('   ' + ' | '.join(x for x in (dove, d) if x) + q)
        if len(v) > 8: print(f'   … e altri {len(v)-8}')
    if not gruppi: print('Nessun problema misurabile. Restano da guardare gerarchia, testi, stati e compito principale.')

main()
