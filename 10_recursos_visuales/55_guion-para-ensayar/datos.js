// Saca de laminas.html lo que necesita el guion para ensayar: número, id, parte, tema, título, guion y tiempos de cada
// lámina, y aparte las láminas de respaldo (las que empiezan con "r-"), que no se presentan y se abren con R.
// Uso: node datos.js <laminas.html> > datos.json
const fs = require("fs");
const s = fs.readFileSync(process.argv[2], "utf8");
const i = s.indexOf("const NOTAS = {"), j = s.indexOf("};", i);
const NOTAS = eval("(" + s.slice(i + 14, j + 1) + ")");
const limpiar = (h) => h.replace(/<br\s*\/?>/g, " ").replace(/<[^>]+>/g, "").replace(/&nbsp;/g, " ").replace(/&amp;/g, "&").replace(/\s+/g, " ").trim();
const secs = [...s.matchAll(/<section class="lam[^"]*" id="([^"]+)"([^>]*)>([\s\S]*?)<\/section>/g)];
let t = 0, n = 0; const out = [], respaldo = [];
for (const m of secs) {
  const id = m[1], attrs = m[2], cuerpo = m[3];
  const at = (k) => { const x = new RegExp(k + '="([^"]*)"').exec(attrs); return x ? x[1] : null; };
  const h1 = /<h1[^>]*>([\s\S]*?)<\/h1>/.exec(cuerpo);
  const notas = [].concat(NOTAS[id] || []);
  if (id.startsWith("r-")) { respaldo.push({ r: respaldo.length + 1, id, tema: at("data-tema"), titulo: h1 ? limpiar(h1[1]) : null, notas }); continue; }
  n++;
  const palabras = notas.map((x) => x.split(/\s+/).filter(Boolean).length);
  const dur = palabras.reduce((a, b) => a + b, 0) / 2.7 + notas.length;
  out.push({ n, id, cab: at("data-cab"), tema: at("data-tema"), titulo: h1 ? limpiar(h1[1]) : null, estados: +(at("data-estados") || 0), notas, arr: Array.isArray(NOTAS[id]), palabras, inicio: t, dur });
  t += dur;
}
console.log(JSON.stringify({ total: t, palabras: out.reduce((a, l) => a + l.palabras.reduce((x, y) => x + y, 0), 0), laminas: out, respaldo }, null, 1));
