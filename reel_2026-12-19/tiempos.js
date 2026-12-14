// =====================================================================
//  TIEMPOS DEL REEL — lo único que hay que tocar para cuadrar con voz.wav
// =====================================================================
//
//  DURACIONES: segundos que dura cada escena = lo que tarda tu voz en decir
//  esa frase (incluida la pausa que la sigue). La suma es la duración del reel.
//  "python3 preparar_voz.py" las calcula solas a partir de tus grabaciones
//  (reescribe solo el bloque entre las marcas <DURACIONES>).
//
// <DURACIONES>
// (Estimadas hasta que llegue el audio: preparar_voz.py las reescribe.)
window.DURACIONES = {
  s1_gancho: 2.4,
  s2_pantalla: 3.3,
  s3_esperar: 2.7,
  s4_sofa: 3.7,
  s5_normal: 3.7,
  s6_inventar: 4.2,
  s7_cohete: 3.3,
  s8_estimulo: 6.5,
  s9_despierta: 4.5,
  s10_vacaciones: 4.2,
  s11_sencillas: 3.4,
  s12_credito: 6.2,
  s13_pregunta: 4.2,
};
window.VOZ = {};
window.VOZ_ENV = '';
// </DURACIONES>
//
//  CLAVES: segundo exacto (contado desde el inicio de SU escena) en que dices
//  cada palabra clave. Con null se calcula solo, según la posición de la
//  palabra dentro de la frase. Si al ver el vídeo una palabra resaltada llega
//  antes o después que tu voz, pon aquí el segundo exacto.
//
window.CLAVES = {
  s1_gancho: {},
  s2_pantalla: {},
  s3_esperar: {},
  s4_sofa: {},
  s5_normal: {},
  s6_inventar: {},
  s7_cohete: {},
  s8_estimulo: {},
  s9_despierta: {},
  s10_vacaciones: {},
  s11_sencillas: {},
  s12_credito: {},
  s13_pregunta: {},
};
