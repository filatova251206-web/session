const GRAPHS = {
  const:    { label: 'y = C',        fn: () => 1,                               xMin: -3, xMax: 3, yMin: -2, yMax: 3 },
  linear:   { label: 'y = kx + b',   fn: x => x,                               xMin: -5, xMax: 5, yMin: -5, yMax: 5 },
  x2:       { label: 'y = x²',       fn: x => x*x,                             xMin: -3, xMax: 3, yMin: -1, yMax: 9 },
  x3:       { label: 'y = x³',       fn: x => x*x*x,                           xMin: -2, xMax: 2, yMin: -8, yMax: 8 },
  abs:      { label: 'y = |x|',      fn: Math.abs,                             xMin: -5, xMax: 5, yMin: -1, yMax: 5 },
  sqrt:     { label: 'y = √x',       fn: x => x < 0 ? NaN : Math.sqrt(x),      xMin: -1, xMax: 9, yMin: -1, yMax: 3 },
  cbrt:     { label: 'y = ∛x',       fn: x => Math.cbrt(x),                    xMin: -8, xMax: 8, yMin: -2.5, yMax: 2.5 },
  inv:      { label: 'y = 1/x',      fn: x => x === 0 ? NaN : 1/x,             xMin: -5, xMax: 5, yMin: -5, yMax: 5 },
  exp:      { label: 'y = eˣ',       fn: Math.exp,                             xMin: -3, xMax: 3, yMin: -1, yMax: 20 },
  ln:       { label: 'y = ln x',     fn: x => x <= 0 ? NaN : Math.log(x),      xMin: -1, xMax: 9, yMin: -3, yMax: 3 },
  sin:      { label: 'y = sin x',    fn: Math.sin,                             xMin: -2*Math.PI, xMax: 2*Math.PI, yMin: -1.5, yMax: 1.5, gridStep: Math.PI/2 },
  cos:      { label: 'y = cos x',    fn: Math.cos,                             xMin: -2*Math.PI, xMax: 2*Math.PI, yMin: -1.5, yMax: 1.5, gridStep: Math.PI/2 },
  tan:      { label: 'y = tan x',    fn: Math.tan,                             xMin: -Math.PI, xMax: Math.PI, yMin: -5, yMax: 5, gridStep: Math.PI/2 },
  cot:      { label: 'y = cot x',    fn: x => Math.cos(x)/Math.sin(x),         xMin: -Math.PI, xMax: Math.PI, yMin: -5, yMax: 5, gridStep: Math.PI/2 },
  arcsin:   { label: 'y = arcsin x', fn: x => (x < -1 || x > 1) ? NaN : Math.asin(x), xMin: -1.5, xMax: 1.5, yMin: -Math.PI, yMax: Math.PI, gridStep: 0.5 },
  arccos:   { label: 'y = arccos x', fn: x => (x < -1 || x > 1) ? NaN : Math.acos(x), xMin: -1.5, xMax: 1.5, yMin: -0.5, yMax: Math.PI + 0.5, gridStep: 0.5 },
  arctan:   { label: 'y = arctan x', fn: Math.atan,                            xMin: -5, xMax: 5, yMin: -Math.PI, yMax: Math.PI, gridStep: 0.5 },
  arccot:   { label: 'y = arccot x', fn: x => x === 0 ? Math.PI/2 : Math.atan(1/x) + (x < 0 ? Math.PI : 0), xMin: -5, xMax: 5, yMin: -0.5, yMax: Math.PI + 0.5, gridStep: 0.5 },
  sinh:     { label: 'y = sh x',     fn: Math.sinh,                            xMin: -3, xMax: 3, yMin: -15, yMax: 15 },
  cosh:     { label: 'y = ch x',     fn: Math.cosh,                            xMin: -3, xMax: 3, yMin: -1, yMax: 15 },
  tanh:     { label: 'y = th x',     fn: Math.tanh,                            xMin: -3, xMax: 3, yMin: -1.5, yMax: 1.5 },
  sign:     { label: 'y = sgn x',    fn: x => x === 0 ? NaN : Math.sign(x),    xMin: -3, xMax: 3, yMin: -2, yMax: 2 },
  parabola: { label: 'y² = 2x',      fn: null,                                 xMin: -1, xMax: 9, yMin: -4, yMax: 4 },
};

function graphPalette() {
  const dark = document.documentElement.getAttribute('data-theme') === 'dark';
  return dark
    ? { bg: '#1e293b', grid: '#334155', axis: '#64748b', curve: '#818cf8', label: '#e2e8f0' }
    : { bg: '#ffffff', grid: '#eef2f7', axis: '#94a3b8', curve: '#4f46e5', label: '#1e293b' };
}

