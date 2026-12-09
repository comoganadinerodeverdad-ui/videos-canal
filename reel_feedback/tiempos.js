// =====================================================================
//  TIEMPOS DEL REEL — lo único que hay que tocar para cuadrar con voz.wav
// =====================================================================
//
//  DURACIONES: segundos que dura cada escena = lo que tarda tu voz en decir
//  esa frase (incluida la pausa que la sigue). La suma es la duración del reel.
//  "python3 ajustar_tiempos.py" las calcula solas a partir de voz.wav
//  (reescribe solo el bloque entre las marcas <DURACIONES>).
//
// <DURACIONES>
window.DURACIONES = {
  s1_gancho:       4.4,  // ¿Y si la nota no es lo que más ayuda a aprender?
  s2_dos_trabajos: 6.6,  // Devuelve un trabajo con nota. Ahora devuelve otro solo con un comentario.
  s3_comparan:     5.6,  // Con el número, el alumno mira el del compañero y deja de leer.
  s4_feedback:     7.4,  // Mariana Morales defiende un feedback que diga qué va bien y qué paso dar después.
  s5_frase:        5.4,  // Una frase concreta vale más que un número suelto.
  s6_reto:         9.6,  // Esta semana prueba esto: devuelve un trabajo con un solo comentario, sin nota. Y mira qué pasa.
  s7_credito:      8.6,  // Me inspiro en Mariana Morales, «La evaluación formativa». Aplicación a primaria: idea propia.
};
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
  s6_reto:         { prueba: null, trabajo: null, comentario: null, sinnota: null, mira: null },
  s7_credito:      { autora: null, libro: null, aplicacion: null, idea: null },
};
