// FitDecoded 3D objects (Three.js, rendered headless with transparent background).
// Usage: node make_3d.mjs obj.json OUTDIR      -> OUTDIR/f_0000.png ... (RGBA, size x size, 30 fps)
// obj.json: {"obj": "dumbbell", "dur": 3.0, "size": 480, "motion": "fly", "text": "MYTH", "color": "#C5F536"}
//   obj    : dumbbell | kettlebell | plate | shaker | roti | bowl | apple | egg | text
//   motion : fly (pops in with overshoot, then spins) | spin (turntable + bob) | orbit (slow tilt + spin)
//   text   : for obj "text" (extruded, max ~8 chars); color: accent colour (default brand lime)
// Needs: npm i three@0.170.0 (in engine/node_modules via engine/setup3d.sh), Chrome + Playwright.
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const PW = fs.existsSync('/opt/npm-tools/node_modules/playwright/index.mjs')
  ? '/opt/npm-tools/node_modules/playwright/index.mjs' : 'playwright';
const { chromium } = await import(PW);

const spec = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const out = process.argv[3];
fs.mkdirSync(out, { recursive: true });
const FPS = 30, N = Math.round((spec.dur || 3) * FPS), S = spec.size || 480;

const page_js = `
import * as THREE from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { FontLoader } from 'three/addons/loaders/FontLoader.js';
import { TextGeometry } from 'three/addons/geometries/TextGeometry.js';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
const spec = window.SPEC, S = spec.size || 480;
const r = new THREE.WebGLRenderer({ antialias: true, alpha: true, preserveDrawingBuffer: true });
r.setSize(S, S); r.setClearColor(0x000000, 0);
r.toneMapping = THREE.NeutralToneMapping; r.toneMappingExposure = 0.85; r.outputColorSpace = THREE.SRGBColorSpace;
document.body.appendChild(r.domElement);
const scene = new THREE.Scene();
const pm = new THREE.PMREMGenerator(r);
scene.environment = pm.fromScene(new RoomEnvironment(), 0.04).texture;
const cam = new THREE.PerspectiveCamera(32, 1, 0.1, 100); cam.position.set(0, 0.35, 6.2); cam.lookAt(0, 0, 0);
const key = new THREE.DirectionalLight(0xffffff, 2.2); key.position.set(3, 4, 5); scene.add(key);
const rim = new THREE.DirectionalLight(new THREE.Color(spec.color || '#C5F536'), 3.5); rim.position.set(-4, 2, -3); scene.add(rim);
const lime = new THREE.Color(spec.color || '#C5F536');
const M = (c, m = 0.2, ro = 0.35, o = {}) => new THREE.MeshPhysicalMaterial({ color: c, metalness: m, roughness: ro, clearcoat: 0.6, ...o });
const chrome = M(0xd9dde3, 1.0, 0.18), black = M(0x16181c, 0.4, 0.45), accent = M(lime, 0.1, 0.3, { emissive: lime, emissiveIntensity: 0.18 });
const g = new THREE.Group();
const cyl = (rt, rb, h, mat, seg = 64) => new THREE.Mesh(new THREE.CylinderGeometry(rt, rb, h, seg), mat);
function canvasTex(draw, w = 512) { const c = document.createElement('canvas'); c.width = c.height = w; draw(c.getContext('2d'), w); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; }
const o = spec.obj;
if (o === 'dumbbell') {
  const bar = cyl(0.09, 0.09, 2.6, chrome); bar.rotation.z = Math.PI / 2; g.add(bar);
  for (const s of [-1, 1]) for (const [x, rad, w, mat] of [[0.75, 0.62, 0.22, black], [0.98, 0.54, 0.22, black], [0.62, 0.66, 0.05, accent]]) {
    const p = cyl(rad, rad, w, mat); p.rotation.z = Math.PI / 2; p.position.x = s * x; g.add(p); }
  const grip = cyl(0.12, 0.12, 0.9, M(0x2a2d33, 0.6, 0.6)); grip.rotation.z = Math.PI / 2; g.add(grip);
  g.rotation.set(0.35, 0, 0.25);
} else if (o === 'kettlebell') {
  const body = new THREE.Mesh(new THREE.SphereGeometry(0.95, 64, 48), black); body.scale.y = 0.92; g.add(body);
  const h = new THREE.Mesh(new THREE.TorusGeometry(0.55, 0.13, 24, 64, Math.PI * 1.25), accent);
  h.rotation.z = -Math.PI * 0.125; h.position.y = 0.95; g.add(h);
  const base = cyl(0.55, 0.6, 0.12, black); base.position.y = -0.85; g.add(base);
} else if (o === 'plate') {
  const p = cyl(1.3, 1.3, 0.28, black, 96); p.rotation.x = Math.PI / 2; g.add(p);
  const rimR = new THREE.Mesh(new THREE.TorusGeometry(1.22, 0.09, 24, 96), accent); g.add(rimR);
  const hub = cyl(0.3, 0.3, 0.34, chrome); hub.rotation.x = Math.PI / 2; g.add(hub);
  const hole = cyl(0.13, 0.13, 0.36, M(0x050505, 0, 1)); hole.rotation.x = Math.PI / 2; g.add(hole);
} else if (o === 'shaker') {
  const body = cyl(0.62, 0.52, 1.9, M(0x1b1d22, 0.2, 0.25, { transmission: 0.0 })); g.add(body);
  const band = cyl(0.63, 0.6, 0.35, accent); band.position.y = 0.2; g.add(band);
  const lid = cyl(0.66, 0.66, 0.38, black); lid.position.y = 1.12; g.add(lid);
  const cap = cyl(0.22, 0.22, 0.22, accent); cap.position.set(0.25, 1.4, 0); g.add(cap);
  g.rotation.z = 0.12;
} else if (o === 'roti') {
  const tex = canvasTex((x, w) => { x.fillStyle = '#d9a25b'; x.fillRect(0, 0, w, w);
    for (let i = 0; i < 260; i++) { const a = Math.random() * 6.28, d = Math.random() * w * 0.45;
      x.fillStyle = 'rgba(' + (90 + Math.random() * 50 | 0) + ',50,20,' + (0.25 + Math.random() * 0.5) + ')';
      x.beginPath(); x.ellipse(w / 2 + Math.cos(a) * d, w / 2 + Math.sin(a) * d, 4 + Math.random() * 14, 3 + Math.random() * 9, a, 0, 6.28); x.fill(); } });
  for (let i = 0; i < 3; i++) { const d = cyl(1.25, 1.25, 0.06, M(0xffffff, 0, 0.8, { map: tex, clearcoat: 0 }), 96);
    d.position.y = i * 0.09 - 0.09; d.rotation.y = i; g.add(d); }
  g.rotation.x = 0.55;
} else if (o === 'bowl') {
  const pts = []; for (let i = 0; i <= 20; i++) { const t = i / 20; pts.push(new THREE.Vector2(0.35 + Math.sin(t * Math.PI / 2) * 0.95, -0.55 + t * 0.95)); }
  const bowl = new THREE.Mesh(new THREE.LatheGeometry(pts, 96), M(0xc9cdd3, 1.0, 0.22, { side: THREE.DoubleSide })); g.add(bowl);
  const dal = cyl(1.22, 1.22, 0.05, M(0xf0a020, 0, 0.4, { clearcoat: 0.2 })); dal.position.y = 0.28; g.add(dal);
  for (let i = 0; i < 6; i++) { const l = new THREE.Mesh(new THREE.SphereGeometry(0.07, 12, 8), M(0x3f8f2f, 0, 0.6));
    l.position.set(Math.cos(i) * 0.6, 0.32, Math.sin(i * 1.7) * 0.6); l.scale.y = 0.3; g.add(l); }
  g.rotation.x = 0.5;
} else if (o === 'apple') {
  const a = new THREE.Mesh(new THREE.SphereGeometry(1, 64, 48), M(0xd8262e, 0, 0.3)); a.scale.set(1, 0.92, 1); g.add(a);
  const st = cyl(0.04, 0.06, 0.45, M(0x5a3a1a, 0, 0.8)); st.position.y = 1.05; st.rotation.z = 0.2; g.add(st);
  const lf = new THREE.Mesh(new THREE.SphereGeometry(0.28, 24, 12), accent); lf.scale.set(1, 0.15, 0.5); lf.position.set(0.28, 1.12, 0); lf.rotation.z = -0.5; g.add(lf);
} else if (o === 'egg') {
  const e = new THREE.Mesh(new THREE.SphereGeometry(0.8, 64, 48), M(0xf4ead8, 0, 0.45)); e.scale.set(1, 1.3, 1); g.add(e);
}
async function build() {
  if (o === 'text') {
    const f = new FontLoader().parse(await (await fetch('/three/examples/fonts/helvetiker_bold.typeface.json')).json());
    const geo = new TextGeometry(spec.text || 'FIT', { font: f, size: 0.9, depth: 0.32, curveSegments: 10, bevelEnabled: true, bevelThickness: 0.05, bevelSize: 0.035, bevelSegments: 4 });
    geo.computeBoundingBox(); const b = geo.boundingBox; geo.translate(-(b.max.x + b.min.x) / 2, -(b.max.y + b.min.y) / 2, -0.16);
    const mesh = new THREE.Mesh(geo, [accent, black]); const w = b.max.x - b.min.x; mesh.scale.setScalar(Math.min(1, 3.4 / w)); g.add(mesh);
  }
  // fit object into view
  const box = new THREE.Box3().setFromObject(g); const sz = box.getSize(new THREE.Vector3()).length();
  const ctr = box.getCenter(new THREE.Vector3()); const wrap = new THREE.Group(); g.position.sub(ctr); wrap.add(g);
  wrap.scale.setScalar((o === "text" ? 3.4 : (o === "roti" || o === "bowl") ? 5.2 : 4.4) / sz); scene.add(wrap); return wrap;
}
const wrap = await build();
const back = (t) => { const c1 = 1.70158, c3 = c1 + 1; return 1 + c3 * Math.pow(t - 1, 3) + c1 * Math.pow(t - 1, 2); };
window.frameAt = (t) => {
  const m = spec.motion || 'fly';
  let s = 1, ry = t * 1.6, rx = 0, y = Math.sin(t * 2.4) * 0.08;
  if (m === 'fly') { const k = Math.min(1, t / 0.55); s = back(k); ry = (1 - k) * -2.2 + t * 1.3; }
  if (m === 'orbit') { rx = Math.sin(t * 1.1) * 0.35; ry = t * 0.9; }
  if (o === 'text') { ry = Math.sin(t * 1.8) * 0.45 + (m === 'fly' ? (1 - Math.min(1, t / 0.55)) * -3 : 0); }
  wrap.scale.setScalar(wrap.userData.base * Math.max(0.001, s)); wrap.rotation.set(rx, ry, 0); wrap.position.y = y;
  r.render(scene, cam); return r.domElement.toDataURL('image/png');
};
wrap.userData.base = wrap.scale.x;
document.title = 'ready';
`;