function drawGraph(canvas, key) {
  const g = GRAPHS[key];
  if (!g) return;
  if (key === 'parabola') return drawParabola(canvas);

  const ctx = canvas.getContext('2d');
  const dpr = window.devicePixelRatio || 1;
  const w = canvas.clientWidth, h = canvas.clientHeight;
  canvas.width = w * dpr; canvas.height = h * dpr;
  ctx.scale(dpr, dpr);

  const pal = graphPalette();
  const { fn, xMin, xMax, yMin, yMax, label, gridStep = 1 } = g;
  const toX = x => (x - xMin) / (xMax - xMin) * w;
  const toY = y => h - (y - yMin) / (yMax - yMin) * h;
  const absLimit = Math.max(Math.abs(yMin), Math.abs(yMax)) * 3;
  const jumpThreshold = (yMax - yMin) / 2;

  ctx.fillStyle = pal.bg; ctx.fillRect(0, 0, w, h);

  // Сетка
  ctx.strokeStyle = pal.grid; ctx.lineWidth = 1;
  for (let x = Math.ceil(xMin / gridStep) * gridStep; x <= xMax; x += gridStep) {
    ctx.beginPath(); ctx.moveTo(toX(x), 0); ctx.lineTo(toX(x), h); ctx.stroke();
  }
  for (let y = Math.ceil(yMin / gridStep) * gridStep; y <= yMax; y += gridStep) {
    ctx.beginPath(); ctx.moveTo(0, toY(y)); ctx.lineTo(w, toY(y)); ctx.stroke();
  }

  // Оси
  ctx.strokeStyle = pal.axis; ctx.lineWidth = 1.5;
  if (xMin <= 0 && 0 <= xMax) { ctx.beginPath(); ctx.moveTo(toX(0), 0); ctx.lineTo(toX(0), h); ctx.stroke(); }
  if (yMin <= 0 && 0 <= yMax) { ctx.beginPath(); ctx.moveTo(0, toY(0)); ctx.lineTo(w, toY(0)); ctx.stroke(); }

  // График
  ctx.strokeStyle = pal.curve; ctx.lineWidth = 2;
  ctx.beginPath();
  let first = true, prevY = null;
  for (let px = 0; px <= w; px++) {
    const x = xMin + (px / w) * (xMax - xMin);
    const y = fn(x);
    if (!isFinite(y) || Math.abs(y) > absLimit) { first = true; prevY = null; continue; }
    if (prevY !== null && Math.abs(y - prevY) > jumpThreshold) { first = true; prevY = null; }
    const py = toY(y);
    if (first) { ctx.moveTo(px, py); first = false; }
    else ctx.lineTo(px, py);
    prevY = y;
  }
  ctx.stroke();

  // Подпись
  ctx.fillStyle = pal.label;
  ctx.font = '600 13px -apple-system, sans-serif';
  ctx.fillText(label, 10, 20);
}

function drawParabola(canvas) {
  const ctx = canvas.getContext('2d');
  const dpr = window.devicePixelRatio || 1;
  const w = canvas.clientWidth, h = canvas.clientHeight;
  canvas.width = w * dpr; canvas.height = h * dpr;
  ctx.scale(dpr, dpr);
  const pal = graphPalette();
  const xMin = -1, xMax = 9, yMin = -4, yMax = 4;
  const toX = x => (x - xMin) / (xMax - xMin) * w;
  const toY = y => h - (y - yMin) / (yMax - yMin) * h;

  ctx.fillStyle = pal.bg; ctx.fillRect(0, 0, w, h);
  ctx.strokeStyle = pal.axis; ctx.lineWidth = 1.5;
  ctx.beginPath(); ctx.moveTo(0, toY(0)); ctx.lineTo(w, toY(0)); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(toX(0), 0); ctx.lineTo(toX(0), h); ctx.stroke();

  ctx.strokeStyle = pal.curve; ctx.lineWidth = 2;
  ctx.beginPath();
  let first = true;
  for (let py = 0; py <= h; py++) {
    const y = yMax - (py / h) * (yMax - yMin);
    const x = y*y/2;
    if (x < xMin || x > xMax) { first = true; continue; }
    const px = toX(x);
    if (first) { ctx.moveTo(px, py); first = false; }
    else ctx.lineTo(px, py);
  }
  ctx.stroke();

  ctx.fillStyle = pal.label; ctx.font = '600 13px -apple-system, sans-serif';
  ctx.fillText('y² = 2x', 10, 20);
}