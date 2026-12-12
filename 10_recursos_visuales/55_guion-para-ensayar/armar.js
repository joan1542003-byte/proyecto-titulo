// Arma guion.html (la página para ensayar el guion) desde datos.json y claves.json.
// Uso: node armar.js <datos.json> <claves.json> <salida guion.html> <carpeta de miniaturas>
// Las miniaturas van dentro de la página, así el guion es un solo archivo que funciona sin internet y se imprime completo.
const fs = require("fs");
const [fDatos, fClaves, fSalida, fMini] = process.argv.slice(2);
const imgData = (l, k) => "data:image/jpeg;base64," + fs.readFileSync(fMini + "/" + nombreImg(l, k)).toString("base64");
const D = JSON.parse(fs.readFileSync(fDatos, "utf8"));
const C = JSON.parse(fs.readFileSync(fClaves, "utf8"));
const esc = (s) => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
const mm = (x) => { const s = Math.round(x); return Math.floor(s / 60) + ":" + String(s % 60).padStart(2, "0"); }; // redondea, como el documento 53
const dur = (x) => { const s = Math.round(x); return s < 60 ? s + " s" : Math.floor(s / 60) + " min " + (s % 60 ? (s % 60) + " s" : "").trim(); };
const primera = (t) => { const m = /^.*?[.?!](?=\s|$)/.exec(t); return m ? m[0] : t; };
const nombreImg = (l, k) => String(l.n).padStart(2, "0") + "-" + l.id + (l.notas.length > 1 ? "-" + k : "") + ".jpg";
// Negrita en la primera aparición de cada clave que esté tal cual en el texto
function marcar(texto, claves) {
  let html = esc(texto);
  for (const c of claves || []) {
    const pura = c.replace(/^[^:]*: /, "");
    const i = html.toLowerCase().indexOf(esc(pura).toLowerCase());
    if (i >= 0 && !/<b>[^<]*$/.test(html.slice(0, i))) html = html.slice(0, i) + "<b>" + html.slice(i, i + esc(pura).length) + "</b>" + html.slice(i + esc(pura).length);
  }
  return html;
}
const partes = []; let actual = null;
for (const l of D.laminas) {
  const cab = l.id === "portada" ? "Apertura" : l.id === "gracias" ? "Cierre" : (l.cab || "Cierre");
  if (!actual || actual.cab !== cab) { actual = { cab, inicio: l.inicio, laminas: [] }; partes.push(actual); }
  actual.laminas.push(l);
}
const tituloDe = (l) => l.titulo || C[l.id]?.titulo || l.tema || l.id;
function tarjeta(l) {
  const c = C[l.id] || {};
  const pasos = l.notas.map((t, k) => {
    const ck = (l.notas.length > 1 ? C[l.id + "." + k] : c) || {};
    const claves = ck.claves || [];
    return `<div class="paso" data-llave="${esc(l.arr ? l.id + "." + k : l.id)}">
      <img class="mini" src="${imgData(l, k)}" alt="Lámina ${l.n}${l.notas.length > 1 ? ", " + (ck.paso || "paso " + (k + 1)) : ""}" width="480" height="270">
      <div class="dice">
        ${l.notas.length > 1 ? `<p class="pulsa">${k === 0 ? "Al llegar" : "Pulsa"} · ${esc(ck.paso || "")}</p>` : ""}
        <p class="ancla">${esc(ck.ancla || primera(t))}</p>
        ${claves.length ? `<ol class="claves">${claves.map((x) => `<li>${esc(x)}</li>`).join("")}</ol>` : ""}
        <p class="texto">${marcar(t, claves)}</p>
        ${ck.fija ? `<p class="fija"><span>Frase fija</span>“${esc(ck.fija)}”</p>` : ""}
        ${ck.nota ? `<p class="nota-g">${esc(ck.nota)}</p>` : ""}
      </div>
    </div>`;
  }).join("");
  const tieneFija = l.notas.some((_, k) => ((l.notas.length > 1 ? C[l.id + "." + k] : c) || {}).fija);
  return `<article class="lam${c.literal ? " literal" : ""}${tieneFija ? " fija-lam" : ""}" id="l${l.n}" data-id="${l.id}">
    <header class="cab-lam"><span class="num">${l.n}</span><h3>${esc(tituloDe(l))}</h3><span class="min" title="Minuto en que empieza y duración">${mm(l.inicio)} · ${Math.round(l.dur)} s</span></header>
    ${c.idea ? `<p class="idea">${esc(c.idea)}</p>` : ""}
    ${pasos}
    ${c.corto ? `<p class="corto"><b>Si vas tarde</b> · ${esc(c.corto)} <span>Ahorra unos ${c.ahorra} s.</span></p>` : ""}
    <div class="acciones"><button class="ver" type="button" aria-expanded="false">Ver el texto</button><label class="sabida"><input type="checkbox" data-k="${l.id}"> La digo sin mirar</label></div>
  </article>`;
}
const esqueleto = D.laminas.map((l) => `<li><b>${l.n}. ${esc(tituloDe(l))}</b> <span class="min">${mm(l.inicio)}</span><br>${esc((C[l.id] || {}).idea || primera(l.notas[0] || ""))}</li>`).join("");
const G = C._general || {};
const html = `<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Guion para ensayar · Relevo</title>
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#F7F4F0">
<!-- Generado con 10_recursos_visuales/55_guion-para-ensayar/armar.sh desde el guion de laminas.html (NOTAS) y las claves
     de claves.py. No se edita a mano: si cambia el guion, se vuelve a generar. Ver 55_guion-para-ensayar-examen-2026-12.md. -->
<style>
@font-face { font-family: "Instrument Sans"; font-weight: 400; src: local("Instrument Sans Regular"), local("InstrumentSans-Regular"), url("fuentes/InstrumentSans-Regular.ttf") format("truetype"); }
@font-face { font-family: "Instrument Sans"; font-weight: 500; src: local("Instrument Sans Medium"), local("InstrumentSans-Medium"), url("fuentes/InstrumentSans-Medium.ttf") format("truetype"); }
@font-face { font-family: "Instrument Sans"; font-weight: 600; src: local("Instrument Sans SemiBold"), local("InstrumentSans-SemiBold"), url("fuentes/InstrumentSans-SemiBold.ttf") format("truetype"); }
:root { --papel: #F7F4F0; --papel2: #EFEAE3; --blanco: #FFFFFF; --tinta: #141312; --gris: #5E5954; --gris2: #7A746E; --linea: #E4DED6;
  --amarillo: #FFD54A; --celeste: #9DD6F4; --verde: #B3E788; --rosa: #F6A3CB; --rosa-o: #C9558E; --verde-o: #4E9A2E;
  --ease-out: cubic-bezier(0.23, 1, 0.32, 1);
  --sombra: 0 1px 2px rgba(20,19,18,.05), 0 10px 24px -14px rgba(20,19,18,.12), 0 36px 72px -40px rgba(20,19,18,.18);
  --f: "Instrument Sans", ui-sans-serif, system-ui, -apple-system, "Segoe UI", Roboto, sans-serif; }
* { box-sizing: border-box; }
html { background: var(--papel); -webkit-text-size-adjust: 100%; }
body { margin: 0; font-family: var(--f); color: var(--tinta); font-size: 18px; line-height: 1.55; -webkit-font-smoothing: antialiased; -webkit-tap-highlight-color: transparent; }
main { width: min(860px, 100% - 32px); margin: 0 auto; padding: calc(28px + env(safe-area-inset-top)) 0 calc(64px + env(safe-area-inset-bottom)); }
a { color: inherit; }
h1 { font-size: 40px; line-height: 1.1; letter-spacing: -0.02em; margin: 8px 0 8px; font-weight: 600; }
h2 { font-size: 27px; line-height: 1.2; letter-spacing: -0.012em; margin: 48px 0 6px; font-weight: 600; }
h2 .min { font-size: 18px; font-weight: 500; color: var(--gris); margin-left: 8px; letter-spacing: 0; }
.sub { color: var(--gris); margin: 0; font-size: 18px; }
.volver { display: inline-flex; gap: 6px; align-items: center; color: var(--gris); text-decoration: none; font-size: 16px; }
.volver svg { width: 16px; height: 16px; }
/* Modos */
.modos { position: sticky; top: 0; z-index: 5; margin: 20px -16px 0; padding: calc(10px + env(safe-area-inset-top)) 16px 10px; background: var(--papel); box-shadow: 0 1px 0 var(--linea); }
.seg { display: grid; grid-template-columns: repeat(3, 1fr); gap: 4px; padding: 4px; border-radius: 16px; background: var(--papel2); }
.seg button { font: inherit; font-size: 16px; font-weight: 500; border: 0; border-radius: 12px; padding: 10px 6px; background: transparent; color: var(--gris); cursor: pointer; transition: background-color 180ms var(--ease-out), color 180ms var(--ease-out); }
.seg button[aria-pressed="true"] { background: var(--blanco); color: var(--tinta); box-shadow: 0 1px 2px rgba(20,19,18,.08), 0 4px 12px -6px rgba(20,19,18,.18); }
.seg button:active { transform: scale(0.97); }
.avance { margin: 10px 2px 0; font-size: 15px; color: var(--gris); display: flex; justify-content: space-between; gap: 12px; }
.barra { height: 6px; border-radius: 3px; background: var(--linea); overflow: hidden; margin-top: 6px; }
.barra i { display: block; height: 100%; width: 0; background: linear-gradient(90deg, #B3E788, #4E9A2E); border-radius: 3px; transition: width 300ms var(--ease-out); }
/* Bloques de apoyo */
.caja { background: var(--blanco); border-radius: 22px; box-shadow: var(--sombra); padding: 20px 22px; margin-top: 16px; }
.caja h3 { margin: 0 0 8px; font-size: 21px; line-height: 1.25; font-weight: 600; }
.caja p, .caja li { margin: 0 0 8px; }
.caja ol, .caja ul { margin: 0; padding-left: 22px; }
details.caja summary { cursor: pointer; font-size: 21px; font-weight: 600; list-style: none; display: flex; justify-content: space-between; align-items: center; }
details.caja summary::-webkit-details-marker { display: none; }
details.caja summary::after { content: "+"; font-weight: 400; font-size: 26px; color: var(--gris); }
details.caja[open] summary::after { content: "–"; }
details.caja[open] summary { margin-bottom: 10px; }
.control { display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; margin: 6px 0 12px; }
.control div { border-radius: 16px; padding: 12px 14px; background: linear-gradient(160deg, #FFF6D6 0%, #FFE9A8 100%); }
.control b { display: block; font-size: 24px; line-height: 1.1; }
.control span { font-size: 15px; color: var(--gris); }
.literal-lista li { margin-bottom: 10px; }
.fuentes { font-size: 15px; color: var(--gris); }
.fuentes p { padding-left: 22px; text-indent: -22px; }
/* Láminas */
.lam { background: var(--blanco); border-radius: 24px; box-shadow: var(--sombra); padding: 18px 18px 14px; margin-top: 14px; scroll-margin-top: 150px; }
.cab-lam { display: grid; grid-template-columns: auto 1fr auto; gap: 12px; align-items: baseline; }
.num { font-weight: 600; font-size: 17px; min-width: 32px; height: 32px; border-radius: 50%; display: inline-grid; place-items: center; background: var(--papel2); align-self: center; }
.cab-lam h3 { margin: 0; font-size: 21px; line-height: 1.25; font-weight: 600; letter-spacing: -0.005em; }
.cab-lam .min { font-size: 15px; color: var(--gris); white-space: nowrap; font-variant-numeric: tabular-nums; }
.idea { margin: 10px 0 0; color: var(--gris); font-size: 17px; }
.paso { display: grid; grid-template-columns: 220px 1fr; gap: 18px; margin-top: 14px; align-items: start; }
.mini { width: 100%; height: auto; border-radius: 10px; display: block; box-shadow: 0 0 0 1px var(--linea); background: var(--papel); }
.pulsa { margin: 0 0 4px; font-size: 15px; font-weight: 600; color: var(--gris); text-transform: none; }
.ancla { margin: 0; font-weight: 500; }
.claves { margin: 8px 0 0; padding: 0; list-style: none; display: flex; flex-wrap: wrap; gap: 6px; counter-reset: c; }
.claves li { counter-increment: c; font-size: 16px; line-height: 1.3; padding: 6px 10px; border-radius: 10px; background: var(--papel); }
.claves li::before { content: counter(c) " "; font-weight: 600; color: var(--gris2); }
.texto { margin: 0; white-space: pre-line; } /* un guion cambiado puede traer párrafos */
.fija { margin: 10px 0 0; padding: 8px 12px; border-left: 3px solid var(--tinta); border-radius: 0 12px 12px 0; background: var(--papel); font-weight: 500; }
.fija span { display: block; font-size: 13px; font-weight: 600; color: var(--gris); }
.nota-g { margin: 8px 0 0; font-size: 15px; color: var(--gris); }
.corto { margin: 14px 0 0; padding: 10px 14px; border-radius: 14px; background: linear-gradient(160deg, #FFF6D6 0%, #FFEDB8 100%); font-size: 16px; }
.corto span { color: var(--gris); }
.preguntas dt { font-weight: 600; margin-top: 12px; }
.preguntas dd { margin: 4px 0 0; }
.preguntas dd span { display: block; font-size: 15px; color: var(--gris); }
.texto b { font-weight: 600; }
.paso.editado .texto::before { content: "Cambiado en la presentación · "; font-weight: 600; color: var(--rosa-o); }
.acciones { display: flex; justify-content: space-between; align-items: center; gap: 12px; margin-top: 14px; padding-top: 12px; border-top: 1px solid var(--linea); }
.ver { font: inherit; font-size: 16px; font-weight: 500; border: 0; border-radius: 12px; padding: 9px 14px; background: var(--papel2); color: var(--tinta); cursor: pointer; }
.ver:active { transform: scale(0.97); }
.sabida { font-size: 16px; color: var(--gris); display: inline-flex; gap: 8px; align-items: center; cursor: pointer; user-select: none; }
.sabida input { width: 20px; height: 20px; accent-color: #4E9A2E; margin: 0; }
.lam.ok { box-shadow: var(--sombra), inset 0 0 0 2px rgba(78,154,46,.35); }
.lam.fija-lam .cab-lam h3::after { content: "Frase fija"; margin-left: 10px; font-size: 13px; font-weight: 600; padding: 3px 8px; border-radius: 8px; background: var(--papel2); vertical-align: 3px; }
.lam.literal .cab-lam h3::after { content: "Tal cual"; margin-left: 10px; font-size: 13px; font-weight: 600; padding: 3px 8px; border-radius: 8px; background: #FCD2E5; vertical-align: 3px; }
/* Texto completo: todo a la vista */
body.m-texto .ancla, body.m-texto .claves, body.m-texto .ver { display: none; }
/* Claves: la primera frase y las claves; el texto se abre */
body.m-claves .texto { display: none; }
body.m-claves .abierta .texto { display: block; margin-top: 10px; color: var(--gris); }
/* Solo láminas: la imagen; primero se abren las claves y después el texto */
body.m-lamina .ancla, body.m-lamina .claves, body.m-lamina .texto, body.m-lamina .idea, body.m-lamina .pulsa, body.m-lamina .fija, body.m-lamina .nota-g, body.m-lamina .corto { display: none; }
body.m-lamina .abierta .fija, body.m-lamina .abierta .nota-g { display: block; }
body.m-lamina .abierta .ancla, body.m-lamina .abierta .claves, body.m-lamina .abierta .pulsa { display: block; }
body.m-lamina .abierta .claves { display: flex; }
body.m-lamina .abierta2 .texto { display: block; margin-top: 10px; color: var(--gris); }
body.m-lamina .paso { grid-template-columns: 1fr; }
body.m-lamina .mini { max-width: 560px; }
.solo-imprimir { display: none; }
@media (max-width: 640px) {
  body { font-size: 17px; }
  h1 { font-size: 32px; }
  h2 { font-size: 23px; margin-top: 36px; }
  .paso { grid-template-columns: 1fr; gap: 10px; }
  .mini { max-width: 100%; }
  .lam { padding: 16px 14px 12px; border-radius: 20px; }
  .cab-lam h3 { font-size: 19px; }
  .control b { font-size: 20px; }
  .seg button { font-size: 15px; padding: 9px 4px; }
}
@media (prefers-reduced-motion: reduce) { * { transition: none !important; } }
/* Impresión: el plan, los puntos de control, lo de memoria, el esqueleto y el texto completo con su lámina */
@page { size: A4; margin: 14mm 14mm 16mm; }
@media print {
  html, body { background: #fff; }
  body { font-size: 11pt; line-height: 1.45; }
  main { width: 100%; padding: 0; }
  .modos, .acciones, .volver, .no-imprimir { display: none !important; }
  .solo-imprimir { display: block; }
  details.caja { display: block; }
  details.caja summary::after { content: ""; }
  .caja, .lam { box-shadow: none; border: 1px solid #DDD6CC; border-radius: 10px; padding: 10px 12px; break-inside: avoid; }
  h1 { font-size: 22pt; } h2 { font-size: 15pt; margin-top: 14pt; break-after: avoid; }
  .parte.primera { break-before: page; }
  .fuentes h3 { break-after: avoid; }
  .preg { break-before: page; }
  .corto { background: #FFF6D6; }
  .paso { grid-template-columns: 62mm 1fr; gap: 5mm; break-inside: avoid; margin-top: 3mm; }
  .ancla, .claves, .ver { display: none !important; }
  .texto { display: block !important; }
  .cab-lam h3 { font-size: 12.5pt; }
  .esqueleto li { break-inside: avoid; }
}
.esqueleto { columns: 2; column-gap: 8mm; font-size: 10pt; line-height: 1.35; padding-left: 0; list-style: none; }
.esqueleto li { margin-bottom: 6pt; }
.esqueleto .min { color: #5E5954; font-weight: 400; }
</style>
</head>
<body class="m-texto">
<main>
  <a class="volver" href="./"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m15 18-6-6 6-6"/></svg>Inicio</a>
  <h1>Guion para ensayar</h1>
  <p class="sub">${D.laminas.length} láminas · ${D.palabras} palabras · unos ${dur(D.total)} a 2,7 palabras por segundo<span class="no-imprimir"> · <a href="guion-para-ensayar.pdf">PDF para imprimir</a></span></p>
  <div class="modos no-imprimir">
    <div class="seg" role="group" aria-label="Cómo ver el guion">
      <button type="button" data-m="texto" aria-pressed="true">Texto</button>
      <button type="button" data-m="claves" aria-pressed="false">Claves</button>
      <button type="button" data-m="lamina" aria-pressed="false">Solo lámina</button>
    </div>
    <div class="avance"><span id="avance-txt">0 de ${D.laminas.length} láminas sin mirar</span><a href="#" id="borrar" style="color:inherit">Empezar de nuevo</a></div>
    <div class="barra" aria-hidden="true"><i id="avance-barra"></i></div>
  </div>
  ${G.metodo || ""}
  <section class="caja">
    <h3>Puntos de control</h3>
    <div class="control">${(G.control || []).map((x) => `<div><b>${esc(x[1])}</b><span>${esc(x[0])}</span></div>`).join("")}</div>
    ${G.aprieta ? `<p>${G.aprieta}</p>` : ""}
  </section>
  ${G.literal ? `<section class="caja"><h3>Tal cual</h3>${G.literal}</section>` : ""}
  <details class="caja"><summary>Esqueleto: una idea por lámina</summary><ol class="esqueleto">${esqueleto}</ol></details>
  ${partes.map((p, k) => `<section class="parte${k ? "" : " primera"}"><h2>${esc(p.cab)}<span class="min">desde ${mm(p.inicio)}</span></h2>${p.laminas.map(tarjeta).join("")}</section>`).join("")}
  ${G.preguntas ? `<section class="caja preg"><h3>Si preguntan por lo que se ve</h3>${G.preguntas}</section>` : ""}
  ${G.fuentes ? `<section class="caja fuentes"><h3>Fuentes del método</h3>${G.fuentes}</section>` : ""}
</main>
<script>
(() => {
  const CLAVE = "relevo-guion-ensayo";
  let est = {}; try { est = JSON.parse(localStorage.getItem(CLAVE)) || {}; } catch (e) {}
  const guardar = () => { try { localStorage.setItem(CLAVE, JSON.stringify(est)); } catch (e) {} };
  const botones = [...document.querySelectorAll(".seg button")];
  function modo(m) {
    document.body.className = "m-" + m;
    botones.forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.m === m)));
    document.querySelectorAll(".lam").forEach((l) => { l.classList.remove("abierta", "abierta2"); const b = l.querySelector(".ver"); b.textContent = m === "lamina" ? "Ver las claves" : "Ver el texto"; b.setAttribute("aria-expanded", "false"); });
    est.modo = m; guardar();
  }
  botones.forEach((b) => b.addEventListener("click", () => modo(b.dataset.m)));
  document.querySelectorAll(".lam .ver").forEach((b) => b.addEventListener("click", () => {
    const l = b.closest(".lam"), m = est.modo || "texto";
    if (m === "lamina" && !l.classList.contains("abierta")) { l.classList.add("abierta"); b.textContent = "Ver el texto"; }
    else if (m === "lamina" && !l.classList.contains("abierta2")) { l.classList.add("abierta2"); b.textContent = "Ocultar"; b.setAttribute("aria-expanded", "true"); }
    else if (m === "claves" && !l.classList.contains("abierta")) { l.classList.add("abierta"); b.textContent = "Ocultar"; b.setAttribute("aria-expanded", "true"); }
    else { l.classList.remove("abierta", "abierta2"); b.textContent = m === "lamina" ? "Ver las claves" : "Ver el texto"; b.setAttribute("aria-expanded", "false"); }
  }));
  const total = document.querySelectorAll(".lam").length;
  function avance() {
    const n = Object.values(est.sabidas || {}).filter(Boolean).length;
    document.getElementById("avance-txt").textContent = n + " de " + total + " láminas sin mirar";
    document.getElementById("avance-barra").style.width = (100 * n / total) + "%";
  }
  document.querySelectorAll(".sabida input").forEach((c) => {
    c.checked = !!(est.sabidas || {})[c.dataset.k]; c.closest(".lam").classList.toggle("ok", c.checked);
    c.addEventListener("change", () => { est.sabidas = est.sabidas || {}; est.sabidas[c.dataset.k] = c.checked; c.closest(".lam").classList.toggle("ok", c.checked); guardar(); avance(); });
  });
  document.getElementById("borrar").addEventListener("click", (e) => { e.preventDefault(); est.sabidas = {}; document.querySelectorAll(".sabida input").forEach((c) => { c.checked = false; c.closest(".lam").classList.remove("ok"); }); guardar(); avance(); });
  const imprimir = new URLSearchParams(location.search).has("imprimir");
  if (imprimir) { document.querySelectorAll("details").forEach((d) => (d.open = true)); modo("texto"); }
  else modo(est.modo || "texto");
  avance();

  /* El guion cambiado en el editor, el presentador o el teleprompter (11-12-2026). Se lee de este navegador y de la nube,
     de la misma forma que la presentación, y reemplaza el texto de esa parte. Las claves que sigan en el texto quedan en
     negrita. Solo lee: nunca guarda. Al imprimir sale el guion del archivo, el mismo del PDF. */
  if (imprimir) return;
  const LS = "relevo-presentacion-cambios", NUBE = { url: "https://vogqmiuhlgcajhhzvrws.supabase.co", publica: "sb_publishable_KOupW-UYx-x0xwxRFABlqw_UfuQyl2m", clave: "MAXIMO" };
  const esc = (s) => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  const primera = (t) => { const m = /^.*?[.?!](?=\\s|$)/.exec(t); return m ? m[0] : t; };
  function marcar(texto, claves) {
    let html = esc(texto);
    for (const c of claves) {
      const pura = esc(c.replace(/^[^:]*: /, "")), i = html.toLowerCase().indexOf(pura.toLowerCase());
      if (i >= 0 && !/<b>[^<]*$/.test(html.slice(0, i))) html = html.slice(0, i) + "<b>" + html.slice(i, i + pura.length) + "</b>" + html.slice(i + pura.length);
    }
    return html;
  }
  const pasos = [...document.querySelectorAll(".paso[data-llave]")].map((p) => {
    const t = p.querySelector(".texto"), a = p.querySelector(".ancla");
    return { p, t, a, html: t.innerHTML, plano: t.textContent, ancla: a ? a.textContent : "", claves: [...p.querySelectorAll(".claves li")].map((li) => li.textContent) };
  });
  const notas = (o) => { const n = o && typeof o === "object" && o.n && typeof o.n === "object" ? o.n : {}, r = {}; for (const [k, v] of Object.entries(n)) if (v && typeof v.t === "number" && (v.h === null || (typeof v.h === "string" && v.h.length <= 6000))) r[k] = v; return r; };
  const unir = (a, b) => { const r = { ...a }; for (const [k, v] of Object.entries(b)) if (!r[k] || v.t > r[k].t) r[k] = v; return r; };
  const deAqui = () => { try { return notas(JSON.parse(localStorage.getItem(LS) || "{}")); } catch (e) { return {}; } };
  let nube = {}, firma = "";
  function aplicar() {
    const n = unir(deAqui(), nube), f = JSON.stringify(n); if (f === firma) return; firma = f;
    pasos.forEach((x) => {
      const c = n[x.p.dataset.llave], nuevo = c && typeof c.h === "string" ? c.h : null;
      x.p.classList.toggle("editado", !!nuevo);
      x.t.innerHTML = nuevo ? marcar(nuevo, x.claves) : x.html;
      if (x.a) x.a.textContent = nuevo && primera(nuevo) !== primera(x.plano) ? primera(nuevo) : x.ancla;
    });
  }
  const traer = () => fetch(NUBE.url + "/rest/v1/rpc/presentacion_leer", { method: "POST", headers: { "Content-Type": "application/json", apikey: NUBE.publica }, body: JSON.stringify({ clave: NUBE.clave }) })
    .then((r) => (r.ok ? r.json() : null)).then((r) => { if (r) { nube = notas(r.datos); aplicar(); } }).catch(() => {});
  aplicar(); traer();
  addEventListener("storage", (e) => { if (e.key === LS) aplicar(); });
  addEventListener("visibilitychange", () => { if (document.visibilityState === "visible") traer(); });
  setInterval(() => { if (document.visibilityState === "visible") traer(); }, 60000);
})();
</script>
</body>
</html>
`;
fs.writeFileSync(fSalida, html);
console.log("guion.html:", html.length, "bytes");
