"""Sustituye los mosaicos (/Pattern) de un PDF por rectángulos vectoriales (se ven rosa en Android)."""
import sys, numpy as np, pypdf
from pypdf.generic import ContentStream, NameObject, FloatObject as F, ArrayObject

def rects(pat):
    res = pat['/Resources'].get_object()
    xs = [x.get_object() for x in res['/XObject'].get_object().values()]
    im = [x for x in xs if x['/Height'] > 1 and x['/Width'] > 1]
    assert len(im) == 1, 'mosaico inesperado'
    im = im[0]; w, h = int(im['/Width']), int(im['/Height'])
    rgb = np.frombuffer(im.get_data(), np.uint8).reshape(h, w, 3).astype(float) / 255
    a = np.frombuffer(im['/SMask'].get_object().get_data(), np.uint8).reshape(h, w) / 255
    flat = np.round(a[..., None] * rgb + (1 - a[..., None]), 2)
    abiertos, out = {}, []
    for y in range(h + 1):
        fila = {}
        x = 0
        while y < h and x < w:
            if a[y, x] == 0: x += 1; continue
            c, x0 = tuple(flat[y, x]), x
            while x < w and a[y, x] > 0 and tuple(flat[y, x]) == c: x += 1
            fila[(x0, x - x0, c)] = True
        for k in list(abiertos):
            if k not in fila: y0 = abiertos.pop(k); out.append((k[0], y0, k[1], y - y0, k[2]))
        for k in fila: abiertos.setdefault(k, y)
    return out

def mul(m, n):  # m aplicado primero, luego n
    a,b,c,d,e,f = m; A,B,C,D,E,G = n
    return (a*A+b*C, a*B+b*D, c*A+d*C, c*B+d*D, e*A+f*C+E, e*B+f*D+G)

def inv(m):
    a,b,c,d,e,f = m; det = a*d-b*c
    return (d/det, -b/det, -c/det, a/det, (c*f-d*e)/det, (b*e-a*f)/det)

def arregla(page, writer, hechos=None, form=False):
    hechos = set() if hechos is None else hechos
    res = page['/Resources'].get_object()
    n = 0
    for ref in (res['/XObject'].get_object().values() if '/XObject' in res else []):
        x = ref.get_object()
        if x['/Subtype'] == '/Form' and '/Resources' in x and id(x) not in hechos:
            hechos.add(id(x)); n += arregla(x, writer, hechos, True)
    if '/Pattern' not in res: return n
    pats = res['/Pattern'].get_object()
    cs = ContentStream(page if form else page.get_contents(), writer)
    ops, ctm, pila, pat, inicio = [], (1,0,0,1,0,0), [], None, None
    for args, op in cs.operations:
        if op in (b'm', b're') and inicio is None: inicio = len(ops)
        if op == b'q': pila.append((ctm, pat))
        elif op == b'Q': ctm, pat = pila.pop()
        elif op == b'cm': ctm = mul(tuple(float(v) for v in args), ctm)
        elif op in (b'scn', b'SCN') and args and isinstance(args[-1], NameObject):
            if op == b'scn': pat = args[-1]
            continue
        elif op in (b'cs', b'CS') and args[0] == '/Pattern': continue
        elif op in (b'rg', b'g', b'k', b'sc', b'cs'): pat = None
        if pat and op in (b'f', b'f*', b'F'):
            p = pats[pat].get_object()
            M = tuple(float(v) for v in p['/Matrix'])
            ops.insert(inicio, ([], b'q')); inicio = None
            ops += [([], b'W'), ([], b'n'), ([F(v) for v in mul(M, inv(ctm))], b'cm')]
            for x, y, w, h, c in rects(p):
                ops += [([F(v) for v in c], b'rg'), ([F(x), F(y), F(w), F(h)], b're'), ([], b'f')]
            ops += [([], b'Q')]
            n += 1
            continue
        if pat and op in (b'S', b's', b'B', b'B*', b'b', b'b*', b'Tj', b'TJ'):
            raise SystemExit(f'uso de mosaico no previsto: {op}')
        if op in (b'f', b'f*', b'F', b'S', b's', b'B', b'B*', b'b', b'b*', b'n'): inicio = None
        ops.append((args, op))
    cs.operations = ops
    if form: page.set_data(cs.get_data())
    else: page.replace_contents(cs)
    del res[NameObject('/Pattern')]
    return n

for src, dst in zip(sys.argv[1::2], sys.argv[2::2]):
    w = pypdf.PdfWriter(clone_from=src)
    n = sum(arregla(p, w) for p in w.pages)
    for p in w.pages: p.compress_content_streams()
    w.compress_identical_objects(remove_duplicates=True, remove_unreferenced=True)
    w.write(dst); print(dst.split('/')[-1], n, 'bloques')
