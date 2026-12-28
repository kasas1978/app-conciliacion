#!/usr/bin/env python3
"""Lista de control de los contenidos de la app (igual en Conciliación y Compensación).

  python3 control.py                      qué ha cambiado desde su última revisión (textos y BOE)
  python3 control.py --sin-red            lo mismo, sin consultar el BOE
  python3 control.py --revisado CLAVE "qué se comprobó"    apunta un apartado como revisado hoy
  python3 control.py --boe-revisado NORMA                  acepta los cambios del BOE de esa norma

Los datos están en control.json; CONTROL.md se genera solo. No hace falta instalar nada.
Que un apartado esté «al día» significa que ni su texto ni su norma han cambiado desde que se revisó.
"""
import concurrent.futures as cf, datetime, hashlib, html, json, os, re, sys, time, urllib.request
os.chdir(os.path.dirname(os.path.abspath(__file__)))
K = json.load(open('control.json', encoding='utf-8'))
SRC = open('index.html', encoding='utf-8').read()
LEY = {n['id']: n for n in json.load(open('leyes.json', encoding='utf-8'))}
HOY = datetime.date.today().strftime('%d/%m/%Y')
h = lambda t: hashlib.sha1(re.sub(r'\s+', ' ', t).strip().encode()).hexdigest()[:10]
plano = lambda t: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t))).strip()

def cortar(texto, marca, inicio):
    """Trozos de texto que empiezan en cada marca; el nombre es el grupo 1."""
    m = list(re.finditer(marca, texto, re.S | re.M))
    out = {inicio: texto[:m[0].start()] if m else texto}
    for i, x in enumerate(m):
        n = b = plano(next(g for g in x.groups() if g is not None))
        k = 2
        while n in out: n = f'{b} ({k})'; k += 1
        out[n] = texto[x.start():m[i + 1].start() if i + 1 < len(m) else len(texto)]
    return out

SECC = {m[1]: m[0] for m in re.finditer(r'<section id="(\w+)".*?</section>', SRC, re.S)}
def bloque(i):
    """Un <details id="…"> completo, aunque lleve otros dentro."""
    m = re.search(rf'<details[^>]*id="{i}"', SRC); n = 0
    for x in re.finditer(r'<(/?)details', SRC[m.start():] if m else ''):
        n += -1 if x[1] else 1
        if not n: return SRC[m.start():m.start() + x.end()]
JS = {}
for s in re.findall(r'<script>(.*?)</script>', SRC, re.S):
    if re.search(K['marca_js'], s, re.M):
        JS.update({a: b for a, b in cortar(s, K['marca_js'], '(inicio)').items() if a != '(inicio)'})

def partes(a):
    """{nombre del trozo: huella} de un apartado."""
    if a['tipo'] == 'seccion':
        t = SECC.get(a['id'])
        return {} if t is None else {n: h(plano(x)) for n, x in cortar(t, K['marca_html'], '(principio)').items() if plano(x)}
    if a['tipo'] == 'js+bloque':
        t = bloque(a['id']); return {**({'desplegable': h(plano(t))} if t else {}), **{n: h(JS[n]) for n in a['nombres'] if n in JS}}
    if a['tipo'] == 'js':
        return {n: h(JS[n]) for n in a['nombres'] if n in JS}
    if a['tipo'] == 'norma':
        return {x[0]: h(plano(x[1] + ' ' + x[2])) for x in LEY[a['id']]['a']} if a['id'] in LEY else {}

def cambios(a):
    v, n = a.get('huella', {}), partes(a)
    return ([('cambiado', k) for k in n if k in v and n[k] != v[k]] + [('nuevo', k) for k in n if k not in v]
            + [('quitado', k) for k in v if k not in n])

def sin_asignar():
    s = {a['id'] for a in K['apartados'] if a['tipo'] == 'seccion'}
    j = {n for a in K['apartados'] if 'nombres' in a for n in a['nombres']} | set(K['no_es_contenido'])
    l = {a['id'] for a in K['apartados'] if a['tipo'] == 'norma'}
    return [f'pantalla {x}' for x in SECC if x not in s and x not in K['no_es_contenido']] + [f'código {x}' for x in JS if x not in j] + [f'norma {x}' for x in LEY if x not in l]

def bajar(url):
    for i in range(4):
        try:
            r = urllib.request.Request(url, headers={'Accept': 'application/xml', 'User-Agent': 'control'})
            t = urllib.request.urlopen(r, timeout=20).read().decode('utf-8')
            if '<bloque>' in t or '<posteriores' in t: return t
        except Exception: pass
        time.sleep(1 + 2 * i)
    return None

def boe(a):
    """Fechas del BOE de una norma: por artículo si está consolidada; si no, qué disposiciones la han modificado."""
    f = LEY[a['id']]['f']
    if a.get('sin_consolidar'):
        t = bajar(f'https://www.boe.es/diario_boe/xml.php?id={f}')
        return None if t is None else {'posteriores': ' '.join(sorted(re.findall(r'<posterior referencia="([^"]+)"', t))) or 'ninguna'}
    t = bajar(f'https://www.boe.es/datosabiertos/api/legislacion-consolidada/id/{f}/texto/indice')
    if t is None: return None
    b = re.findall(r'<bloque>\s*<id>([^<]+)</id>\s*(?:<titulo>([^<]*)</titulo>|<titulo/>)\s*<fecha_actualizacion>(\d+)', t)
    if a.get('desde'):   # normas con dos numeraciones (real decreto + estatuto): se busca por título
        i = [x[0] for x in b].index(a['desde'])
        return {**{x[0]: x[2] for x in b[:i]}, **{('a' + m[1] if (m := re.fullmatch(r'Artículo\s+(\d+)', html.unescape(x[1]).replace('\xa0', ' '))) else 'est:' + x[0]): x[2] for x in b[i:]}}
    return {x[0]: x[2] for x in b}

