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
  s1_gancho: 7.53,
  s2_examen: 3.97,
  s3_giro: 2.75,
  s4_salida: 4.06,
  s5_gusta: 3.62,
  s6_dudas: 4.75,
  s7_dimemas: 4.57,
  s8_presion: 3.7,
  s9_pregunta: 2.51,
  s10_web: 3.49,
  s11_credito: 6.03,
};
// Tramos con voz de cada escena (s desde su inicio) y envolvente de la voz a 30 fps
window.VOZ = {"s1_gancho": [[0.06, 0.74], [0.77, 2.07], [2.47, 4.38], [4.4, 4.78], [4.8, 5.14], [5.15, 5.53], [5.96, 6.98]], "s2_examen": [[0.31, 1.35], [1.38, 1.54], [2.01, 3.13], [3.26, 3.43]], "s3_giro": [[0.3, 0.5], [0.52, 1.36], [1.53, 2.06], [2.15, 2.24]], "s4_salida": [[0.33, 1.49], [1.63, 2.05], [2.06, 2.42], [2.44, 2.51], [2.83, 3.06], [3.08, 3.41], [3.44, 3.5]], "s5_gusta": [[0.31, 0.71], [0.72, 0.78], [1.29, 1.44], [1.45, 1.86], [1.89, 2.17], [2.74, 3.08]], "s6_dudas": [[0.31, 1.04], [1.05, 1.7], [2.23, 2.71], [2.74, 2.89], [2.9, 3.09], [3.2, 3.32], [3.33, 4.21]], "s7_dimemas": [[0.31, 1.22], [1.42, 1.64], [1.68, 1.89], [2.34, 2.72], [2.76, 3.11], [3.33, 4.04]], "s8_presion": [[0.29, 0.9], [0.93, 1.72], [1.87, 2.63], [2.64, 3.17]], "s9_pregunta": [[0.31, 0.48], [0.51, 1.13], [1.14, 1.75], [1.82, 1.97]], "s10_web": [[0.31, 0.52], [0.53, 1.43], [1.81, 2.51], [2.54, 2.69], [2.76, 2.98]], "s11_credito": [[0.31, 0.7], [0.75, 1.49], [1.51, 1.94], [1.96, 2.14], [2.3, 2.7], [3.03, 4.12]]};
window.VOZ_ENV = '02879988625999997997641598998986778787775676778754675677567753100000000000377679989988678798898764477767874547875567668687576567654168778856884167766664444656456655420000000000001667867857788987887778886556875200000000000000000000000006679989988768888997877876898654226652000000000000004785279777898888755577688554577752100167662000000000000000000000000058978227988997687887687887666653000006899975554874333002321000000000000000000000002678898898987887999998756567887776531000255588976887426747544543233100000000257678417857875442033000000000000000000000000069977688656634300000000000000058853899997677795167754664200000000000000005688668764100000000000000000000000004896379999897868968963378644455653664334310000000000000002699998997688631676426877530038842797997787678888877656455631000000000000000000000000378999865459987644488988874200000099988523688763100000000000048899868997314799886554210000022257755786577653344320000000000000000000000002347879835997687861689689977876567987587542000035669989978887686546963367677676577643420000000000000000000000001798745898777678974388764399689778986874676310454320000000000000000000000000568873279989966389779977899879985210000000000666668966577778887655034542122776421000000000000000000000001455898669941089989976999996688867521989966437764225444100002226887656531000000000688447855896658968853766766643343100000000000000000000000000000000000000000000000000000000';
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
