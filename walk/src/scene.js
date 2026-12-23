// The 3D walk: a flooded salt desert from dawn to night.
import * as THREE from 'three';
import { Reflector } from './reflector.js';
import DATA from './data.json';
import LET from './letters.json';

const C = h => new THREE.Color(h);
const lerp = (a, b, t) => a + (b - a) * t;
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const smooth = (a, b, x) => { const t = clamp((x - a) / (b - a)); return t * t * (3 - 2 * t); };
let seed = 7; const rnd = () => ((seed = (seed * 16807) % 2147483647) - 1) / 2147483646;

// ---------- time of day ----------
const DAY = [
  { t: 0,    zen: C('#4fa3c0'), mid: C('#a5dae2'), hor: C('#ffd9cf'), sun: C('#ffe6da'), si: 2.5, hi: 1.55, dir: [-.62, .42, .66], deep: C('#7fa9ad'), salt: C('#fbf3f0') },
  { t: .26,  zen: C('#3f9cc2'), mid: C('#9fdae6'), hor: C('#eef6f2'), sun: C('#fffaf0'), si: 2.7, hi: 1.75, dir: [-.55, .8, .25],  deep: C('#6fa9b0'), salt: C('#ffffff') },
  { t: .43,  zen: C('#4c86a4'), mid: C('#cfd0c4'), hor: C('#fbdcab'), sun: C('#ffdca6'), si: 2.5, hi: 1.5,  dir: [-.42, .34, -.85], deep: C('#6d8f95'), salt: C('#fff0d8') },
  { t: .55,  zen: C('#274a6b'), mid: C('#a4707c'), hor: C('#f79a6a'), sun: C('#ff9a62'), si: 1.6, hi: .85, dir: [-.2, .05, -1],  deep: C('#274552'), salt: C('#e0a08c') },
  { t: .74,  zen: C('#04202a'), mid: C('#0b3a44'), hor: C('#1d5a61'), sun: C('#a9d9de'), si: .55, hi: .5,  dir: [-.1, .4, -1],  deep: C('#031a20'), salt: C('#1b4a52') },
  { t: 1,    zen: C('#02131a'), mid: C('#062a33'), hor: C('#12454d'), sun: C('#bfe4e6'), si: .6,  hi: .42, dir: [0, .35, -1],   deep: C('#021318'), salt: C('#16424a') },
];
const env = { zen: C('#000'), mid: C('#000'), hor: C('#000'), sun: C('#000'), deep: C('#000'), salt: C('#000'), dir: new THREE.Vector3(), si: 1, hi: 1 };
function setEnv(t) {
  let i = 0; while (i < DAY.length - 2 && t > DAY[i + 1].t) i++;
  const a = DAY[i], b = DAY[i + 1], k = clamp((t - a.t) / (b.t - a.t));
  for (const c of ['zen', 'mid', 'hor', 'sun', 'deep', 'salt']) env[c].copy(a[c]).lerp(b[c], k);
  env.si = lerp(a.si, b.si, k); env.hi = lerp(a.hi, b.hi, k);
  env.dir.set(lerp(a.dir[0], b.dir[0], k), lerp(a.dir[1], b.dir[1], k), lerp(a.dir[2], b.dir[2], k)).normalize();
}

