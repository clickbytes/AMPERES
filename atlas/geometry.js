'use strict';
// Orthographic projection. Short contacts are visual guides, without bond order.
function structureViewer(canvas, reset, legend) {
  const ctx = canvas.getContext('2d');
  const palette = { C: '#344b50', H: '#b7c8ce', O: '#d34c37', S: '#bc8a15', N: '#396dc3', Li: '#9452ad' };
  const size = { C: 8, H: 4.7, O: 8, S: 9, N: 8, Li: 8 };
  let atoms = [],
    edges = [],
    origin,
    reach,
    yaw = 0,
    pitch = 0,
    drag;
  function paint() {
    const w = canvas.clientWidth,
      h = canvas.clientHeight;
    if (!w || !h || !atoms.length) return;
    const dpr = window.devicePixelRatio || 1;
    canvas.width = Math.round(w * dpr);
    canvas.height = Math.round(h * dpr);
    ctx.scale(dpr, dpr);
    const scale = (Math.min(w, h) - 32) / (2 * reach);
    const points = atoms.map(([name, x, y, z]) => {
      x -= origin[0];
      y -= origin[1];
      z -= origin[2];
      const a = x * Math.cos(yaw) - z * Math.sin(yaw),
        b = x * Math.sin(yaw) + z * Math.cos(yaw);
      return {
        name,
        x: w / 2 + a * scale,
        y: h / 2 + (y * Math.cos(pitch) - b * Math.sin(pitch)) * scale,
        z: y * Math.sin(pitch) + b * Math.cos(pitch),
      };
    });
    ctx.lineWidth = Math.min(3, scale * 0.13);
    ctx.strokeStyle = '#9eafb1';
    for (const [i, j] of edges) {
      const a = points[i],
        b = points[j];
      ctx.beginPath();
      ctx.moveTo(a.x, a.y);
      ctx.lineTo(b.x, b.y);
      ctx.stroke();
    }
    for (const p of points.sort((a, b) => a.z - b.z)) {
      const r = size[p.name] * Math.min(1.3, scale / 20);
      const fill = ctx.createRadialGradient(p.x - r * 0.36, p.y - r * 0.4, 0, p.x, p.y, r);
      fill.addColorStop(0, '#ffffff');
      fill.addColorStop(0.47, palette[p.name]);
      fill.addColorStop(1, palette[p.name]);
      ctx.fillStyle = fill;
      ctx.beginPath();
      ctx.arc(p.x, p.y, r, 0, Math.PI * 2);
      ctx.fill();
    }
  }
  function home() {
    yaw = 0.2;
    pitch = -0.32;
    paint();
  }
  reset.onclick = home;
  canvas.onpointerdown = (e) => {
    canvas.setPointerCapture(e.pointerId);
    drag = { x: e.clientX, y: e.clientY, yaw, pitch };
  };
  canvas.onpointermove = (e) => {
    if (!drag) return;
    yaw = drag.yaw + (e.clientX - drag.x) * 0.014;
    pitch = drag.pitch + (e.clientY - drag.y) * 0.014;
    paint();
  };
  canvas.onlostpointercapture = () => {
    drag = null;
  };
  canvas.onkeydown = (e) => {
    if (!['ArrowUp', 'ArrowDown', 'ArrowLeft', 'ArrowRight'].includes(e.key)) return;
    e.preventDefault();
    yaw += 0.18 * ((e.key === 'ArrowRight') - (e.key === 'ArrowLeft'));
    pitch += 0.18 * ((e.key === 'ArrowDown') - (e.key === 'ArrowUp'));
    paint();
  };
  new ResizeObserver(paint).observe(canvas);
  return function set(points) {
    atoms = points;
    edges = [];
    const counts = {};
    const distance = (a, b) => Math.hypot(...a.map((v, i) => v - b[i]));
    origin = [1, 2, 3].map((i) => atoms.reduce((sum, a) => sum + a[i], 0) / atoms.length);
    reach = Math.max(...atoms.map((a) => distance(a.slice(1), origin)));
    atoms.forEach(([atom, ...pos], i) => {
      counts[atom] = (counts[atom] || 0) + 1;
      for (let j = 0; j < i; j++) {
        const pair = [atom, atoms[j][0]];
        if (pair.includes('Li')) continue;
        const limit = pair.includes('H') ? 1.23 : pair.includes('S') ? 1.95 : 1.75;
        if (distance(pos, atoms[j].slice(1)) < limit) edges.push([i, j]);
      }
    });
    legend.innerHTML = Object.entries(counts)
      .sort()
      .map(
        ([symbol, n]) => '<span><i style="--dot:' + palette[symbol] + '"></i>' + symbol + ' ' + n + '</span>',
      )
      .join('');
    home();
  };
}
