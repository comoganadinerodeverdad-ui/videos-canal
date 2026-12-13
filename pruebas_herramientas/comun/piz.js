// Pizarrín (el de siempre, en SVG) para las pruebas: piz(id, ancho) devuelve el SVG; animaPiz(id, t, {anda, salto, mira}) lo mueve.
const PC = { dark: '#1B261F', gold: '#C4A470', goldDark: '#A88B57', cream: '#F1EAD6', coral: '#E5836F', boardIn: '#3C5548' };
function piz(id, w) {
  const d = PC.dark;
  return `<svg width="${w}" height="${w * 320 / 300}" viewBox="-40 -10 300 320" style="overflow:visible">
    <g id="${id}_legL"><line x1="78" y1="200" x2="74" y2="272" stroke="${d}" stroke-width="10" stroke-linecap="round"/><ellipse cx="64" cy="280" rx="24" ry="11" fill="${PC.coral}" stroke="${d}" stroke-width="5"/></g>
    <g id="${id}_legR"><line x1="142" y1="200" x2="146" y2="272" stroke="${d}" stroke-width="10" stroke-linecap="round"/><ellipse cx="156" cy="280" rx="24" ry="11" fill="${PC.coral}" stroke="${d}" stroke-width="5"/></g>
    <g id="${id}_armL"><path d="M16 120 Q-6 142 -16 170" fill="none" stroke="${d}" stroke-width="9" stroke-linecap="round"/><circle cx="-17" cy="174" r="12" fill="${PC.cream}" stroke="${d}" stroke-width="5"/></g>
    <g id="${id}_armR"><path d="M204 120 Q226 142 236 170" fill="none" stroke="${d}" stroke-width="9" stroke-linecap="round"/><circle cx="237" cy="174" r="12" fill="${PC.cream}" stroke="${d}" stroke-width="5"/></g>
    <rect x="10" y="20" width="200" height="186" rx="18" fill="${PC.gold}" stroke="${d}" stroke-width="7"/>
    <rect x="27" y="37" width="166" height="152" rx="9" fill="${PC.boardIn}" stroke="${d}" stroke-width="4"/>
    <ellipse id="${id}_eL" cx="80" cy="98" rx="22" ry="26" fill="${PC.cream}" stroke="${d}" stroke-width="4"/><circle id="${id}_pL" cx="80" cy="101" r="9.5" fill="${d}"/>
    <ellipse id="${id}_eR" cx="140" cy="98" rx="22" ry="26" fill="${PC.cream}" stroke="${d}" stroke-width="4"/><circle id="${id}_pR" cx="140" cy="101" r="9.5" fill="${d}"/>
    <circle cx="60" cy="140" r="9" fill="${PC.coral}" opacity=".65"/><circle cx="160" cy="140" r="9" fill="${PC.coral}" opacity=".65"/>
    <path id="${id}_m" d="M92 144 Q110 160 128 144" fill="none" stroke="${PC.cream}" stroke-width="5.5" stroke-linecap="round"/>
    <rect x="28" y="200" width="164" height="11" rx="4" fill="${PC.goldDark}" stroke="${d}" stroke-width="3.5"/></svg>`;
}
function animaPiz(id, t, o = {}) {
  const r = (e, cx, cy, a) => document.getElementById(id + e).setAttribute('transform', `rotate(${a} ${cx} ${cy})`);
  const w = o.anda ? 22 * Math.sin(2 * Math.PI * 2.4 * t) : 0, s = o.salto || 0;
  r('_legL', 78, 200, w); r('_legR', 142, 200, -w);
  r('_armL', 16, 120, s ? -60 * s : -w * .6); r('_armR', 204, 120, s ? 60 * s : w * .6);
  const [mx, my] = o.mira || [3, -3];
  for (const k of ['L', 'R']) document.getElementById(id + '_p' + k).setAttribute('transform', `translate(${mx} ${my})`);
  const p = (t % 2.9) > 2.78 ? .15 : 1;
  document.getElementById(id + '_eL').setAttribute('ry', 26 * p); document.getElementById(id + '_eR').setAttribute('ry', 26 * p);
  document.getElementById(id + '_m').setAttribute('d', `M92 144 Q110 ${160 + 10 * s} 128 144`);
}