def normas_boe():
    return [a for a in K['apartados'] if a['tipo'] == 'norma' and str(LEY.get(a['id'], {}).get('f', '')).startswith('BOE')]

def mirar_boe(lista):
    with cf.ThreadPoolExecutor(3) as p: return dict(zip([a['id'] for a in lista], p.map(boe, lista)))

def guardar():
    json.dump(K, open('control.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    o = ['# Lista de control', '', 'Se genera sola con `control.py`: no la edites a mano. Dice qué se ha revisado, contra qué y cuándo.',
         'Para saber si algo ha cambiado desde entonces: `python3 control.py`.', '',
         '| Clave | Apartado | Contra qué | Revisado | Versión | Qué se comprobó |', '|---|---|---|---|---|---|']
    for a in K['apartados']:
        r = a.get('revisado') or {}
        o.append(f"| `{a['clave']}` | {a['nombre']} | {a['contra']} | {r.get('fecha', '**SIN REVISAR**')} | {r.get('version', '')} | {r.get('que', '')} |")
    o += ['', '## Hay que mirarlo a mano', ''] + [f'- {x}' for x in K['a_mano']] + ['', '## Sin confirmar', ''] + ([f'- {x}' for x in K['sin_confirmar']] or ['- Nada.'])
    open('CONTROL.md', 'w', encoding='utf-8').write('\n'.join(o) + '\n')

def main(v):
    por = {a['clave']: a for a in K['apartados']}
    if v[:1] == ['--revisado']:
        if len(v) != 3 or v[1] not in por: sys.exit('Uso: --revisado CLAVE "qué se comprobó". Claves: ' + ', '.join(por))
        a = por[v[1]]; p = partes(a)
        if not p: sys.exit('No encuentro ese apartado en la app.')
        a['huella'] = p; a['revisado'] = {'fecha': HOY, 'version': re.search(K['marca_version'], open(K['archivo_version'], encoding='utf-8').read())[1], 'que': v[2]}
        guardar(); return print('Apuntado:', a['nombre'])
    if v[:1] == ['--boe-revisado']:
        l = [a for a in normas_boe() if len(v) == 2 and v[1] == a['id']]
        if not l: sys.exit('Uso: --boe-revisado NORMA. Normas: ' + ', '.join(a['id'] for a in normas_boe()))
        b = mirar_boe(l)[l[0]['id']]
        if b is None: sys.exit('El BOE no responde: no se ha apuntado nada.')
        l[0]['boe'] = b; guardar(); return print('Apuntado:', l[0]['nombre'])
    if v == ['--lista']: return guardar()
    if v not in ([], ['--sin-red']): sys.exit(__doc__)
    malo = 0
    print('TEXTOS DE LA APP')
    for a in K['apartados']:
        c = cambios(a) if a.get('revisado') else [('sin revisar', 'nunca se ha apuntado')]
        if c:
            malo += 1; print(f"  ⚠ {a['nombre']} [{a['clave']}]"); [print(f'      {x}: {y}') for x, y in c]
    for x in sin_asignar(): malo += 1; print('  ⚠ no está en la lista de control:', x)
    if not malo: print(f"  ✔ {len(K['apartados'])} apartados sin cambios desde su revisión")
    print('BOE')
    if v: print('  (no consultado)')
    else:
        l = normas_boe(); r = mirar_boe(l); mal = 0
        for a in l:
            n, b = r[a['id']], a.get('boe', {})
            if n is None: mal += 1; print(f"  ? {a['nombre']}: el BOE no responde, sin comprobar"); continue
            if not b: mal += 1; print(f"  ⚠ {a['nombre']} [{a['id']}]: sin fechas apuntadas"); continue
            d = sorted(k for k in set(n) | set(b) if n.get(k) != b.get(k)); usa = {x[0].split('~')[0] for x in LEY[a['id']]['a']} | {'posteriores'}
            s, o = [x for x in d if x in usa], [x for x in d if x not in usa]
            if d: mal += 1
            if s: print(f"  ⚠ {a['nombre']} [{a['id']}]: han cambiado artículos que recoge la app: {', '.join(s)}")
            if o: print(f"  · {a['nombre']} [{a['id']}]: cambios en partes que la app no recoge: {', '.join(o[:8])}{f' y {len(o) - 8} más' if len(o) > 8 else ''}")
        if not mal: print(f'  ✔ {len(l)} normas sin cambios')
        malo += mal
    print('A MANO (no se puede comprobar solo)'); [print('  -', x) for x in K['a_mano']]
    if K['sin_confirmar']: print('SIN CONFIRMAR'); [print('  -', x) for x in K['sin_confirmar']]
    sys.exit(1 if malo else 0)
main(sys.argv[1:])
