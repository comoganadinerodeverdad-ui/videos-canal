# -*- coding: utf-8 -*-
"""Prueba de Manim (gratis, MIT) para reels de Mates: fracciones equivalentes 3/4 = 6/8.
Uso: manim -qh --fps 30 -r 1080,1920 escena.py Fracciones   (vertical 1080×1920, fondo de marca, letra Lora)"""
import pathlib
import manimpango
from manim import *

AQUI = pathlib.Path(__file__).resolve().parent
manimpango.register_font(str(AQUI.parent / 'comun' / 'fonts' / 'Lora.ttf'))
manimpango.register_font(str(AQUI.parent / 'comun' / 'fonts' / 'Poppins-Bold.ttf'))

config.pixel_width, config.pixel_height = 1080, 1920
config.frame_width, config.frame_height = 9, 16
config.frame_rate = 30
config.background_color = '#2D3E36'

CREMA, CORAL, AMARILLO, MENTA, AZUL, DORADO, OSCURO = '#F1EAD6', '#E5836F', '#F0CD5A', '#8FCFAE', '#8DBBD6', '#C4A470', '#1B261F'


class Fracciones(Scene):
    def construct(self):
        # una tableta de chocolate en 4 trozos (centrada en la zona segura)
        W, H, Y = 6.2, 2.1, 1.9
        trozos = VGroup(*[RoundedRectangle(corner_radius=.08, width=W / 4, height=H, stroke_color=OSCURO, stroke_width=6,
                                           fill_color=CREMA, fill_opacity=1) for _ in range(4)]).arrange(RIGHT, buff=0).move_to(UP * Y)
        marco = RoundedRectangle(corner_radius=.18, width=W + .3, height=H + .3, stroke_color=DORADO, stroke_width=8).move_to(trozos)
        self.play(FadeIn(marco, scale=.8), LaggedStart(*[GrowFromCenter(t) for t in trozos], lag_ratio=.12), run_time=.6)

        # se colorean 3 de 4, uno a uno, y aparece 3/4
        f1 = VGroup(Text('3', font='Lora', weight=BOLD, color=CORAL), Line(LEFT * .55, RIGHT * .55, color=CREMA, stroke_width=8),
                    Text('4', font='Lora', weight=BOLD, color=CREMA)).arrange(DOWN, buff=.14).scale(1.9).move_to(DOWN * 1.5 + LEFT * 1.95)
        self.play(LaggedStart(*[t.animate.set_fill(CORAL) for t in trozos[:3]], lag_ratio=.35), Write(f1), run_time=1.1)

        # cada trozo se parte en dos: líneas que se dibujan → 8 trozos, 6 coloreados
        cortes = VGroup(*[Line(t.get_top(), t.get_bottom(), color=OSCURO, stroke_width=6) for t in trozos])
        self.play(LaggedStart(*[Create(c) for c in cortes], lag_ratio=.15), trozos.animate.scale(1.02), run_time=.8)
        f2 = VGroup(Text('6', font='Lora', weight=BOLD, color=CORAL), Line(LEFT * .55, RIGHT * .55, color=CREMA, stroke_width=8),
                    Text('8', font='Lora', weight=BOLD, color=CREMA)).arrange(DOWN, buff=.14).scale(1.9).move_to(DOWN * 1.5 + RIGHT * 1.95)
        igual = Text('=', font='Lora', weight=BOLD, color=AMARILLO).scale(2.5).move_to(DOWN * 1.5)
        self.play(TransformFromCopy(f1, f2), FadeIn(igual, scale=2.5), run_time=.9)

        # remate: recuadro amarillo que se dibuja alrededor de la igualdad, y la tableta da un saltito
        caja = SurroundingRectangle(VGroup(f1, igual, f2), color=AMARILLO, buff=.35, corner_radius=.2, stroke_width=9)
        self.play(Create(caja), Indicate(igual, color=AMARILLO, scale_factor=1.4), marco.animate.shift(UP * .15), trozos.animate.shift(UP * .15), cortes.animate.shift(UP * .15), run_time=.8)
        self.play(marco.animate.shift(DOWN * .15), trozos.animate.shift(DOWN * .15), cortes.animate.shift(DOWN * .15),
                  Wiggle(f2, scale_value=1.08, rotation_angle=.04 * TAU), run_time=.8)
