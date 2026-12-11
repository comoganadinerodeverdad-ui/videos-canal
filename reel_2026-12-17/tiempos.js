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
  s1_gancho: 3.5,
  s2_fichas: 3.84,
  s3_zonas: 5.37,
  s4_descarga: 3.84,
  s5_gratis: 2.82,
  s6_instalar: 5.88,
  s7_app: 2.31,
  s8_semana: 3.16,
  s9_perfil: 2.48,
  s10_cierre: 5.13,
};
window.VOZ = {};
window.VOZ_ENV = "";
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
