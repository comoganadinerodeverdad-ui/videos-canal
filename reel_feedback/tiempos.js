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
  s1_gancho: 2.84,
  s2_dos_trabajos: 5.4,
  s3_comparan: 4.2,
  s4_feedback: 5.74,
  s5_frase: 3.8,
  s5b_ejemplo: 6.36,
  s6_reto: 7.18,
  s6b_guardalo: 3.53,
  s7_credito: 6.34,
};
// Tramos con voz de cada escena (s desde su inicio) y envolvente de la voz a 30 fps
window.VOZ = {"s1_gancho": [[0.06, 1.91], [1.94, 2.29]], "s2_dos_trabajos": [[0.3, 1.24], [1.28, 1.64], [1.68, 1.79], [2.35, 3.3], [3.32, 3.52], [3.61, 4.24], [4.27, 4.53], [4.57, 4.84]], "s3_comparan": [[0.31, 1.01], [1.21, 2.37], [2.4, 2.79], [2.98, 3.64]], "s4_feedback": [[0.31, 2.17], [2.26, 2.67], [2.79, 3.36], [3.89, 3.99], [4.05, 4.86], [4.95, 5.07], [5.12, 5.16]], "s5_frase": [[0.31, 1.31], [1.33, 2.05], [2.32, 3.11], [3.17, 3.24]], "s5b_ejemplo": [[0.31, 0.75], [0.77, 0.92], [1.31, 2.24], [2.31, 2.79], [3.42, 3.74], [3.75, 3.94], [3.95, 4.24], [4.31, 4.46], [4.49, 4.94], [4.99, 5.69], [5.71, 5.87]], "s6_reto": [[0.31, 1.43], [1.5, 1.58], [1.99, 2.96], [3.0, 3.54], [3.55, 3.83], [3.85, 4.13], [4.6, 5.04], [5.07, 5.19], [5.81, 6.33], [6.36, 6.54], [6.57, 6.63]], "s6b_guardalo": [[0.31, 0.98], [1.03, 2.4], [2.41, 2.88], [2.91, 2.98]], "s7_credito": [[0.31, 0.57], [0.63, 1.89], [1.98, 2.63], [2.64, 4.02], [4.04, 4.43]]};
window.VOZ_ENV = '00677997887999789974898678886688853876687687676457778877405565434553200000000000000000000000002389857998788865589889755476237876667873135420000000000000000478999899857986689975698899731678653004678798886358777765238767653056543443100000000000000000000000001787798777996799797542000006779998997658976776697666988644876417886678866630000026779967578777757666310000000000000000000000001458787999879879988998788864389655799778876465664323887410069867775776510038985898677786555510000000000000038730579843897786888888564664400056511210000000000000000000000000688799866689988884389875587884378858988986798654565420000000057976688678877757667764201420000000000000000000000000599898888877534665200000000000289887887997996338977887687520266676667775554000000000000000000078999898423998628986777520488741388787563675730388886774785357566423254321000000000000000000000008987348889887798797457998998875464025420000000000002799679997578654689988555686203877677779888895378788663287735554000000000000004776776677885236520000000000000000004676789799845863177434233000000000000000000000000047998999677788999889507899887427888777788788776577787667557756636677645556536525300000000000000000000000001689998610577599867898889978977998787654542456530005788869987975579874245988689843665698886768953376368734886873156545544232100000000000000000000000000000000000000000000000000000000';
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