const html = `<!doctype html><html><head><style>html,body{margin:0;background:transparent}</style>
<script type="importmap">{"imports":{"three":"/three/build/three.module.js","three/addons/":"/three/examples/jsm/"}}</script>
</head><body><script>window.SPEC=${JSON.stringify(spec)}</script><script type="module" src="/page.js"></script></body></html>`;

const threeDir = [path.join(HERE, 'node_modules/three'), '/tmp/three3d/node_modules/three'].find(d => fs.existsSync(d));
if (!threeDir) { console.error('three not installed: run sh engine/setup3d.sh'); process.exit(1); }
const browser = await chromium.launch({
  executablePath: fs.existsSync('/usr/bin/google-chrome') ? '/usr/bin/google-chrome' : undefined,
  args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
const page = await browser.newPage({ viewport: { width: S, height: S } });
page.on('pageerror', e => console.error('page error:', e.message));
await page.route('http://fd.local/**', async route => {
  const u = new URL(route.request().url()).pathname;
  if (u === '/') return route.fulfill({ body: html, contentType: 'text/html' });
  if (u === '/page.js') return route.fulfill({ body: page_js, contentType: 'text/javascript' });
  if (u.startsWith('/three/')) {
    const f = path.join(threeDir, u.slice(7));
    return route.fulfill({ body: fs.readFileSync(f), contentType: f.endsWith('.json') ? 'application/json' : 'text/javascript' });
  }
  route.fulfill({ status: 404, body: '' });
});
await page.goto('http://fd.local/');
await page.waitForFunction(() => document.title === 'ready', null, { timeout: 60000 });
for (let i = 0; i < N; i++) {
  const d = await page.evaluate(t => window.frameAt(t), i / FPS);
  fs.writeFileSync(path.join(out, `f_${String(i).padStart(4, '0')}.png`), Buffer.from(d.split(',')[1], 'base64'));
}
await browser.close();
console.log(`3d: ${spec.obj} ${N} frames -> ${out}`);
