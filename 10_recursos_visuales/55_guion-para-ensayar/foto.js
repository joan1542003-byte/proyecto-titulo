// Fotos de láminas completas (quietas). Uso: node foto.js URL carpeta escala id[.estado]…
const { spawn } = require("child_process"); const fs = require("fs");
const [url, dir, escala] = process.argv.slice(2, 5), ids = process.argv.slice(5), puerto = 9337;
const perfil = require("path").join(require("os").tmpdir(), "relevo-foto-" + Date.now());
const ch = spawn("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", ["--headless=new", "--remote-debugging-port=" + puerto, "--user-data-dir=" + perfil, "--no-first-run", "--host-resolver-rules=MAP * ~NOTFOUND, EXCLUDE localhost", "about:blank"], { stdio: "ignore" });
const espera = (ms) => new Promise((r) => setTimeout(r, ms));
(async () => {
  fs.mkdirSync(dir, { recursive: true });
  let tabs; for (let k = 0; k < 40; k++) { try { tabs = await (await fetch(`http://127.0.0.1:${puerto}/json`)).json(); break; } catch (e) { await espera(250); } }
  const ws = new WebSocket(tabs.find((t) => t.type === "page").webSocketDebuggerUrl); let id = 0; const pend = new Map();
  ws.onmessage = (m) => { const d = JSON.parse(m.data); if (d.id && pend.has(d.id)) { pend.get(d.id)(d); pend.delete(d.id); } };
  await new Promise((r) => (ws.onopen = r));
  const cmd = (method, params = {}) => new Promise((r) => { const i = ++id; pend.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
  await cmd("Emulation.setDeviceMetricsOverride", { width: 1920, height: 1080, deviceScaleFactor: 1, mobile: false });
  await cmd("Page.navigate", { url }); await espera(3500);
  for (const x of ids) {
    const [idl, est] = x.split(".");
    await cmd("Runtime.evaluate", { expression: `(() => { const n = lams.findIndex((l) => l.id === "${idl}"); ir(n, ${+est || 0}, "atras"); })()` });
    await espera(1200);
    const s = await cmd("Page.captureScreenshot", { format: "png", clip: { x: 0, y: 0, width: 1920, height: 1080, scale: +escala } });
    fs.writeFileSync(`${dir}/${x}.png`, Buffer.from(s.result.data, "base64"));
  }
  ws.close(); ch.kill(); await espera(400); try { fs.rmSync(perfil, { recursive: true, force: true }); } catch (e) {}
  process.exit(0);
})();
