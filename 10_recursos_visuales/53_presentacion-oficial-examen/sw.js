/* Presentación del examen: guarda el inicio, las láminas, el video en loop (su página), el guion, la página de conceptos, las letras,
   las imágenes y las grabaciones en el navegador, para que se pueda presentar aunque falle internet. Con internet trae siempre la versión
   más nueva de cada página. Los cambios de texto no pasan por aquí: viven en el navegador (localStorage) y en el
   servidor. El video en loop (46 MB) se guarda aparte y solo si se pide, con el botón de video.html; ese guardado no se
   borra al actualizar. */
const CACHE = "relevo-presentacion-2026-12-14-control-en-fondo";
const ARCHIVOS = [
  "./", "./index.html", "./laminas.html", "./video.html", "./guion.html", "./conceptos.html",
  "./fuentes/InstrumentSans-Regular.ttf", "./fuentes/InstrumentSans-Medium.ttf", "./fuentes/InstrumentSans-SemiBold.ttf", "./fuentes/InstrumentSans-Italic.ttf", "./fuentes/InstrumentSans-SemiBoldItalic.ttf",
  "./imagenes/faad-udp-escuela-de-diseno-negro.svg", "./imagenes/relevo-logo-horizontal.svg", "./imagenes/tag-en-un-mueble.jpg", "./imagenes/tag-en-un-escritorio.jpg",
  "./imagenes/relevo-home.png", "./imagenes/relevo-go.png", "./imagenes/relevo-planos.png", "./imagenes/relevo-piezas.png", "./imagenes/app-todo-listo.jpg",
  "./imagenes/app-preparar-inicio.jpg", "./imagenes/app-seguir-inicio.jpg", "./imagenes/app-oir-inicio.jpg", "./imagenes/app-decidir-inicio.jpg",
  "./imagenes/app-primera-vez-inicio.jpg", "./imagenes/app-actividades-inicio.jpg", "./imagenes/app-ayuda-inicio.jpg", "./imagenes/app-ajustes-inicio.jpg",
  "./videos/app-preparar.mp4", "./videos/app-seguir.mp4", "./videos/app-oir.mp4", "./videos/app-decidir.mp4",
  "./videos/app-primera-vez.mp4", "./videos/app-actividades.mp4", "./videos/app-ayuda.mp4", "./videos/app-ajustes.mp4"
];
self.addEventListener("install", (e) => {
  /* cache: "reload" va al servidor y no a la caché del navegador, que podría tener un archivo de hace minutos */
  e.waitUntil(caches.open(CACHE).then((c) => c.addAll(ARCHIVOS.map((u) => new Request(new URL(u, self.location.href).href, { cache: "reload" })))).then(() => self.skipWaiting()));
});
self.addEventListener("activate", (e) => {
  e.waitUntil(caches.keys()
    .then((ks) => Promise.all(ks.filter((k) => k.startsWith("relevo-presentacion-") && k !== CACHE).map((k) => caches.delete(k))))
    .then(() => self.clients.claim()));
});
/* Las grabaciones se piden por partes (Range). Si están guardadas (en cualquier guardado del sitio), se responde la parte
   pedida desde lo guardado. */
async function parte(req) {
  const guardado = await caches.match(req.url, { ignoreSearch: true });
  if (!guardado) return fetch(req);
  const datos = await guardado.arrayBuffer();
  const m = /bytes=(\d*)-(\d*)/.exec(req.headers.get("range") || "");
  const total = datos.byteLength;
  let ini = m && m[1] ? +m[1] : 0, fin = m && m[2] ? +m[2] : total - 1;
  if (m && !m[1] && m[2]) { ini = Math.max(0, total - +m[2]); fin = total - 1; }
  fin = Math.min(fin, total - 1);
  if (ini > fin) return new Response(null, { status: 416, headers: { "Content-Range": "bytes */" + total } });
  return new Response(datos.slice(ini, fin + 1), { status: 206, headers: {
    "Content-Type": guardado.headers.get("Content-Type") || "video/mp4", "Content-Range": "bytes " + ini + "-" + fin + "/" + total,
    "Content-Length": String(fin - ini + 1), "Accept-Ranges": "bytes" } });
}
/* Cada página se guarda con su nombre, sin lo que va después del "?": el mismo archivo sirve para la presentación, el
   control y el editor. */
function clavePagina(url) {
  const nombre = url.pathname.split("/").pop();
  return "./" + (nombre && nombre !== "index.html" ? nombre : "");
}
self.addEventListener("fetch", (e) => {
  const req = e.request;
  const url = new URL(req.url);
  if (req.method !== "GET" || url.origin !== location.origin) return;
  if (req.cache === "no-store") return; // "Guardar sin internet" del video: va directo a internet
  if (req.mode === "navigate") {
    /* Con internet, la versión más nueva. Si la red no contesta en 4 segundos (un wifi conectado que no anda), falla o
       el servidor responde con error, la copia guardada. Lo que llegue tarde de la red igual se guarda. */
    const clave = clavePagina(url);
    const red = fetch(req).then((r) => {
      if (!r.ok) return r;
      const copia = r.clone();
      return caches.open(CACHE).then((c) => c.put(clave, copia)).catch(() => {}).then(() => r);
    });
    e.waitUntil(red.catch(() => {}));
    e.respondWith((async () => {
      let r = null;
      try { r = await Promise.race([red, new Promise((listo) => setTimeout(() => listo(null), 4000))]); } catch (x) { r = null; }
      if (r && r.ok) return r;
      const guardada = (await caches.match(clave)) || (await caches.match("./"));
      if (guardada) return guardada;
      return r || red;
    })());
    return;
  }
  if (req.headers.get("range")) { e.respondWith(parte(req)); return; }
  e.respondWith(caches.match(req, { ignoreSearch: true }).then((r) => r || fetch(req).then((res) => {
    if (res.ok && res.status === 200 && !url.pathname.endsWith("/relevo-visuales-loop.mp4")) { const copia = res.clone(); caches.open(CACHE).then((c) => c.put(req, copia)); }
    return res;
  })));
});