// ---------- one tiling texture: ripples (rg), salt cell edges (b), soft noise (a) ----------
function groundTexture() {
  const N = 512, d = new Uint8Array(N * N * 4), H = new Float32Array(N * N), G = new Float32Array(N * N);
  const waves = (n, lo, hi) => Array.from({ length: n }, () => { const a = rnd() * 6.283, f = lerp(lo, hi, rnd()); return [Math.round(Math.cos(a) * f), Math.round(Math.sin(a) * f), rnd() * 6.283]; });
  const W = waves(26, 5, 22), S = waves(9, 1, 3), S2 = waves(14, 4, 10), k = 6.283185 / N;
  for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) {
    let h = 0, g = 0; for (const w of W) h += Math.sin((x * w[0] + y * w[1]) * k + w[2]);
    for (const w of S) g += Math.sin((x * w[0] + y * w[1]) * k + w[2]); for (const w of S2) g += .45 * Math.sin((x * w[0] + y * w[1]) * k + w[2]);
    H[y * N + x] = h; G[y * N + x] = g;
  }
  const M = 11, P = Array.from({ length: M * M }, () => [.15 + .7 * rnd(), .15 + .7 * rnd()]);
  for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) {
    const i = y * N + x, u = x / N * M, v = y / N * M, cx = Math.floor(u), cy = Math.floor(v); let a = 9, b = 9;
    for (let j = -1; j < 2; j++) for (let l = -1; l < 2; l++) { const p = P[((cy + j + M) % M) * M + (cx + l + M) % M], q = Math.hypot(cx + l + p[0] - u, cy + j + p[1] - v); if (q < a) { b = a; a = q; } else if (q < b) b = q; }
    const hx = H[y * N + (x + 1) % N] - H[y * N + (x + N - 1) % N], hy = H[((y + 1) % N) * N + x] - H[((y + N - 1) % N) * N + x];
    d[i * 4] = clamp(128 + hx * 34, 0, 255); d[i * 4 + 1] = clamp(128 + hy * 34, 0, 255); d[i * 4 + 2] = clamp((b - a) * 255 * 1.6, 0, 255); d[i * 4 + 3] = clamp(128 + G[i] * 26, 0, 255);
  }
  const t = new THREE.DataTexture(d, N, N); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.magFilter = THREE.LinearFilter; t.minFilter = THREE.LinearMipmapLinearFilter; t.generateMipmaps = true; t.anisotropy = 8; t.needsUpdate = true; return t;
}

