<script>
  // RAYE · Kapitel 1: Reise aus dem Dunkeln ins Licht (Scrollytelling, Three.js + GSAP ScrollTrigger).
  // Phase 1: Treppe, die Kamera steigt mit dem Scrollen Stufe fuer Stufe zur Tuer; Meilensteine meines Hoerens stehen links/rechts.
  // Phase 2: Die Tuer schwingt auf, Whiteout, der Titel erscheint im Licht.
  // Phase 3: Das Album schwebt im hellen Raum, Instrumente von Big Band und Orchester kreisen; die Kamera fliegt von Instrument zu Instrument.
  // Alles ist aus Three.js-Geometrie gebaut (nur das Cover-Foto cover-hope.jpg ist eine lokale Datei).
  import { onMount, onDestroy } from 'svelte';
  import * as THREE from 'three';
  import { RoomEnvironment } from 'three/examples/jsm/environments/RoomEnvironment.js';
  import { gsap } from 'gsap';
  import { ScrollTrigger } from 'gsap/ScrollTrigger';
  import { raye, fmt, monthLabel } from './data.js';
  let { months, rows } = $props();
  gsap.registerPlugin(ScrollTrigger);
  const B = import.meta.env?.BASE_URL ?? '/';

  // ---------- Daten fuer die Karten ------------------------------------------------------------------------------
  const FOUND = raye.monthly.find((x) => x.minutes >= 100)?.month ?? '2024-06';
  const before = Math.round(raye.monthly.filter((x) => x.month < FOUND).reduce((s, x) => s + x.minutes, 0));
  const foundTot = Math.round(raye.monthly.find((x) => x.month === FOUND)?.minutes ?? 0);
  const y25 = raye.yearly.find((y) => y.year === 2025);
  const winter = Math.round(['2025-12', '2026-01', '2026-02'].reduce((s, m) => s + (raye.monthly.find((x) => x.month === m)?.minutes ?? 0), 0));
  const hopeTot = Math.round(rows.reduce((s, r) => s + (r.hope || 0), 0));
  const peakShare = Math.round(raye.peak.sharePercent);
  const tr = (t) => raye.topTracks.find((x) => x.title.startsWith(t)) ?? { minutes: 0, plays: 0 };
  const STAIR = [
    { c: .07, side: 'l', tag: 'Before ' + monthLabel(FOUND), big: fmt(before), cap: 'of RAYE in three years. Almost nothing.' },
    { c: .17, side: 'r', tag: monthLabel(FOUND) + ' · I found her', big: fmt(foundTot), cap: 'in one month, mostly My 21st Century Blues.' },
    { c: .27, side: 'l', tag: '2025', big: fmt(y25.minutes), cap: `A whole year of her, and still only ${Math.round(y25.share * 100)} of every 100 minutes.` },
    { c: .37, side: 'r', tag: 'Dec 2025 to Feb 2026', big: fmt(winter), cap: 'Three quiet winter months. Then the album came out.' }
  ];
  const STOPS = [
    { a: .72, b: .78, key: 'album', side: 'r', tag: 'March 2026 · it hit me', title: 'THIS MUSIC MAY CONTAIN HOPE', big: fmt(hopeTot), unit: 'min', cap: `of this album so far. In March alone, ${peakShare} of every 100 minutes I played were RAYE.` },
    { a: .78, b: .84, key: 'trumpet', side: 'l', tag: 'Big band', title: 'The WhatsApp Shakespeare.', big: fmt(tr('The WhatsApp').minutes), unit: 'min', cap: `${tr('The WhatsApp').plays} plays. A big band takes over at the end of this one.` },
    { a: .84, b: .89, key: 'violin', side: 'r', tag: 'London Symphony Orchestra', title: 'Click Clack Symphony.', big: fmt(tr('Click Clack').minutes), unit: 'min', cap: `${tr('Click Clack').plays} plays. Hans Zimmer joins her on this one.` },
    { a: .89, b: .94, key: 'piano', side: 'l', tag: 'French chanson', title: 'I Will Overcome.', big: fmt(tr('I Will Overcome').minutes), unit: 'min', cap: `${tr('I Will Overcome').plays} plays. My most played song of hers.` },
    { a: .94, b: 1.01, key: 'bass', side: 'r', tag: 'The song that opens this world', title: 'Winter Woman.', big: fmt(tr('Winter Woman').minutes), unit: 'min', cap: `${tr('Winter Woman').plays} plays. Still the one I come back to first.` }
  ];
  const DOTS = [...STAIR.map((s) => s.c), .5, .64, ...STOPS.map((s) => (s.a + Math.min(s.b, 1)) / 2)];

  // ---------- Hilfsfunktionen -------------------------------------------------------------------------------------
  const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
  const sm = (x) => x * x * (3 - 2 * x);
  const seg = (p, a, b) => clamp((p - a) / (b - a));
  const bump = (p, a, b, f = .014) => sm(seg(p, a, a + f)) * (1 - sm(seg(p, b - f, b)));
  let p = $state(0), wrap = $state(null), stage = $state(null), cv = $state(null), webgl = $state(true);
  const white = $derived(p < .63 ? sm(seg(p, .5, .6)) : p < .66 ? 1 : 1 - sm(seg(p, .66, .74)));
  const title = $derived(bump(p, .56, .7, .03));
  const hint = $derived(1 - seg(p, 0, .03));
  const dark = $derived(p < .64);
  let tween = null, raf = 0, ro = null, io = null, visible = false, disposeFns = [];
  const jump = (v) => { const r = wrap.getBoundingClientRect(); window.scrollTo({ top: window.scrollY + r.top + v * (r.height - window.innerHeight), behavior: 'smooth' }); };

  onMount(() => {
    tween = gsap.to({ v: 0 }, { v: 1, ease: 'none', scrollTrigger: { trigger: wrap, start: 'top top', end: 'bottom bottom', scrub: 1 }, onUpdate() { p = this.targets()[0].v; } });
    let renderer;
    try { renderer = new THREE.WebGLRenderer({ canvas: cv, antialias: true, alpha: false, powerPreference: 'high-performance' }); } catch (e) { webgl = false; return; }
    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
    renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.05; renderer.outputColorSpace = THREE.SRGBColorSpace;
    const scene = new THREE.Scene(), camera = new THREE.PerspectiveCamera(55, 1, .1, 600);
    const pm = new THREE.PMREMGenerator(renderer); scene.environment = pm.fromScene(new RoomEnvironment(), .04).texture;
    const GOLD = 0xE8B65A;
    const mGold = new THREE.MeshStandardMaterial({ color: GOLD, metalness: 1, roughness: .26 });
    const mIvory = new THREE.MeshStandardMaterial({ color: 0xFFF3DC, metalness: 0, roughness: .45 });
    const mEbony = new THREE.MeshStandardMaterial({ color: 0x1b1209, metalness: .2, roughness: .35 });
    const mWood = new THREE.MeshStandardMaterial({ color: 0xC4803A, metalness: .15, roughness: .38 });
    const glowTex = (inner, outer) => { const c = document.createElement('canvas'); c.width = c.height = 256; const g = c.getContext('2d'); const gr = g.createRadialGradient(128, 128, 0, 128, 128, 128); gr.addColorStop(0, inner); gr.addColorStop(1, outer); g.fillStyle = gr; g.fillRect(0, 0, 256, 256); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; };

    // ===== Phase 1: Treppe =====
    const N = 14, RISE = .3, RUN = .95, WID = 5.2, ZD = -(N * RUN) - 1.7;
    const stairs = new THREE.Group(); scene.add(stairs);
    const stoneMat = new THREE.MeshStandardMaterial({ color: 0x5a5468, roughness: .75, metalness: .05 });
    const strips = [];
    for (let i = 0; i < N; i++) {
      const s = new THREE.Mesh(new THREE.BoxGeometry(WID, RISE, RUN), stoneMat); s.position.set(0, (i + .5) * RISE, -(i + .5) * RUN); stairs.add(s);
      const m = new THREE.MeshStandardMaterial({ color: 0x120c06, emissive: 0xFFC25C, emissiveIntensity: 0, roughness: .5 });
      const st = new THREE.Mesh(new THREE.BoxGeometry(WID, .03, .06), m); st.position.set(0, (i + 1) * RISE + .002, -i * RUN - .03); stairs.add(st); strips.push(m);
    }
    const land = new THREE.Mesh(new THREE.BoxGeometry(WID, RISE, 1.7), stoneMat); land.position.set(0, (N - .5) * RISE + RISE, -(N * RUN) - .85); stairs.add(land);
    const floor = new THREE.Mesh(new THREE.PlaneGeometry(40, 40), new THREE.MeshStandardMaterial({ color: 0x1c1926, roughness: .9 })); floor.rotation.x = -Math.PI / 2; floor.position.set(0, 0, -6); stairs.add(floor);
    // Waende links/rechts mit Saeulen und Lampen
    const wallMat = new THREE.MeshStandardMaterial({ color: 0x2c2836, roughness: .9 });
    for (const sx of [-1, 1]) {
      const w = new THREE.Mesh(new THREE.BoxGeometry(.4, 14, 40), wallMat); w.position.set(sx * (WID / 2 + 1.4), 6, -10); stairs.add(w);
    }
    const lamps = [];
    for (let k = 0; k < 6; k++) for (const sx of [-1, 1]) {
      const z = -1 - k * 2.4, y = 1.2 + (k * 2.4 / RUN) * RISE;
      const col = new THREE.Mesh(new THREE.CylinderGeometry(.12, .16, 2.6, 12), wallMat); col.position.set(sx * (WID / 2 + .8), y + .4, z); stairs.add(col);
      const m = new THREE.MeshStandardMaterial({ color: 0x221a10, emissive: 0xFFC25C, emissiveIntensity: 0 });
      const bulb = new THREE.Mesh(new THREE.SphereGeometry(.17, 16, 12), m); bulb.position.set(sx * (WID / 2 + .8), y + 1.8, z); stairs.add(bulb); lamps.push({ m, k });
    }
    // Wand mit Tuer
    const DW = 2.4, DH = 3.8, wy = N * RISE + RISE;
    const doorWall = new THREE.Group(); stairs.add(doorWall);
    const wm = new THREE.MeshStandardMaterial({ color: 0x1d1a22, roughness: .85 });
    const wallPart = (w, h, x, y) => { const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, .6), wm); m.position.set(x, y, ZD - .3); doorWall.add(m); };
    wallPart(8, 14, -(DW / 2 + 4), wy + 5); wallPart(8, 14, DW / 2 + 4, wy + 5); wallPart(DW, 14 - DH, 0, wy + DH + (14 - DH) / 2);
    const lightPlane = new THREE.Mesh(new THREE.PlaneGeometry(DW + .2, DH), new THREE.MeshBasicMaterial({ color: 0xFFF6DC })); lightPlane.position.set(0, wy + DH / 2, ZD - .55); doorWall.add(lightPlane);
    const frameMat = new THREE.MeshStandardMaterial({ color: 0x3a2a14, roughness: .5, metalness: .3 });
    for (const [w, h, x, y] of [[.16, DH, -DW / 2 - .08, wy + DH / 2], [.16, DH, DW / 2 + .08, wy + DH / 2], [DW + .32, .16, 0, wy + DH + .08]]) { const f = new THREE.Mesh(new THREE.BoxGeometry(w, h, .7), frameMat); f.position.set(x, y, ZD - .3); doorWall.add(f); }
    const hinge = new THREE.Group(); hinge.position.set(-DW / 2, wy, ZD + .02); doorWall.add(hinge);
    const leaf = new THREE.Mesh(new THREE.BoxGeometry(DW, DH, .12), new THREE.MeshStandardMaterial({ color: 0x4a3418, roughness: .55, metalness: .2 })); leaf.position.set(DW / 2, DH / 2, 0); hinge.add(leaf);
    const knob = new THREE.Mesh(new THREE.SphereGeometry(.07, 12, 10), mGold); knob.position.set(DW - .25, DH / 2, .1); hinge.add(knob);
    // Lichtstrahlen aus der Tuer
    const rayTex = glowTex('rgba(255,236,190,1)', 'rgba(255,236,190,0)');
    const rays = [];
    for (let i = 0; i < 7; i++) {
      const m = new THREE.MeshBasicMaterial({ map: rayTex, transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide });
      const r = new THREE.Mesh(new THREE.PlaneGeometry(.9, 9), m); r.position.set((i - 3) * .32, wy + DH / 2 - 1.2, ZD + .3 + i * .01); r.rotation.z = (i - 3) * .09; r.rotation.x = -.5; doorWall.add(r); rays.push({ m, i });
    }
    const doorLight = new THREE.PointLight(0xFFD58A, 0, 30, 1.6); doorLight.position.set(0, wy + DH / 2, ZD + 1.5); stairs.add(doorLight);
    const amb1 = new THREE.AmbientLight(0x4a4560, .2); stairs.add(amb1);
    const camLight = new THREE.PointLight(0xFFE2B0, 0, 14, 1.8); stairs.add(camLight);

    // ===== Phase 3: Himmlischer Raum =====
    const HV = new THREE.Vector3(0, 0, -400);
    const heaven = new THREE.Group(); heaven.position.copy(HV); heaven.visible = false; scene.add(heaven);
    heaven.add(new THREE.AmbientLight(0xFFF1D6, .9));
    const sun = new THREE.DirectionalLight(0xFFE6B8, 2.4); sun.position.set(4, 7, 8); heaven.add(sun);
    const gl = new THREE.PointLight(0xFFD27A, 40, 30, 1.6); gl.position.set(0, 0, 3); heaven.add(gl);
    const aura = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTex('rgba(255,226,150,.95)', 'rgba(255,226,150,0)'), transparent: true, blending: THREE.AdditiveBlending, depthWrite: false })); aura.scale.set(16, 16, 1); aura.position.z = -1.5; heaven.add(aura);
    const album = new THREE.Group(); heaven.add(album);
    const coverTex = new THREE.TextureLoader().load(B + 'raye/cover-hope.jpg'); coverTex.colorSpace = THREE.SRGBColorSpace; coverTex.anisotropy = 8;
    const cover = new THREE.Mesh(new THREE.BoxGeometry(2.6, 2.6, .1), [new THREE.MeshStandardMaterial({ color: 0xd9c9a8 }), new THREE.MeshStandardMaterial({ color: 0xd9c9a8 }), new THREE.MeshStandardMaterial({ color: 0xd9c9a8 }), new THREE.MeshStandardMaterial({ color: 0xd9c9a8 }), new THREE.MeshStandardMaterial({ map: coverTex, roughness: .35, metalness: .05 }), new THREE.MeshStandardMaterial({ color: 0xcdbb97 })]);
    album.add(cover);
    const vt = (() => { const c = document.createElement('canvas'); c.width = c.height = 512; const g = c.getContext('2d'); g.fillStyle = '#0b0805'; g.fillRect(0, 0, 512, 512); for (let r = 70; r < 250; r += 3) { g.strokeStyle = `rgba(255,${200 + (r % 9) * 5},120,${.06 + (r % 7) * .012})`; g.beginPath(); g.arc(256, 256, r, 0, 7); g.stroke(); } g.fillStyle = '#E8B65A'; g.beginPath(); g.arc(256, 256, 64, 0, 7); g.fill(); g.fillStyle = '#0b0805'; g.beginPath(); g.arc(256, 256, 8, 0, 7); g.fill(); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; })();
    const vinyl = new THREE.Mesh(new THREE.CylinderGeometry(1.25, 1.25, .035, 64), [new THREE.MeshStandardMaterial({ color: 0x0b0805, metalness: .6, roughness: .3 }), new THREE.MeshStandardMaterial({ map: vt, metalness: .7, roughness: .25 }), new THREE.MeshStandardMaterial({ map: vt, metalness: .7, roughness: .25 })]);
    vinyl.rotation.x = Math.PI / 2; vinyl.position.set(1.15, .15, -.12); album.add(vinyl);
    // Instrumente
    const violinShape = () => { const half = [[0, .5], [.14, .48], [.24, .4], [.26, .3], [.2, .18], [.12, .08], [.12, 0], [.14, -.08], [.24, -.18], [.3, -.32], [.26, -.45], [.14, -.5], [0, -.5]]; const pts = [...half.map(([x, y]) => new THREE.Vector2(x, y)), ...half.slice(1, -1).reverse().map(([x, y]) => new THREE.Vector2(-x, y))]; const curve = new THREE.SplineCurve([...pts, pts[0]]); return new THREE.Shape(curve.getPoints(80)); };
    const stringed = (scale, neckLen, bodyMat) => {
      const g = new THREE.Group();
      const body = new THREE.Mesh(new THREE.ExtrudeGeometry(violinShape(), { depth: .12, bevelEnabled: true, bevelSize: .015, bevelThickness: .02, bevelSegments: 3, curveSegments: 40 }), bodyMat); body.position.z = -.06; g.add(body);
      const neck = new THREE.Mesh(new THREE.BoxGeometry(.06, neckLen, .05), mEbony); neck.position.set(0, .5 + neckLen / 2 - .05, .04); g.add(neck);
      const scroll = new THREE.Mesh(new THREE.TorusGeometry(.05, .02, 8, 16), mGold); scroll.position.set(0, .5 + neckLen, .04); g.add(scroll);
      for (let i = 0; i < 4; i++) { const s = new THREE.Mesh(new THREE.CylinderGeometry(.004, .004, 1 + neckLen, 6), mGold); s.position.set(-.03 + i * .02, (neckLen - .5) / 2, .09); g.add(s); }
      const bridge = new THREE.Mesh(new THREE.BoxGeometry(.2, .03, .07), mIvory); bridge.position.set(0, -.18, .1); g.add(bridge);
      g.scale.setScalar(scale); return g;
    };
    const trumpet = () => {
      const g = new THREE.Group();
      const cyl = (r, l, x, y) => { const m = new THREE.Mesh(new THREE.CylinderGeometry(r, r, l, 16), mGold); m.rotation.z = Math.PI / 2; m.position.set(x, y, 0); return m; };
      g.add(cyl(.045, 1.7, -.15, 0)); g.add(cyl(.045, 1.7, -.15, .5));
      const t1 = new THREE.Mesh(new THREE.TorusGeometry(.25, .045, 12, 32, Math.PI), mGold); t1.position.set(.7, .25, 0); t1.rotation.z = -Math.PI / 2; g.add(t1);
      const t2 = new THREE.Mesh(new THREE.TorusGeometry(.25, .045, 12, 32, Math.PI), mGold); t2.position.set(-1.0, .25, 0); t2.rotation.z = Math.PI / 2; g.add(t2);
      const prof = []; for (let i = 0; i <= 20; i++) { const t = i / 20; prof.push(new THREE.Vector2(.05 + .42 * Math.pow(t, 3), t * .8)); }
      const bell = new THREE.Mesh(new THREE.LatheGeometry(prof, 32), mGold); bell.rotation.z = -Math.PI / 2; bell.position.set(.7, 0, 0); bell.material = mGold; g.add(bell);
      const mouth = new THREE.Mesh(new THREE.CylinderGeometry(.09, .05, .12, 14), mGold); mouth.rotation.z = Math.PI / 2; mouth.position.set(-1.05, 0, 0); g.add(mouth);
      for (let i = 0; i < 3; i++) { const v = new THREE.Mesh(new THREE.CylinderGeometry(.04, .04, .36, 12), mGold); v.position.set(-.25 + i * .22, .27, 0); g.add(v); const c = new THREE.Mesh(new THREE.SphereGeometry(.06, 12, 10), mIvory); c.position.set(-.25 + i * .22, .5, 0); g.add(c); }
      g.rotation.z = .35; g.scale.setScalar(1.05); return g;
    };
    const keys = () => {
      const g = new THREE.Group();
      for (let i = 0; i < 8; i++) { const k = new THREE.Mesh(new THREE.BoxGeometry(.19, .1, .9), mIvory); k.position.set((i - 3.5) * .2, 0, 0); g.add(k); }
      for (const i of [0, 1, 3, 4, 5]) { const k = new THREE.Mesh(new THREE.BoxGeometry(.12, .12, .52), mEbony); k.position.set((i - 3) * .2 - .0, .07, -.2); g.add(k); }
      const rail = new THREE.Mesh(new THREE.BoxGeometry(1.75, .12, .08), mGold); rail.position.set(0, .06, -.5); g.add(rail);
      g.rotation.x = -.5; g.scale.setScalar(1.25); return g;
    };
    const INS = [
      { key: 'trumpet', obj: trumpet(), R: 4.4, tilt: .25, sp: .21, ph: .6 },
      { key: 'violin', obj: stringed(1.5, .7, mWood), R: 3.6, tilt: -.32, sp: -.26, ph: 2.4 },
      { key: 'piano', obj: keys(), R: 5.2, tilt: .12, sp: .16, ph: 4.2 },
      { key: 'bass', obj: stringed(2.4, .9, new THREE.MeshStandardMaterial({ color: 0x9a5c26, metalness: .15, roughness: .4 })), R: 4.0, tilt: .5, sp: -.19, ph: 5.3 }
    ];
    for (const it of INS) { it.ang = it.ph; it.pos = new THREE.Vector3(); heaven.add(it.obj); }
    // goldener Staub
    const dust = (() => { const n = 500, a = new Float32Array(n * 3); for (let i = 0; i < n; i++) { a[i * 3] = (Math.random() - .5) * 26; a[i * 3 + 1] = (Math.random() - .5) * 14; a[i * 3 + 2] = (Math.random() - .5) * 22; } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(a, 3)); return new THREE.Points(g, new THREE.PointsMaterial({ color: 0xE8B65A, size: .06, transparent: true, opacity: .75, depthWrite: false })); })();
    heaven.add(dust);

    // ===== Grösse =====
    const resize = () => { const w = stage.clientWidth, h = stage.clientHeight; renderer.setSize(w, h, false); camera.aspect = w / h; camera.updateProjectionMatrix(); };
    ro = new ResizeObserver(resize); ro.observe(stage); resize();
    io = new IntersectionObserver(([e]) => { visible = e.isIntersecting; }, { rootMargin: '10%' }); io.observe(stage);

    // ===== Schleife =====
    const clock = new THREE.Clock(); let t = 0;
    const bgDark = new THREE.Color(0x040308), bgLight = new THREE.Color(0xF4E7CC), tmp = new THREE.Vector3(), tmp2 = new THREE.Vector3(), look = new THREE.Vector3();
    const overview = new THREE.Vector3();
    const tick = () => {
      raf = requestAnimationFrame(tick); if (!visible) return;
      const dt = Math.min(clock.getDelta(), .05); t += dt; const P = p;
      const inHeaven = P >= .63;
      stairs.visible = !inHeaven; heaven.visible = inHeaven;
      if (!inHeaven) {
        const lit = sm(seg(P, 0, .5));
        const u = P < .46 ? -3 + 15 * sm(seg(P, 0, .46)) : 12 + (N + 2.4 - 12) * sm(seg(P, .46, .62));
        const z = -u * RUN, y = 1.6 + clamp(u, 0, N + 1) * RISE;
        camera.position.set(Math.sin(t * .4) * .06, y + Math.sin(t * 1.3) * .015, z);
        look.set(0, wy + DH * .55, ZD - 3); camera.lookAt(look);
        hinge.rotation.y = 1.8 * sm(seg(P, .46, .56));
        scene.background = bgDark.clone().lerp(new THREE.Color(0x201a14), lit * .5); scene.fog = new THREE.Fog(scene.background, 10, 40);
        scene.environmentIntensity = .1 + lit * .3; amb1.intensity = .55 + lit * 1.1; renderer.toneMappingExposure = 1 + lit * .35;
        doorLight.intensity = lit * 55 + (P > .46 ? 120 * sm(seg(P, .46, .6)) : 0); camLight.intensity = 5 + lit * 9; camLight.position.copy(camera.position).add(new THREE.Vector3(0, 1, -1));
        strips.forEach((m, i) => { m.emissiveIntensity = clamp((u - i + 1.5) / 3) * (.5 + lit * 1.8); });
        lamps.forEach(({ m, k }) => { m.emissiveIntensity = clamp((u * .45 - k * 1.2 + 2.2)) * 2.2; });
        rays.forEach(({ m, i }) => { m.opacity = clamp(lit * 1.1 - .25) * (.35 + .25 * Math.sin(t * 1.4 + i)) * (P > .46 ? 1 + 1.5 * seg(P, .46, .6) : 1); });
        lightPlane.material.color.setScalar(1);
      } else {
        scene.background = bgLight; scene.fog = new THREE.Fog(bgLight, 28, 70); scene.environmentIntensity = 1; renderer.toneMappingExposure = 1.05;
        const rev = sm(seg(P, .64, .74));
        album.rotation.y = Math.sin(t * .5) * .25; album.position.y = Math.sin(t * .9) * .08; vinyl.rotation.y += dt * .8;
        dust.rotation.y += dt * .02;
        // Fokusgewichte
        const f = {}; for (const s of STOPS) f[s.key] = sm(seg(P, s.a, s.a + .03)) * (1 - sm(seg(P, Math.min(s.b, 1) - .03, Math.min(s.b, 1))));
        let sumF = 0;
        for (const it of INS) { it.ang += dt * it.sp * (1 - .88 * (f[it.key] || 0)); const a = it.ang; it.pos.set(Math.cos(a) * it.R, Math.sin(a * 1.0) * it.R * Math.sin(it.tilt) + Math.sin(t * .7 + it.ph) * .15, Math.sin(a) * it.R * .55 - 1); it.obj.position.copy(it.pos); it.obj.rotation.y = a * .6 + Math.sin(t * .5 + it.ph) * .2; it.obj.rotation.x = Math.sin(t * .6 + it.ph) * .1 + (it.key === 'piano' ? -.5 : 0); it.obj.scale.setScalar((it.obj.userData.s ??= it.obj.scale.x) * (.6 + .4 * rev)); sumF += f[it.key] || 0; }
        const alb = f.album || 0;
        const ang = t * .08;
        overview.set(Math.sin(ang) * 1.6, .8, 9.5 - 3 * alb - 2.5 * (1 - rev));
        camera.position.copy(overview); look.set(0, 0, 0);
        for (const it of INS) { const w = f[it.key] || 0; if (!w) continue; const sgn = STOPS.find((x) => x.key === it.key).side === 'l' ? -1 : 1; tmp.copy(it.pos); tmp2.copy(overview).sub(tmp).setY(0).normalize().multiplyScalar(3.8).add(tmp).add(new THREE.Vector3(0, .5, 0)); const rt = new THREE.Vector3().subVectors(tmp, tmp2).cross(new THREE.Vector3(0, 1, 0)).normalize().multiplyScalar(sgn * 1.7); tmp2.add(rt); camera.position.lerp(tmp2, w); look.lerp(tmp.clone().add(rt), w); }
        camera.lookAt(look); camera.position.add(HV); look.add(HV); camera.lookAt(look);
        aura.material.opacity = .5 + .5 * rev;
      }
      renderer.render(scene, camera);
    };
    tick();
    disposeFns.push(() => { cancelAnimationFrame(raf); renderer.dispose(); pm.dispose(); });
  });
  onDestroy(() => { cancelAnimationFrame(raf); tween?.scrollTrigger?.kill(); tween?.kill(); ro?.disconnect(); io?.disconnect(); disposeFns.forEach((f) => f()); });
