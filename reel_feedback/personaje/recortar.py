"""Recorta las poses del maestro (hoja de Gemini «Mini maestro 3D flotante») con fondo transparente.

    python3 recortar.py   ->  maestro_saludo.png, maestro_explica.png, maestro_libro.png, maestro_bienvenida.png

Fondo blanco: GrabCut dentro del rectángulo de cada figura, sin la sombra del suelo.
"""
import cv2
import numpy as np

hoja = cv2.imread('hoja_personaje_v2.jpg')
# rectángulo de la figura en la hoja (x0, y0, x1, y1) y fila de las suelas (la sombra queda debajo)
POSES = {
    'saludo':     ((195, 130, 400, 500), 497),
    'explica':    ((625, 130, 870, 500), 497),
    'libro':      ((175, 595, 380, 962), 959),
    'bienvenida': ((615, 595, 870, 962), 959),
}
K = 3  # se trabaja a 3x para un borde más fino
for nombre, ((x0, y0, x1, y1), suela) in POSES.items():
    m = 14
    crop = hoja[y0 - m:y1 + m, x0 - m:x1 + m]
    big = cv2.resize(crop, None, fx=K, fy=K, interpolation=cv2.INTER_LANCZOS4)
    mask = np.zeros(big.shape[:2], np.uint8)
    rect = (m * K // 2, m * K // 2, big.shape[1] - m * K, (suela - y0 + m) * K - m * K // 2)
    bgd, fgd = np.zeros((1, 65), np.float64), np.zeros((1, 65), np.float64)
    cv2.grabCut(big, mask, rect, bgd, fgd, 8, cv2.GC_INIT_WITH_RECT)
    fg = np.where((mask == 1) | (mask == 3), 255, 0).astype(np.uint8)
    # Fondo casi blanco y sin saturación -> transparente (por si GrabCut deja halos)
    hsv = cv2.cvtColor(big, cv2.COLOR_BGR2HSV)
    blanco = (hsv[..., 2] > 246) & (hsv[..., 1] < 10)
    borde = cv2.dilate(255 - fg, np.ones((9, 9), np.uint8)) > 0
    fg[blanco & borde] = 0
    fg[(suela - y0 + m) * K:, :] = 0
    n, lab, stats, _ = cv2.connectedComponentsWithStats(fg)
    if n > 1:
        keep = 1 + np.argmax(stats[1:, cv2.CC_STAT_AREA])
        fg = np.where(lab == keep, 255, 0).astype(np.uint8)
    fg = cv2.morphologyEx(fg, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    fg = cv2.GaussianBlur(fg, (3, 3), 0)
    rgba = cv2.cvtColor(big, cv2.COLOR_BGR2BGRA)
    rgba[..., 3] = fg
    ys, xs = np.where(fg > 10)
    rgba = rgba[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    # Contorno oscuro #1B261F (como el resto de ilustraciones del canal) y margen para él
    pad = 16
    rgba = cv2.copyMakeBorder(rgba, pad, pad, pad, pad, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0))
    a = rgba[..., 3]
    contorno = cv2.GaussianBlur(cv2.dilate(a, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15))), (3, 3), 0)
    base = np.zeros_like(rgba)
    base[..., 0], base[..., 1], base[..., 2], base[..., 3] = 0x1F, 0x26, 0x1B, contorno
    af = a[..., None] / 255.0
    out = base.astype(np.float32)
    out[..., :3] = rgba[..., :3] * af + base[..., :3] * (1 - af)
    out[..., 3] = np.maximum(a, contorno)
    rgba = out.astype(np.uint8)
    cv2.imwrite(f'maestro_{nombre}.png', rgba)
    print(nombre, rgba.shape[1], 'x', rgba.shape[0])
