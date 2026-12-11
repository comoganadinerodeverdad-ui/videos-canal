// =====================================================================
//  TIEMPOS DEL REEL «¿Seguirías yendo al cine?» — lo único que hay que tocar para cuadrar con voz.wav
// =====================================================================
//
//  DURACIONES: segundos de cada escena (frase + pausa). "python3 preparar_voz.py" las calcula
//  a partir de tu audio y reescribe solo el bloque entre las marcas <DURACIONES>.
//  Ahora mismo son una ESTIMACIÓN (aún no hay audio). Si una escena no está aquí, se quita del reel
//  (por ejemplo, s10_web si tu audio no lleva «Lo puedes ver en la web…»).
//
// <DURACIONES>
window.DURACIONES = {
  s1_gancho: 7.47,
  s2_examen: 3.72,
  s3_giro: 2.29,
  s4_salida: 3.89,
  s5_gusta: 2.64,
  s6_dudas: 4.43,
  s7_dimemas: 2.64,
  s8_presion: 3.72,
  s9_pregunta: 2.82,
  s10_web: 3.36,
  s11_credito: 6.59,
};
window.VOZ = {};
window.VOZ_ENV = '';
// </DURACIONES>
//
//  CLAVES: segundo exacto (desde el inicio de SU escena) en que dices cada palabra clave.
//  Con null se calcula solo. Si una palabra resaltada llega antes o después que tu voz, pon aquí el segundo.
//
window.CLAVES = {
  s1_gancho:       { cine: null, interrogatorio: null, yendo: null },
  s2_examen:       { resume: null, argumento: null, que: null, director: null },
  s3_giro:         { libros: null, hacemos: null },
  s4_salida:       { salida: null, nadie: null, comenta: null },
  s5_gusta:        { haz: null, gustado: null, no: null },
  s6_dudas:        { dudas: null, repite: null, suena: null },
  s7_dimemas:      { porque: null, prueba: null, dime: null },
  s8_presion:      { alumnado: null, nose: null, presionado: null },
  s9_pregunta:     { libro: null, interrogaron: null, ti: null },
  s10_web:         { web: null, enlace: null, descripcion: null },
  s11_credito:     { autora: null, libro: null, aplicacion: null, idea: null },
};
