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
window.DURACIONES = {
  s1_gancho: 3.01,
  s2_dos_trabajos: 5.64,
  s3_comparan: 4.37,
  s4_feedback: 5.91,
  s5_frase: 3.97,
  s5b_ejemplo: 6.53,
  s6_reto: 7.35,
  s6b_guardalo: 3.7,
  s7_credito: 6.34,
};
// Tramos con voz de cada escena (s desde su inicio) y envolvente de la voz a 30 fps
window.VOZ = {"s1_gancho": [[0.06, 1.91], [1.94, 2.29]], "s2_dos_trabajos": [[0.3, 1.24], [1.28, 1.64], [1.68, 1.79], [2.42, 3.37], [3.39, 3.59], [3.68, 4.31], [4.34, 4.6], [4.64, 4.91]], "s3_comparan": [[0.31, 1.01], [1.21, 2.37], [2.4, 2.79], [2.98, 3.64]], "s4_feedback": [[0.31, 2.17], [2.26, 2.67], [2.79, 3.36], [3.89, 3.99], [4.05, 4.86], [4.95, 5.07], [5.12, 5.16]], "s5_frase": [[0.31, 1.31], [1.33, 2.05], [2.32, 3.11], [3.17, 3.24]], "s5b_ejemplo": [[0.31, 0.75], [0.77, 0.92], [1.31, 2.24], [2.31, 2.79], [3.42, 3.74], [3.75, 3.94], [3.95, 4.24], [4.31, 4.46], [4.49, 4.94], [4.99, 5.69], [5.71, 5.87]], "s6_reto": [[0.31, 1.43], [1.5, 1.58], [1.99, 2.96], [3.0, 3.54], [3.55, 3.83], [3.85, 4.13], [4.6, 5.04], [5.07, 5.19], [5.81, 6.33], [6.36, 6.54], [6.57, 6.63]], "s6b_guardalo": [[0.31, 0.98], [1.03, 2.4], [2.41, 2.88], [2.91, 2.98]], "s7_credito": [[0.31, 0.57], [0.63, 1.89], [1.98, 2.63], [2.64, 4.02], [4.04, 4.43]]};
window.VOZ_ENV = '006779978879997899748986788866888538766876876764577788774055654345532000000000000000000000000000000237986799877886558988885547622797666787311642000000000000000000078999999866996679976588889731678764103678798887338777765237856653146552443100000000000000000000000000000005877887779976897985431000058789988977669867774977667986426864258876788666410000057789776587787666664100000000000000000000000000000035788799987997899799968888536985558977788756556543379862004897777568762000599689967768755553000000000000000785106995379878878888866457543004553122000000000000000000000000000000089779966669988887369977468887328876898886688754455431000000045996678777987766665775300340000000000000000000000000000000798898888877425665100000000000789887878997985349868886777400566776577765543000000000000000000689999897327998539977877400787632597787552766710688886766774277666333454220000000000000000000000000000099842698988868978963689989988645530153100000000000128986899965876538899875557762068766777898888852888886525876455530000000000000057677666788741564100000000000000000056667888997378524863440320000000000000000000000000000006899899967778899988830889987634788877789878777657788667755765664667754555644654520000000000000000000000000000003689998610576699867898889978877898787654542456430005788769988975589864145988689843664798886759953376368734886873456554543232100000000000000000000000000000000000000000000000000000000';
// </DURACIONES>
//
//  CLAVES: segundo exacto (contado desde el inicio de SU escena) en que dices
//  cada palabra clave. Con null se calcula solo, según la posición de la
//  palabra dentro de la frase. Si al ver el vídeo una palabra resaltada llega
//  antes o después que tu voz, pon aquí el segundo exacto.
//
window.CLAVES = {
  s1_gancho:       { nota: null, aprender: null },
  s2_dos_trabajos: { nota: null, ahora: null, comentario: null },
  s3_comparan:     { numero: null, mira: null, companero: null, leer: null },
  s4_feedback:     { autora: null, feedback: null, bien: null, paso: null },
  s5_frase:        { frase: null, vale: null, numero: null },
  s5b_ejemplo:     { ejemplo: null, bien: null, ahora: null, resta: null },
  s6_reto:         { prueba: null, trabajo: null, comentario: null, sinnota: null, mira: null },
  s6b_guardalo:    { guarda: null, lunes: null, cuentame: null },
  s7_credito:      { autora: null, libro: null, aplicacion: null, idea: null },
};
