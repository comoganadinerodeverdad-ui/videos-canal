"""Descarga texturas y cielos de luz CC0 de Poly Haven (polyhaven.com, licencia CC0: uso libre, sin atribución obligatoria).

    python3 polyhaven.py textura oak_veneer_01 [1k|2k]   -> polyhaven/texturas/oak_veneer_01/{diff,rough,nor}.jpg
    python3 polyhaven.py hdri art_studio [1k|2k]         -> polyhaven/hdri/art_studio_1k.hdr
    python3 polyhaven.py buscar madera|wood ...          -> lista nombres (texturas y hdris) que contienen la palabra

Ver catálogo: https://polyhaven.com (nombres en inglés). Se usan en Blender con hdri_luz() y mat_ph() de comun.py.
"""
import json, os, sys, urllib.request

AQUI = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'polyhaven')
API = 'https://api.polyhaven.com'

def get(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'pizarra-blender/1.0'})
    with urllib.request.urlopen(req) as r: return r.read()

def bajar(url, ruta):
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    if not os.path.exists(ruta):
        open(ruta, 'wb').write(get(url))
    print(ruta)

def main():
    modo, nombre = sys.argv[1], sys.argv[2]; res = sys.argv[3] if len(sys.argv) > 3 else '1k'
    if modo == 'buscar':
        for t in ('textures', 'hdris'):
            d = json.loads(get(f'{API}/assets?t={t}'))
            print(t + ':', ', '.join(k for k in d if nombre.lower() in k))
        return
    f = json.loads(get(f'{API}/files/{nombre}'))
    if modo == 'hdri':
        bajar(f['hdri'][res]['hdr']['url'], os.path.join(AQUI, 'hdri', f'{nombre}_{res}.hdr'))
    else:
        for mapa, k in (('Diffuse', 'diff'), ('Rough', 'rough'), ('nor_gl', 'nor')):
            if mapa in f: bajar(f[mapa][res]['jpg']['url'], os.path.join(AQUI, 'texturas', nombre, f'{k}.jpg'))

if __name__ == '__main__':
    main()
