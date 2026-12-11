// =====================================================================
//  TIEMPOS DEL REEL «Cómo funciona mi web» — lo único que hay que tocar para cuadrar con voz.wav
// =====================================================================
//
//  DURACIONES: segundos de cada escena (frase + pausa). "python3 preparar_voz.py" las calcula
//  a partir de tu audio y reescribe solo el bloque entre las marcas <DURACIONES>.
//  Ahora mismo son una ESTIMACIÓN (aún no hay audio).
//
// <DURACIONES>
window.DURACIONES = {
  s1_gancho: 3.52,
  s2_fichas: 4.04,
  s3_zonas: 5.74,
  s4_descarga: 4.34,
  s5_gratis: 3.13,
  s6_instalar: 6.33,
  s7_app: 2.28,
  s8_semana: 2.92,
  s9_perfil: 2.22,
  s10_cierre: 6.1,
};
// Tramos con voz de cada escena (s desde su inicio) y envolvente de la voz a 30 fps
window.VOZ = {"s1_gancho": [[0.06, 1.2], [1.49, 2.77]], "s2_fichas": [[0.3, 0.73], [0.76, 1.36], [1.54, 1.79], [1.8, 1.95], [2.02, 2.35], [2.39, 2.81], [2.94, 3.13], [3.16, 3.49]], "s3_zonas": [[0.31, 1.58], [1.59, 1.87], [2.34, 2.86], [3.08, 3.52], [3.53, 3.63], [3.66, 3.94], [4.06, 4.15], [4.16, 5.16]], "s4_descarga": [[0.31, 0.89], [1.12, 2.02], [2.03, 2.5], [2.66, 2.92], [2.98, 3.58], [3.66, 3.79]], "s5_gratis": [[0.31, 0.75], [0.76, 1.02], [1.18, 1.76], [1.78, 2.21], [2.22, 2.53]], "s6_instalar": [[0.31, 0.59], [0.6, 1.25], [1.26, 1.72], [2.27, 3.27], [3.46, 3.59], [3.65, 4.06], [4.31, 4.87], [4.91, 5.58], [5.59, 5.7]], "s7_app": [[0.31, 0.73], [0.74, 1.02], [1.03, 1.49]], "s8_semana": [[0.3, 2.36]], "s9_perfil": [[0.31, 1.67]], "s10_cierre": [[0.31, 0.57], [0.59, 1.45], [1.46, 2.06], [2.59, 2.94], [2.96, 3.21], [3.24, 3.51], [3.58, 3.65]]};
window.VOZ_ENV = '029996898995479899777568986344666641000000004885558976689743887677887755666666776530000011000000000000000000000000136776498988317988998988987666431000015688895289861088688887660378787788755200058876522778456664100000000000000000000000007997698799777997897579898527988976887459856665310000000000000688998664688865300000035897388689843762177764553000363288687665666865348876544554344210000000000000000000000000898865698886687652000000486699777864799737953577665399788889977653000008966977514887778866887453652036453000000000000000000000000079987579899842565356530000476679997687579953389779764567834577646652200000000000000000000000002599898746987897788768878754268875687756543000000000000000079968799999996789766599966774410000067530598778987876300000006787556886588688417874268867777775556534432222000000000000000000000000786448999998538856887248767867877652000000400000000000000000000000001348998996876689557878884388578986667878863688887798675567533410000000000000000000000000798899888899766787786987778743877556576320000000000000000000000000059957763689845987988389878887478536785378778747766541000000000000000699799985522977765116654433200220000000000000223000000000000000000000000000000000000000000000000000000000';
// </DURACIONES>
//
//  CLAVES: segundo exacto (desde el inicio de SU escena) en que dices cada palabra clave.
//  Con null se calcula solo. Si una palabra resaltada llega antes o después que tu voz, pon aquí el segundo.
//
window.CLAVES = {
  s1_gancho:     { aqui: null, tienes: null, web: null },
  s2_fichas:     { fichas: null, aula: null, descargar: null, imprimir: null },
  s3_zonas:      { zona: null, lengua: null, mates: null, medio: null },
  s4_descarga:   { entras: null, eliges: null, descargas: null, ficha: null },
  s5_gratis:     { gratis: null, falta: null, registrarse: null },
  s6_instalar:   { mano: null, abrela: null, pulsa: null, anadir: null, inicio: null },
  s7_app:        { tienes: null, app: null },
  s8_semana:     { subiendo: null, nuevo: null, semana: null },
  s9_perfil:     { enlace: null, perfil: null },
  s10_cierre:    { ficha: null, preparase: null, leo: null, comentarios: null },
};