// ---------- shapes ----------
function poly(pts) { const s = new THREE.Shape(); pts.forEach((p, i) => i ? s.lineTo(...p) : s.moveTo(...p)); return s; }
function extrude(shape, depth, bevel = .09) { const g = new THREE.ExtrudeGeometry(shape, { depth, bevelEnabled: true, bevelSize: bevel, bevelThickness: bevel, bevelSegments: 2, curveSegments: 14 }); g.translate(0, 0, -depth / 2); return g; }
const gateShape = (inner, stem, h, b0, b1) => { const o = inner / 2 + stem, i = inner / 2; return poly([[-o, 0], [-i, 0], [-i, b0], [i, b0], [i, 0], [o, 0], [o, h], [i, h], [i, b1], [-i, b1], [-i, h], [-o, h]]); };
function glyph(ch, s) {
  const shapes = []; let cur;
  for (const [op, a] of LET.g[ch].c) {
    const p = a.map(q => [q[0] * s, q[1] * s]);
    if (op === 'moveTo') { cur = new THREE.Shape(); cur.moveTo(...p[0]); shapes.push(cur); }
    else if (op === 'lineTo') cur.lineTo(...p[0]);
    else if (op === 'curveTo') cur.bezierCurveTo(...p[0], ...p[1], ...p[2]);
    else if (op === 'qCurveTo') { for (let i = 0; i < p.length - 1; i++) { const c = p[i], n = i === p.length - 2 ? p[i + 1] : [(p[i][0] + p[i + 1][0]) / 2, (p[i][1] + p[i + 1][1]) / 2]; cur.quadraticCurveTo(...c, ...n); } }
  }
  return shapes;
}
const stoneMat = noise => {
  const m = new THREE.MeshStandardMaterial({ color: '#ffffff', roughness: .82, metalness: 0 });
  m.onBeforeCompile = s => {
    s.uniforms.uN = { value: noise };
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vWp;').replace('#include <begin_vertex>', `#include <begin_vertex>
      vec4 wp_ = vec4(position,1.);
      #ifdef USE_INSTANCING
      wp_ = instanceMatrix * wp_;
      #endif
      vWp = (modelMatrix * wp_).xyz;`);
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vWp; uniform sampler2D uN;').replace('#include <color_fragment>', `#include <color_fragment>
      float g_ = texture2D(uN, vWp.xy*.09 + vWp.z*.05).a*.6 + texture2D(uN, vWp.zy*.31 + vWp.x*.07).a*.4;
      diffuseColor.rgb *= .84 + .32*g_;
      diffuseColor.rgb *= mix(.52, 1., smoothstep(.0, 1.1, vWp.y + g_*.5));`);
  };
  return m;
};

// ---------- the five data pieces: every dot is a real record from the study ----------
const LIT = 1, DIM = 0;
function layouts() {
  const L = {};
  { const p = [], n = DATA.shop.length; for (let k = 0; k < 8; k++) for (let i = 0; i < n; i++) p.push([(i - (n - 1) / 2) * .094, 5.35 - k * .52, 0, DATA.shop[i] > k ? LIT : DIM]); L.shopmind = { p, s: .115, labels: [['Solved at least once: 108 of 115', -5.4, 5.95, 0, 'l'], ['Solved all eight times: 41 of 115', -5.4, 1.02, 0, 'l']] }; }
  { const p = [], names = ['Questions', 'Summaries', 'Descriptions'], labels = []; DATA.evalp.forEach(([n, k], j) => { const cx = (j - 1) * 3.75; for (let i = 0; i < n; i++) { const r = .054 * Math.sqrt(i + .5), a = i * 2.399963; p.push([cx + r * Math.cos(a), 3.5 + r * Math.sin(a), i < k ? .35 : 0, i < k ? LIT : DIM]); } labels.push([`${names[j]}\n${Math.round(100 * k / n)}%`, cx, 1.05, 0, 'c']); }); L.evalpilot = { p, s: .085, labels }; }
  { const [both, cheap, strong, none] = DATA.route, A = both + cheap, B = both + strong, u = .0165, ra = Math.sqrt(A * u / Math.PI) * 1, rb = Math.sqrt(B * u / Math.PI);
    const inter = d => { const a = Math.acos(clamp((d * d + ra * ra - rb * rb) / (2 * d * ra), -1, 1)), b = Math.acos(clamp((d * d + rb * rb - ra * ra) / (2 * d * rb), -1, 1)); return ra * ra * (a - Math.sin(2 * a) / 2) + rb * rb * (b - Math.sin(2 * b) / 2); };
    let lo = Math.abs(ra - rb) + .01, hi = ra + rb; for (let i = 0; i < 40; i++) { const m = (lo + hi) / 2; inter(m) > both * u ? lo = m : hi = m; }
    const xa = -lo / 2 - .1, xb = lo / 2 - .1, cy = 4.15, sc = 1.02, p = [], put = (n, test, box, lit) => { const pts = []; let tries = 0; while (pts.length < n) { let best, bd = -1; for (let c = 0; c < 9; c++) { let x, y; do { x = lerp(box[0], box[1], rnd()); y = lerp(box[2], box[3], rnd()); } while (!test(x, y) && ++tries < 1e6); let m = 9; for (const q of pts) { const e = (q[0] - x) ** 2 + (q[1] - y) ** 2; if (e < m) m = e; } if (m > bd) { bd = m; best = [x, y]; } } pts.push(best); } pts.forEach(q => p.push([q[0] * sc, cy + q[1] * sc, lit ? .3 : 0, lit])); };
    const iA = (x, y) => Math.hypot(x - xa, y) < ra - .03, iB = (x, y) => Math.hypot(x - xb, y) < rb - .03, box = [-rb - 1.2, rb + 1.2, -rb, rb];
    put(both, (x, y) => iA(x, y) && iB(x, y), box, DIM); put(cheap, (x, y) => iA(x, y) && !iB(x, y), box, DIM); put(strong, (x, y) => iB(x, y) && !iA(x, y), box, LIT);
    for (let i = 0; i < none; i++) p.push([(i - (none - 1) / 2) * .075, 1.02, 0, DIM]);
    L.modelrouter = { p, s: .084, labels: [['Cheap model\nright', xa * sc - 2.35, cy + ra * sc - .1, 0, 'c'], ['Only the expensive\nmodel right', xb * sc + 2.75, cy + rb * sc - .3, 0, 'c'], ['Both wrong', 0, .62, 0, 'c']] }; }
  { const p = [], labels = []; ['No protection', 'Fewer tools'].forEach((nm, j) => { const [k, n] = DATA.trust[j], hit = new Set(); while (hit.size < k) hit.add(Math.floor(rnd() * n)); const cx = j ? 2.95 : -2.95; for (let i = 0; i < n; i++) { const c = i % 27, r = Math.floor(i / 27), h = hit.has(i); p.push([cx + (c - 13) * .185, 1.5 + r * .185, h ? .5 + rnd() * 1.5 : 0, h ? LIT : DIM]); } labels.push([`${nm}\n${k} of ${n} worked`, cx, .85, 0, 'c']); }); L.trustlayer = { p, s: .13, labels }; }
  { const p = [], idx = DATA.retail.map((v, i) => i); for (let i = idx.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [idx[i], idx[j]] = [idx[j], idx[i]]; }
    const mx = Math.max(...DATA.retail); idx.forEach((id, i) => { const c = i % 100, r = Math.floor(i / 100), x = (c - 49.5) * .1, z = (r - 24.5) * -.2, y0 = 1.15 + (r / 50) * 1.5, h = DATA.retail[id] / mx * 6.2; const m = Math.max(1, Math.round(h / .085)); for (let j = 0; j < m; j++) p.push([x, y0 + j * .085, z, h > .35 ? LIT : DIM]); });
    L.retailops = { p, s: .085, labels: [['Each column is one store item. Height is lost sales.', 0, .62, 4.2, 'c']] }; }
  return L;
}
export const PIECES = ['shopmind', 'evalpilot', 'modelrouter', 'trustlayer', 'retailops'];
export const PIECE_Z = PIECES.map((_, i) => -142 - i * 34);

const dotMat = () => new THREE.ShaderMaterial({
  transparent: true, depthWrite: false, blending: THREE.NormalBlending,
  uniforms: { uP: { value: 0 }, uT: { value: 0 }, uPx: { value: 800 }, uA: { value: 1 }, uLit: { value: C('#ffbf47') }, uDim: { value: C('#3f98a0') } },
  vertexShader: `attribute vec3 aFrom; attribute float aLit, aSeed, aSize; uniform float uP,uT,uPx; varying float vL,vF; 
    void main(){ float k=clamp(uP*1.7-aSeed*.7,0.,1.); k=k*k*(3.-2.*k); vec3 p=mix(aFrom,position,k); p.y+=sin(k*3.1416)*(1.2+aSeed*2.2); p.x+=sin(uT*.6+aSeed*40.)*.012; p.y+=sin(uT*.9+aSeed*60.)*.015+(1.-k)*.02*sin(uT*2.+aSeed*30.);
    vec4 mv=modelViewMatrix*vec4(p,1.); gl_Position=projectionMatrix*mv; vL=aLit; vF=smoothstep(.6,3.,-mv.z)*mix(.5+.4*aLit,1.,k); float s=aSize*uPx/-mv.z; gl_PointSize=clamp(s*(1.+.9*aLit),1.2,64.); }`,
  fragmentShader: `uniform vec3 uLit,uDim; uniform float uA; varying float vL,vF; void main(){ float d=length(gl_PointCoord-.5)*2.; float r=mix(.92,.55,vL); float core=1.-smoothstep(r-.16,r,d); float halo=vL*pow(max(0.,1.-d),2.)*.55; vec3 c=mix(uDim,uLit,vL); c=mix(c,vec3(1.,.95,.8),vL*(1.-smoothstep(0.,.4,d))*.6); float a=max(core*mix(.8,1.,vL),halo)*vF*uA; if(a<.01)discard; gl_FragColor=vec4(c,a); #include <colorspace_fragment>
  }`.replace('; #include', ';\n#include') });
function dots(list, size, from) {
  const n = list.length, pos = new Float32Array(n * 3), fr = new Float32Array(n * 3), l = new Float32Array(n), s = new Float32Array(n), z = new Float32Array(n);
  list.forEach((q, i) => { pos.set(q.slice(0, 3), i * 3); fr.set(from(i, q), i * 3); l[i] = q[3]; s[i] = rnd(); z[i] = size * (q[4] || 1); });
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('aFrom', new THREE.BufferAttribute(fr, 3)); g.setAttribute('aLit', new THREE.BufferAttribute(l, 1)); g.setAttribute('aSeed', new THREE.BufferAttribute(s, 1)); g.setAttribute('aSize', new THREE.BufferAttribute(z, 1));
  const o = new THREE.Points(g, dotMat()); o.frustumCulled = false; return o;
}

export function createScene(canvas, { small }) {
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, powerPreference: 'high-performance' });
  renderer.toneMapping = THREE.NoToneMapping;
  const scene = new THREE.Scene(), camera = new THREE.PerspectiveCamera(42, 1, .1, 1400), noise = groundTexture();
  scene.fog = new THREE.Fog('#fff', 70, 460);
  const sun = new THREE.DirectionalLight('#fff', 2), hemi = new THREE.HemisphereLight('#fff', '#fff', 1); scene.add(sun, sun.target, hemi);

  // sky
  const skyU = { uZ: { value: env.zen }, uM: { value: env.mid }, uH: { value: env.hor }, uS: { value: env.sun }, uD: { value: env.dir }, uN: { value: noise }, uT: { value: 0 }, uNight: { value: 0 }, uDusk: { value: 0 }, uMoon: { value: new THREE.Vector3(0, .1, -1) } };
  const sky = new THREE.Mesh(new THREE.SphereGeometry(1000, 32, 20), new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, fog: false, uniforms: skyU,
    vertexShader: 'varying vec3 vD; void main(){ vD=position; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }',
    fragmentShader: `uniform vec3 uZ,uM,uH,uS,uD,uMoon; uniform sampler2D uN; uniform float uT,uNight,uDusk; varying vec3 vD;
      float h3(vec3 p){ p=fract(p*.3183+.1); p*=17.; return fract(p.x*p.y*p.z*(p.x+p.y+p.z)); }
      void main(){ vec3 d=normalize(vD); float h=max(d.y,0.); vec3 c=mix(uH,uM,smoothstep(0.,.2,h)); c=mix(c,uZ,smoothstep(.1,.7,h));
        vec2 q=d.xz/(h+.1); float n=texture2D(uN,q*vec2(.012,.03)+uT*.0006).a*.55+texture2D(uN,q*vec2(.03,.09)+uT*.001).a*.3+texture2D(uN,q*.16).a*.15;
        float cl=smoothstep(.53,.8,n)*smoothstep(.015,.16,h)*(1.-uNight*.85); c=mix(c,mix(mix(uH,vec3(1.),.7*(1.-uNight)),uS,uDusk*.75),cl*mix(.8,.5,uNight));
        float s=max(dot(d,uD),0.); float day=1.-uNight; c+=uS*(pow(s,10.)*.16+pow(s,90.)*.35)*day; c=mix(c,mix(uS,vec3(1.),.55),smoothstep(.99935,.9996,s)*day);
        vec3 m=normalize(uMoon); float a=dot(d,m); vec2 mp=(d-m*a).xy*30.; float cr=texture2D(uN,mp*.09+.3).a; c+=vec3(.55,.85,.85)*(pow(max(a,0.),160.)*.22+pow(max(a,0.),1400.)*.3)*uNight; c=mix(c,vec3(.98,.97,.9)*(.74+.34*cr),smoothstep(.9983,.99852,a)*uNight);
        vec3 g=d*150.; vec3 id=floor(g); float r=h3(id); float st=step(.991,r)*(1.-smoothstep(.0,.42,length(fract(g)-.5))); c+=vec3(.85,.95,1.)*st*(.45+.55*fract(r*913.))*uNight*smoothstep(.03,.25,h)*(1.-smoothstep(.997,.9982,a));
        gl_FragColor=vec4(c,1.);
        #include <colorspace_fragment>
      }` })); sky.renderOrder = -10; scene.add(sky);

  // water over salt
  const water = new Reflector(new THREE.PlaneGeometry(2400, 2400), { textureWidth: 1024, textureHeight: 512, multisample: small ? 0 : 4, clipBias: .002,
    shader: { name: 'SaltWater', uniforms: { color: { value: null }, tDiffuse: { value: null }, textureMatrix: { value: null }, uN: { value: null }, uT: { value: 0 }, uDeep: { value: C('#000') }, uSalt: { value: C('#000') }, uHor: { value: C('#000') }, uLamp: { value: new THREE.Vector3() }, uWake: { value: 1 } },
      vertexShader: 'uniform mat4 textureMatrix; varying vec4 vUv; varying vec3 vW; void main(){ vUv=textureMatrix*vec4(position,1.); vW=(modelMatrix*vec4(position,1.)).xyz; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }',
      fragmentShader: `uniform sampler2D tDiffuse,uN; uniform float uT,uWake; uniform vec3 uDeep,uSalt,uHor,uLamp; varying vec4 vUv; varying vec3 vW;
        void main(){ vec3 V=cameraPosition-vW; float D=length(V); V/=D; vec2 p=vW.xz;
          vec2 n=(texture2D(uN,p*.022+uT*vec2(.0045,.003)).rg-.5)+(texture2D(uN,p*.071-uT*vec2(.006,.008)).rg-.5)*.7;
          vec2 e=p-uLamp.xz; float r=length(e)+.001; n+=e/r*sin(r*6.-uT*5.)*exp(-r*.55)*.32*uWake;
          float near=clamp(14./D,.12,1.); vec2 uv=vUv.xy/vUv.w+n*vec2(.022,.05)*near; vec3 R=texture2D(tDiffuse,uv).rgb;
          float f=mix(.42,1.,pow(1.-clamp(V.y,0.,1.),4.)); vec4 g=texture2D(uN,p*.05); float edge=1.-smoothstep(.0,.03+.13*g.a*g.a,g.b); float patchy=smoothstep(.42,.68,texture2D(uN,p*.011).a+.12*g.a);
          vec3 c=mix(mix(uDeep,uSalt,.22+.3*g.a),R,f); float s=edge*(.32+.68*patchy)*(1.-smoothstep(10.,95.,D)); c=mix(c,uSalt*(.86+.2*g.a),s*.62*(1.-.5*f));
          c=mix(c,uHor,smoothstep(160.,900.,D)); gl_FragColor=vec4(c,1.);
          #include <colorspace_fragment>
        }` } });
  water.rotation.x = -Math.PI / 2; water.position.z = -150; scene.add(water); { const tx = water.getRenderTarget().texture; tx.wrapS = tx.wrapT = THREE.MirroredRepeatWrapping; } const wu = water.material.uniforms; wu.uN.value = noise; wu.uDeep.value = env.deep; wu.uSalt.value = env.salt; wu.uHor.value = env.hor;

  // the name: VISHESH, with the middle H as the way in
  const stone = stoneMat(noise), ink = stone.clone(); ink.onBeforeCompile = stone.onBeforeCompile; ink.color.set('#0b6361');
  const HT = 9.4, s = HT / LET.cap, gap = .85, name = new THREE.Group(); const GI = 5.7, GS = 2.15;
  const widths = 'VISHESH'.split('').map((c, i) => i === 3 ? GI + GS * 2 : (() => { const xs = LET.g[c].c.flatMap(q => q[1].map(a => a[0])); return { c, x0: Math.min(...xs) * s, w: (Math.max(...xs) - Math.min(...xs)) * s }; })());
  { const right = []; let x = (GI / 2 + GS) + gap; for (const i of [4, 5, 6]) { right.push([i, x]); x += widths[i].w + gap; } x = -(GI / 2 + GS) - gap; const left = []; for (const i of [2, 1, 0]) { x -= widths[i].w; left.push([i, x]); x -= gap; }
    for (const [i, px] of [...left, ...right]) for (const sh of glyph(widths[i].c, s)) { const m = new THREE.Mesh(extrude(sh, 2.3), ink); m.position.x = px - widths[i].x0; name.add(m); }
    name.add(new THREE.Mesh(extrude(gateShape(GI, GS, HT, 4.05, 6.05), 2.3), ink)); }
  scene.add(name);
  const nameHalf = Math.max(...widths.slice(4).reduce((a, w) => [a[0] + w.w + gap], [GI / 2 + GS + gap]), 24);

  // the hall: the same H, repeated
  const NF = 11, frames = new THREE.InstancedMesh(extrude(gateShape(6.6, 1.05, 9, 4.5, 5.45), 1.05, .06), stone, NF), M = new THREE.Matrix4(), teal = C('#0b6361'), pale = C('#e9efec');
  const frameZ = i => -10 - i * 7;
  for (let i = 0; i < NF; i++) { frames.setMatrixAt(i, M.makeTranslation(0, 0, frameZ(i))); frames.setColorAt(i, teal.clone().lerp(pale, smooth(0, 4, i))); }
  const endZ = PIECE_Z[4] - 78, last = new THREE.Mesh(frames.geometry, stone.clone()); last.material.onBeforeCompile = stone.onBeforeCompile; last.material.color.set('#0e4a4d'); last.scale.setScalar(1.9); last.position.z = endZ; scene.add(last); frames.frustumCulled = false; scene.add(frames);

  // hanging lamps in the hall and around the last gate
  const lampList = []; for (let i = 0; i < NF; i++) for (const x of [-2.9, 2.9]) lampList.push([x, 3.75, frameZ(i), LIT, 2.4]);
  const lamps = dots(lampList, .2, (i, q) => q.slice(0, 3)); lamps.material.uniforms.uP.value = 1; lamps.material.blending = THREE.AdditiveBlending; scene.add(lamps);

  // 2,300 lights on the water, one for each store
  const stores = []; while (stores.length < 2300) { const x = (rnd() * 2 - 1) * 120, z = -88 - rnd() * 330; if (Math.abs(x) < 8.5 + rnd() * 5) continue; stores.push([x, .13, z, LIT, .7 + rnd() * .7]); }
  const field = dots(stores, .17, (i, q) => [q[0], -.4, q[2]]); field.material.blending = THREE.AdditiveBlending; scene.add(field);

  // data pieces
  const L = layouts(), pieces = PIECES.map((k, i) => { const o = dots(L[k].p, L[k].s, () => { const a = rnd() * 6.283, r = 5 + rnd() * 24; return [Math.cos(a) * r, .1, Math.sin(a) * r * .6]; }); o.position.z = PIECE_Z[i]; o.isPiece = true; o.visible = false; scene.add(o); return o; });

  // the light that leads the way
  const guide = dots([[0, .42, 0, LIT, 1]], .55, () => [0, .42, 0]); guide.material.uniforms.uP.value = 1; guide.material.blending = THREE.AdditiveBlending; scene.add(guide);
  const bowl = new THREE.Mesh(new THREE.LatheGeometry([[0, .02], [.2, .04], [.34, .14], [.38, .24], [.33, .2], [.0, .12]].map(p => new THREE.Vector2(...p)), 28), new THREE.MeshStandardMaterial({ color: '#8c4a2f', roughness: .9, side: THREE.DoubleSide })); scene.add(bowl);

  // flamingos
  const NB = 26, bg = new THREE.BufferGeometry(); { const v = [], w = []; for (let b = 0; b < NB; b++) { const row = Math.ceil(b / 2) * (b % 2 ? 1 : -1), ox = row * 1.7 + rnd() * .5, oz = Math.abs(row) * 1.35 + rnd() * .6, oy = rnd() * .7, ph = rnd() * 6.28; const add = (x, y, z, f) => { v.push(ox + x, oy + y, oz + z); w.push(f, ph); };
      add(-.07, 0, -.9, 0); add(.07, 0, -.9, 0); add(0, 0, 1.1, 0);
      for (const q of [-1, 1]) { add(0, 0, -.25, 0); add(0, 0, .3, 0); add(q * 1.25, 0, .15, q); } } bg.setAttribute('position', new THREE.Float32BufferAttribute(v, 3)); bg.setAttribute('aW', new THREE.Float32BufferAttribute(w, 2)); }
  const birds = new THREE.Mesh(bg, new THREE.ShaderMaterial({ side: THREE.DoubleSide, transparent: true, uniforms: { uT: { value: 0 }, uA: { value: 1 } }, vertexShader: 'attribute vec2 aW; uniform float uT; varying float vW; void main(){ vec3 p=position; float f=sin(uT*5.2+aW.y); p.y+=abs(aW.x)*f*.62+f*-.06; vW=abs(aW.x); gl_Position=projectionMatrix*modelViewMatrix*vec4(p,1.); }', fragmentShader: 'uniform float uA; varying float vW; void main(){ gl_FragColor=vec4(mix(vec3(.93,.47,.52),vec3(.25,.08,.13),smoothstep(.72,.95,vW)),uA);\n#include <colorspace_fragment>\n}' })); birds.frustumCulled = false; birds.scale.setScalar(.8); scene.add(birds);

  // ---------- sizing ----------
  let W = 1, H = 1, q = small ? 1.3 : 1.6, portrait = false;
  function resize() {
    W = innerWidth; H = small ? Math.max(innerHeight, canvas.clientHeight || 0) : innerHeight; portrait = W / H < .85;
    const pr = Math.min(devicePixelRatio || 1, q); renderer.setPixelRatio(pr); renderer.setSize(W, H, false);
    water.getRenderTarget().setSize(Math.round(W * pr * (small ? .5 : .6)), Math.round(H * pr * (small ? .5 : .6)));
    camera.aspect = W / H; camera.fov = portrait ? 56 : 42; camera.updateProjectionMatrix();
  }
  resize();
  const heroZ = () => Math.max(portrait ? 40 : 47, (nameHalf * 2 + (portrait ? 3 : 7)) / (2 * Math.tan(camera.fov * Math.PI / 360) * camera.aspect));

  const v = new THREE.Vector3(); let slow = 0, frame = 0;
  function render(st, time, dt) {
    setEnv(st.t); const night = smooth(.57, .72, st.t), dusk = smooth(.38, .54, st.t) * (1 - night);
    camera.position.set(st.x + st.mx * .7, st.y - st.my * .3 + Math.sin(time * .5) * .02, st.z); camera.rotation.set(st.my * .012, -st.mx * .03, 0);
    camera.setViewOffset(W, H, Math.round(-st.sx * W), Math.round(-st.sy * H), W, H);
    sky.position.set(camera.position.x, 0, camera.position.z); skyU.uT.value = time; skyU.uNight.value = night; skyU.uDusk.value = dusk; skyU.uMoon.value.set(.02, lerp(-.1, H < 560 ? .012 : .064, smooth(.86, .985, st.t)), -1);
    scene.fog.color.copy(env.hor); sun.color.copy(env.sun); sun.intensity = env.si; sun.position.copy(camera.position).addScaledVector(env.dir, 60); sun.target.position.copy(camera.position); hemi.color.copy(env.mid).lerp(C('#fff'), .35 * (1 - night)); hemi.groundColor.copy(env.salt).multiplyScalar(.8); hemi.intensity = env.hi;
    wu.uT.value = time; const px = H * renderer.getPixelRatio() / (2 * Math.tan(camera.fov * Math.PI / 360));
    for (const o of [lamps, field, guide, ...pieces]) { o.material.uniforms.uT.value = time; o.material.uniforms.uPx.value = px * (portrait && o.isPiece ? .7 : 1); }
    const lit = smooth(.38, .52, st.t); lamps.material.uniforms.uA.value = lit; lamps.visible = lit > .01; last.visible = st.z < PIECE_Z[4] + 5; field.visible = lit > .01; field.material.uniforms.uA.value = lit * .95; field.material.uniforms.uP.value = lerp(.0, 1, smooth(.38, .5, st.t));
    // guide lamp keeps a few steps ahead
    const gz = st.z - (portrait ? 13 : 11), gx = Math.sin(st.z * .09) * 1.1; guide.position.set(gx, 0, gz); bowl.position.set(gx, .02 + Math.sin(time * 1.3) * .015, gz); wu.uLamp.value.set(gx, 0, gz); guide.material.uniforms.uA.value = .8 + .2 * Math.sin(time * 9) * Math.sin(time * 5.3); const gs = st.z > 12 ? 0 : 1; guide.visible = bowl.visible = !!gs && st.t < .985; wu.uWake.value = guide.visible ? 1 : 0;
    // data pieces gather as you arrive and scatter as you walk through
    pieces.forEach((o, i) => { const d = st.z - PIECE_Z[i], k = smooth(33, 20, d) * smooth(1, 7, d); o.visible = d < 46 && d > -6; o.material.uniforms.uP.value = st.still ? (k > .3 ? 1 : k) : k; o.scale.setScalar(portrait ? .6 : 1); o.position.y = portrait ? .7 : 0; });
    birds.visible = st.t < .5; if (birds.visible) { const a = time * .035 + .4; birds.position.set(-30 + ((time * 2.6) % 150) - 40, 17 + Math.sin(a * 3) * 1.2, -58 + st.z * .5); birds.rotation.y = -1.35; birds.material.uniforms.uT.value = time; birds.material.uniforms.uA.value = 1 - smooth(.36, .5, st.t); }
    renderer.render(scene, camera);
    // step quality down on slow machines
    if (dt > 0 && dt < .5 && ++frame > 30) { slow = slow * .95 + dt * .05; if (frame % 60 === 0 && slow > .03 && q > .7) { q = Math.max(.7, q * .8); slow = .02; resize(); } }
  }
  const project = p => { v.set(p[0], p[1], p[2]).project(camera); const d = camera.position.z - p[2]; return { x: (v.x + 1) / 2 * W, y: (1 - v.y) / 2 * H, d, on: d > 1 && Math.abs(v.x) < 1.3 }; };
  const pieceLabels = PIECES.map((k, i) => L[k].labels.map(([text, x, y, z, al]) => ({ text, al, at: () => { const c = portrait ? .6 : 1; return [x * c, y * c + (portrait ? .7 + (y > 5 ? .45 : -.2) : 0), z * c + PIECE_Z[i]]; } })));
  return { render, resize, project, heroZ, env, pieceLabels, isPortrait: () => portrait, fogHex: () => '#' + env.hor.getHexString(), midHex: () => '#' + env.mid.getHexString(), info: () => ({ q, slow, calls: renderer.info.render.calls }) };
}
