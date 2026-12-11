"""Versión 4 (hojas del 11-dic): recorta las poses de las hojas de Gemini (fondo blanco, 4 poses en cuadrícula 2x2).

    python3 recortar2.py   ->  maestro_entrega.png ... nina_feliz.png ... nino_saluda.png  y  poses.js

Cada cuadrante: GrabCut dentro del recuadro de la figura (píxeles con color o sombra marcada),
sin la sombra suave del suelo, con el contorno oscuro #1B261F horneado como el resto del canal.
"""
import cv2, json
import numpy as np

HOJAS = {   # hoja: (nombres en orden arriba-izq, arriba-der, abajo-izq, abajo-der; umbral estricto si viste de blanco)
    'hojas/caras_expresiones.jpg':       (['cara_sonrisa', 'cara_habla', 'cara_abierta', 'cara_parpadeo'], False),
    'hojas/poses_cuerpo_2.jpg':          (['maestro_movil', 'maestro_senala', 'maestro_piensa', 'maestro_celebra'], True),
    'hojas/alumno_poses_2_sinlogo.png':  (['nino_saluda2', 'nino_tableta', 'nino_piensa', 'nino_salta'], False),
    'hojas/alumna_poses_2_sinlogo.png':  (['nina_saluda2', 'nina_tableta', 'nina_piensa', 'nina_salta'], False),
}
K = 2
aspect = {}
for hoja, (nombres, estricto) in HOJAS.items():
    img = cv2.imread(hoja)
    H, W = img.shape[:2]
    for q, nombre in enumerate(nombres):
        qx, qy = (q % 2) * W // 2, (q // 2) * H // 2
        cuad = img[qy:qy + H // 2, qx:qx + W // 2]
        hsv = cv2.cvtColor(cuad, cv2.COLOR_BGR2HSV)
        # «tinta»: lo que claramente no es fondo ni sombra suave
        tinta = ((hsv[..., 2] < 200) | (hsv[..., 1] > 40)).astype(np.uint8)
        tinta = cv2.morphologyEx(tinta, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
        ys, xs = np.where(tinta > 0)
        x0, y0, x1, y1 = xs.min(), ys.min(), xs.max(), ys.max()
        m = 12
        x0, y0 = max(0, x0 - m), max(0, y0 - m)
        x1, y1 = min(cuad.shape[1] - 1, x1 + m), min(cuad.shape[0] - 1, y1 + m)
        crop = cuad[y0:y1 + 1, x0:x1 + 1]
        big = cv2.resize(crop, None, fx=K, fy=K, interpolation=cv2.INTER_LANCZOS4)
        mask = np.zeros(big.shape[:2], np.uint8)
        rect = (m * K // 2, m * K // 2, big.shape[1] - m * K, big.shape[0] - m * K)
        bgd, fgd = np.zeros((1, 65), np.float64), np.zeros((1, 65), np.float64)
        cv2.grabCut(big, mask, rect, bgd, fgd, 8, cv2.GC_INIT_WITH_RECT)
        fg = np.where((mask == 1) | (mask == 3), 255, 0).astype(np.uint8)
        bh = cv2.cvtColor(big, cv2.COLOR_BGR2HSV)
        # fondo y sombra suave (el maestro lleva pantalón blanco: umbral más estricto)
        claro = ((bh[..., 2] > 244) & (bh[..., 1] < 10)) if estricto else ((bh[..., 2] > 214) & (bh[..., 1] < 22))
        # se quita lo claro conectado con el exterior (no la camiseta ni la hoja, que están cerradas por contorno)
        ext = np.zeros((big.shape[0] + 4, big.shape[1] + 4), np.uint8)
        cl = claro.astype(np.uint8) * 255
        cl = cv2.copyMakeBorder(cl, 1, 1, 1, 1, cv2.BORDER_CONSTANT, value=255)
        cv2.floodFill(cl, ext, (0, 0), 128)
        exterior = (cl[1:-1, 1:-1] == 128)
        fg[exterior] = 0
        n, lab, stats, _ = cv2.connectedComponentsWithStats(fg)
        if n > 1:
            keep = 1 + np.argmax(stats[1:, cv2.CC_STAT_AREA])
            fg = np.where(lab == keep, 255, 0).astype(np.uint8)
        fg = cv2.morphologyEx(fg, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
        # rellena huecos interiores
        inv = 255 - fg; h2 = np.zeros((fg.shape[0] + 2, fg.shape[1] + 2), np.uint8)
        inv2 = inv.copy(); cv2.floodFill(inv2, h2, (0, 0), 0); fg = fg | inv2
        fg = cv2.GaussianBlur(fg, (3, 3), 0)
        rgba = cv2.cvtColor(big, cv2.COLOR_BGR2BGRA); rgba[..., 3] = fg
        ys, xs = np.where(fg > 10)
        rgba = rgba[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
        pad = 12
        rgba = cv2.copyMakeBorder(rgba, pad, pad, pad, pad, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0))
        a = rgba[..., 3]
        contorno = cv2.GaussianBlur(cv2.dilate(a, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11))), (3, 3), 0)
        base = np.zeros_like(rgba); base[..., 0], base[..., 1], base[..., 2] = 0x1F, 0x26, 0x1B
        af = a[..., None] / 255.0
        out = np.zeros(rgba.shape, np.float32)
        out[..., :3] = rgba[..., :3] * af + base[..., :3] * (1 - af)
        out[..., 3] = np.maximum(a, contorno)
        cv2.imwrite(f'recortes/{nombre}.png', out.astype(np.uint8))
        aspect[nombre] = round(out.shape[1] / out.shape[0], 3)
        print(nombre, out.shape[1], 'x', out.shape[0])
open('recortes/poses_v4.js', 'w').write('// ancho/alto de cada recorte (lo escribe recortar2.py)\nObject.assign(window.POSES2, ' + json.dumps(aspect) + ');\n')