</script>

<div class="jr" bind:this={wrap}>
  <div class="stage" class:light={!dark} bind:this={stage}>
    <canvas bind:this={cv} aria-label="Three-dimensional scene: a staircase leads to a door, behind it the album THIS MUSIC MAY CONTAIN HOPE floats among golden instruments"></canvas>
    {#if !webgl}<p class="nogl">This scene needs WebGL. Scroll on to continue.</p>{/if}

    {#each STAIR as s}
      {@const o = bump(p, s.c - .055, s.c + .055, .02)}
      <div class="card {s.side}" style="opacity:{o};transform:translateY({(1 - o) * 18}px)" aria-hidden={o < .1}>
        <p class="tg">{s.tag}</p><p class="bg">{s.big}<small> min</small></p><p class="cp">{s.cap}</p>
      </div>
    {/each}

    {#each STOPS as s}
      {@const o = bump(p, s.a + .01, Math.min(s.b, 1) - .002, .02)}
      <div class="card hv {s.side}" style="opacity:{o};transform:translateY({(1 - o) * 18}px)" aria-hidden={o < .1}>
        <p class="tg">{s.tag}</p><p class="ti">{s.title}</p><p class="bg">{s.big}<small> {s.unit}</small></p><p class="cp">{s.cap}</p>
      </div>
    {/each}

    <div class="white" style="opacity:{white}"></div>
    <div class="ttl" style="opacity:{title};transform:scale({.94 + .06 * title})" aria-hidden={title < .1}>
      <p class="d">27 March 2026</p><h4>THIS MUSIC MAY CONTAIN HOPE</h4><p class="s">gospel singers · a big band · the London Symphony Orchestra</p>
    </div>

    <p class="hint" style="opacity:{hint}">Scroll to climb</p>
    <nav class="dots" aria-label="Journey progress">{#each DOTS as d, i}<button class:on={Math.abs(p - d) < .035} onclick={() => jump(d)} aria-label="Go to stop {i + 1}"></button>{/each}</nav>
  </div>
</div>

<style>
  /* sticky braucht einen Vorfahren ohne Scroll-Container: overflow:clip statt hidden */
  :global(.tw-sec:has(.jr)) { overflow: clip !important; }
  .jr { position: relative; height: 1050vh; height: 1050svh; margin: 0 calc(50% - 50vw); width: 100vw; }
  .stage { position: sticky; top: 0; height: 100vh; height: 100svh; overflow: hidden; background: #040308; }
  canvas { position: absolute; inset: 0; width: 100%; height: 100%; display: block; }
  .card { position: absolute; top: 50%; width: min(26rem, 30vw); margin-top: -7rem; padding: 1.3rem 1.5rem 1.5rem; border-radius: 18px; background: rgba(12, 6, 10, .62); border: 1px solid rgba(255, 200, 120, .4); backdrop-filter: blur(8px); color: #FFF0DC; pointer-events: none; will-change: opacity, transform; }
  .card.l { left: clamp(1.5rem, 6vw, 7rem); } .card.r { right: clamp(1.5rem, 6vw, 7rem); }
  .card p { margin: 0; } .tg { font: 700 clamp(.72rem, .85vw, 1rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .2em; text-transform: uppercase; color: #FFC25C; }
  .ti { margin-top: .4rem !important; font: 700 clamp(1.1rem, 1.5vw, 1.8rem)/1.15 var(--font-family, 'Syne', sans-serif); }
  .bg { margin-top: .4rem !important; font: 700 clamp(2rem, 3.4vw, 4rem)/1 var(--font-family, 'Syne', sans-serif); letter-spacing: -.03em; font-variant-numeric: tabular-nums; } .bg small { font: 600 .38em var(--font-body, 'DM Sans', sans-serif); opacity: .65; letter-spacing: 0; }
  .cp { margin-top: .5rem !important; font: 500 clamp(.9rem, 1.1vw, 1.3rem)/1.4 var(--font-body, 'DM Sans', sans-serif); color: #EBD7C2; }
  .card.hv { background: rgba(255, 249, 238, .9); border-color: rgba(176, 118, 30, .55); color: #3a2410; } .card.hv .tg { color: #9a5f10; } .card.hv .cp { color: #5a3d1c; }
  .white { position: absolute; inset: 0; background: radial-gradient(ellipse at center, #fffaf0, #fff3d6); pointer-events: none; }
  .ttl { position: absolute; inset: 0; display: grid; place-content: center; text-align: center; gap: .8rem; pointer-events: none; padding: 0 6vw; }
  .ttl h4 { margin: 0; text-wrap: balance; font: 800 clamp(2.4rem, 6.4vw, 8rem)/1.02 var(--font-family, 'Syne', sans-serif); letter-spacing: -.03em; color: #8a5a14; text-shadow: 0 0 40px rgba(255, 210, 120, .8); }
  .ttl .d { margin: 0; font: 700 clamp(.85rem, 1.1vw, 1.3rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .3em; text-transform: uppercase; color: #b07a22; } .ttl .s { margin: 0; font: italic 500 clamp(1rem, 1.5vw, 1.8rem) Georgia, serif; color: #7a5420; }
  .hint { position: absolute; bottom: 2rem; left: 0; right: 0; text-align: center; margin: 0; font: 700 clamp(.75rem, .9vw, 1.05rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .3em; text-transform: uppercase; color: #FFE2B0; pointer-events: none; animation: bob 2s ease-in-out infinite; }
  @keyframes bob { 50% { transform: translateY(6px); } }
  .dots { position: absolute; right: clamp(.8rem, 1.6vw, 2rem); top: 50%; translate: 0 -50%; display: grid; gap: .7rem; } .dots button { all: unset; box-sizing: border-box; width: .7rem; height: .7rem; border-radius: 50%; border: 1.5px solid rgba(255, 226, 176, .8); background: rgba(10, 5, 8, .5); cursor: pointer; transition: background .3s, transform .3s; } .dots button.on { background: #FFC25C; transform: scale(1.3); } .dots button:focus-visible { outline: 2px solid #fff; outline-offset: 3px; }
  .stage.light .dots button { border-color: rgba(138, 90, 20, .8); background: rgba(255, 248, 234, .6); } .stage.light .dots button.on { background: #b07a22; } .stage.light .hint { color: #8a5a14; }
  .nogl { position: absolute; inset: 0; display: grid; place-items: center; margin: 0; color: #FFE2B0; font: 500 1.2rem var(--font-body, 'DM Sans', sans-serif); }
  @media (prefers-reduced-motion: reduce) { .hint { animation: none; } }
</style>
