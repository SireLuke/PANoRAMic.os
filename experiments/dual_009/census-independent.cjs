// DUAL-009 independent exact GF(2) census. Requires Node.js.
'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const crypto = require('node:crypto');
const os = require('node:os');
const {performance} = require('node:perf_hooks');
const output = process.argv[2] || '.';
const pilotPath = process.argv[3] || '../dual_008/PILOT.json';
const N = 120, PAIRS = 18, SIZE = 1 << PAIRS, ALL = SIZE - 1;
const roots = [];
for (let i = 0; i < 8; i++) for (let j = i + 1; j < 8; j++) {
  for (const a of [-2, 2]) for (const b of [-2, 2]) {
    const v = Array(8).fill(0);
    v[i] = a; v[j] = b;
    roots.push(v);
  }
}
for (let m = 0; m < 256; m++) {
  const v = Array.from({length: 8}, (_, i) => (m >> i & 1) ? -1 : 1);
  if (v.filter(x => x === -1).length % 2 === 0) roots.push(v);
}
const key = v => v.join(',');
const neg = v => v.map(x => -x);
const g = v => [...v.slice(1, 7), v[0], v[7]];
const h = v => [v[0], ...v.slice(1, 7).reverse(), v[7]];
const dot = (a, b) => a.reduce((sum, x, i) => sum + x * b[i], 0);
const rootKeys = new Set(roots.map(key));
assert.equal(rootKeys.size, 240);
const seen = new Set(), orbits = [];
for (const root of roots) {
  assert(rootKeys.has(key(h(root))));
  assert.equal(key(h(h(root))), key(root));
  assert.equal(key(g(h(g(h(root))))), key(root));
  if (seen.has(key(root))) continue;
  const orbit = [];
  for (let v = root; !seen.has(key(v)); v = g(v)) {
    orbit.push(v);
    seen.add(key(v));
    seen.add(key(neg(v)));
  }
  assert.equal(key(g(orbit.at(-1))), key(root));
  orbits.push(orbit);
}
assert.equal(orbits.length, PAIRS);
assert.deepEqual(orbits.map(o => o.length).sort(), [1, ...Array(17).fill(7)]);
const P = orbits.flat();
const pairOf = orbits.flatMap((o, i) => o.map(() => i));
const signedIndex = new Map();
P.forEach((v, i) => {
  signedIndex.set(key(v), [i, 0]);
  signedIndex.set(key(neg(v)), [i, 1]);
});
assert.equal(signedIndex.size, 240);
const permutation = P.map(v => signedIndex.get(key(g(v)))[0]);
const reflection = P.map(v => signedIndex.get(key(h(v))));
const pairMap = orbits.map(o => {
  const [i, flip] = signedIndex.get(key(h(o[0])));
  return [pairOf[i], flip];
});
reflection.forEach(([j, flip], i) => {
  assert.deepEqual([pairOf[j], flip], pairMap[pairOf[i]]);
  for (let k = 0; k < N; k++) {
    const [l, otherFlip] = reflection[k];
    assert.equal(dot(P[i], P[k]), 0 + (flip === otherFlip ? 1 : -1) * dot(P[j], P[l]));
    assert.equal(dot(neg(P[i]), neg(P[k])), dot(P[i], P[k]));
  }
});
function reflected(mask) {
  let result = 0;
  pairMap.forEach(([target, flip], source) => {
    result |= ((mask >> source & 1) ^ flip) << target;
  });
  return result;
}
const H = Int32Array.from({length: SIZE}, (_, m) => reflected(m));
const reps = [];
const fixed = {A: 0, h: 0, Ah: 0};
for (let m = 0; m < SIZE; m++) {
  assert.equal(H[H[m]], m);
  assert.equal(H[m ^ ALL], H[m] ^ ALL);
  if ((m ^ ALL) === m) fixed.A++;
  if (H[m] === m) fixed.h++;
  if ((H[m] ^ ALL) === m) fixed.Ah++;
  if (m === Math.min(m, m ^ ALL, H[m], H[m] ^ ALL)) reps.push(m);
}
assert.deepEqual(fixed, {A: 0, h: 0, Ah: 0});
assert.equal(reps.length, SIZE / 4);

const bits = Array.from({length: N}, (_, i) => 1n << BigInt(i));
const lanes = 4;
const positive = new Uint32Array(N * lanes);
const negative = new Uint32Array(N * lanes);
for (let i = 0; i < N; i++) for (let j = 0; j < N; j++) {
  const product = dot(P[i], P[j]);
  const idx = i * lanes + (j >>> 5);
  if (product === 4) positive[idx] |= 1 << (j & 31);
  if (product === -4) negative[idx] |= 1 << (j & 31);
}
function parity(x) {
  x ^= x >>> 16;
  x ^= x >>> 8;
  x ^= x >>> 4;
  return (0x6996 >>> (x & 15)) & 1;
}
function product(rows, offset, v) {
  return parity((rows[offset] & v[0]) ^ (rows[offset+1] & v[1]) ^
                (rows[offset+2] & v[2]) ^ (rows[offset+3] & v[3]));
}
function act(x) {
  let y = 0n;
  for (let i = 0; i < N; i++) if (x & bits[i]) y |= bits[permutation[i]];
  return y;
}
function toLanes(x) {
  return Array.from({length: lanes}, (_, j) => Number((x >> BigInt(32*j)) & 0xffffffffn));
}
function fromLanes(x) {
  return x.reduce((v, lane, j) => v | (BigInt(lane) << BigInt(32*j)), 0n);
}
function basis(vectors) {
  const pivots = new Map();
  for (let v of vectors) {
    while (v) {
      const lead = v.toString(2).length;
      if (!pivots.has(lead)) { pivots.set(lead, v); break; }
      v ^= pivots.get(lead);
    }
  }
  return [...pivots.values()];
}
function dims(space) {
  const images = [[], [], []];
  for (const x of space) {
    const gx = act(x), g2x = act(gx), g3x = act(g2x);
    images[0].push(x ^ gx);
    images[1].push(x ^ gx ^ g3x);
    images[2].push(x ^ g2x ^ g3x);
  }
  return images.map(list => space.length - basis(list).length);
}
// One parity functional per antipodal g-orbit suffices for membership.
// Its entire g-orbit enters the span whenever that functional lies in K.
const functionalOrbits = orbits.map(([root]) => {
  const functional = P.reduce((v, b, i) => Math.abs(dot(root, b)) === 4 ? v | bits[i] : v, 0n);
  const vectors = [functional];
  for (let x = act(functional); x !== functional; x = act(x)) vectors.push(x);
  return {vectors, probe: toLanes(functional)};
});
const allFunctionals = [...new Set(roots.map(root =>
  P.reduce((v, b, i) => Math.abs(dot(root, b)) === 4 ? v | bits[i] : v, 0n)))];
assert.deepEqual(new Set(functionalOrbits.flatMap(o => o.vectors)), new Set(allFunctionals));
const signs = new Uint32Array(SIZE * lanes);
const pairBits = orbits.map((_, p) => toLanes(P.reduce(
  (v, _root, i) => pairOf[i] === p ? v | bits[i] : v, 0n)));
for (let m = 1; m < SIZE; m++) {
  const low = m & -m, previous = m ^ low, pair = 31 - Math.clz32(low);
  for (let j = 0; j < lanes; j++) signs[m*lanes+j] = signs[previous*lanes+j] | pairBits[pair][j];
}
const rows = new Uint32Array(N * lanes), matrix = new Uint32Array(N * lanes);
const pivots = new Int32Array(N);
const sum = xs => xs.reduce((a, b) => a + b, 0);
function evaluate(mask, deep = false) {
  for (let i = 0; i < N; i++) {
    const inv = (mask >> pairOf[i] & 1) ? -1 : 0;
    for (let j = 0; j < lanes; j++) {
      const at = i*lanes+j;
      matrix[at] = negative[at] ^ ((negative[at] ^ positive[at]) & (signs[mask*lanes+j] ^ inv));
    }
  }
  if (deep) {
    const selected = P.map((root, i) => mask >> pairOf[i] & 1 ? neg(root) : root);
    for (let i = 0; i < N; i++) for (let j = 0; j < N; j++) {
      const entry = (matrix[i*lanes+(j>>>5)] >>> (j & 31)) & 1;
      assert.equal(entry, Number(dot(selected[i], selected[j]) === -4));
      const rotated = (matrix[permutation[i]*lanes+(permutation[j]>>>5)] >>> (permutation[j] & 31)) & 1;
      assert.equal(entry, rotated);
    }
  }
  rows.set(matrix);
  pivots.fill(-1);
  // Forward elimination, indexing each pivot row by its least set bit.
  for (let i = 0; i < N; i++) {
    const offset = i*lanes;
    for (let j = 0; j < lanes; j++) {
      while (rows[offset+j]) {
        const word = rows[offset+j];
        const column = j*32 + 31 - Math.clz32(word & -word);
        const pivot = pivots[column];
        if (pivot < 0) { pivots[column] = offset; break; }
        for (let k = j; k < lanes; k++) rows[offset+k] ^= rows[pivot+k];
      }
      if (rows[offset+j]) break;
    }
  }
  function inKernel(v) {
    for (let i = 0; i < matrix.length; i += lanes) if (product(matrix, i, v)) return false;
    return true;
  }
  const kernel = [];
  for (let c = 0; c < N; c++) if (pivots[c] < 0) {
    const v = new Uint32Array(lanes);
    v[c >>> 5] = 1 << (c & 31);
    for (let p = N-1; p >= 0; p--) {
      if (pivots[p] >= 0 && product(rows, pivots[p], v)) v[p >>> 5] |= 1 << (p & 31);
    }
    assert(inKernel(v));
    kernel.push(fromLanes(v));
  }
  const F = basis(functionalOrbits.filter(o => inKernel(o.probe)).flatMap(o => o.vectors));
  if (deep) {
    const independentF = basis(allFunctionals.filter(v => inKernel(toLanes(v))));
    assert.equal(F.length, independentF.length);
    assert.equal(basis([...F, ...independentF]).length, F.length);
  }
  assert(kernel.every(v => inKernel(toLanes(act(v)))));
  assert(F.every(v => inKernel(toLanes(v))));
  assert.equal(basis([...F, ...F.map(act)]).length, F.length);
  const k = dims(kernel), f = dims(F), q = k.map((x, i) => x - f[i]);
  assert(sum(k) === kernel.length && sum(f) === F.length && q.every(x => x >= 0));
  for (const d of [k, f, q]) assert(d[1] % 3 === 0 && d[2] % 3 === 0);
  assert.equal((N - kernel.length) % 2, 0);
  return [k, f, q].join('|');
}
const swap = label => label.split('|').map(t => {
  const [a, b, c] = t.split(',');
  return [a, c, b].join(',');
}).join('|');
function summarize(labels) {
  const hist = {}, witness = {};
  labels.forEach((label, mask) => {
    assert(label);
    hist[label] = (hist[label] || 0) + 1;
    if (!(label in witness)) witness[label] = mask;
  });
  const sorted = obj => Object.fromEntries(Object.entries(obj).sort(([a], [b]) => a < b ? -1 : Number(a > b)));
  return {hist: sorted(hist), witness: sorted(witness)};
}
const t0 = performance.now();
const pilot = summarize(Array.from({length: 256}, (_, m) => evaluate(m, true)));
const expected = JSON.parse(fs.readFileSync(pilotPath, 'utf8'));
assert.deepEqual(pilot.hist, expected.hist);
assert.deepEqual(pilot.witness, expected.witness);
const pilotSeconds = (performance.now()-t0)/1000;
console.log('Pilot matched, seconds:', pilotSeconds);
const labels = Array(SIZE);
const t1 = performance.now();
for (const m of reps) {
  const label = evaluate(m);
  const reciprocal = swap(label);
  for (const [id, value] of [[m, label], [m ^ ALL, label], [H[m], reciprocal], [H[m] ^ ALL, reciprocal]]) {
    assert.equal(labels[id], undefined);
    labels[id] = value;
  }
}
const k4Seconds = (performance.now()-t1)/1000;
assert(labels.every(Boolean) && Object.keys(labels).length === SIZE);
const full = summarize(labels);
assert.equal(sum(Object.values(full.hist)), SIZE);
for (const [label, count] of Object.entries(full.hist)) {
  assert.equal(full.hist[swap(label)], count);
  const m = full.witness[label];
  for (const [id, value] of [[m, label], [m ^ ALL, label], [H[m], swap(label)], [H[m] ^ ALL, swap(label)]]) {
    assert.equal(evaluate(id, true), value);
  }
}
console.log('Klein-four enumeration complete, seconds:', k4Seconds, full);
// Directly evaluate every mask to cross-check the reconstruction, including
// both antipodes and both orientations. This does not consult other runs.
const t2 = performance.now();
for (let m = 0; m < SIZE; m++) assert.equal(evaluate(m), labels[m], 'mask ' + m);
const directSeconds = (performance.now()-t2)/1000;
console.log('Direct full-population cross-check, seconds:', directSeconds);
const sha256 = bytes => crypto.createHash('sha256').update(bytes).digest('hex');
const labelStream = labels.join('\n') + '\n';
const canonicalHistogram = Object.entries(full.hist).map(([label, count]) => label + '\t' + count).join('\n') + '\n';
const result = {
  population: SIZE, orbitRepresentatives: reps.length, directCrossChecks: SIZE,
  fixed, pairMap, pilot, ...full,
  sha256: {maskOrderedLabels: sha256(labelStream), canonicalHistogram: sha256(canonicalHistogram),
    source: sha256(fs.readFileSync(__filename)), pilotFixture: sha256(fs.readFileSync(pilotPath))},
  seconds: {pilot: pilotSeconds, kleinFour: k4Seconds, direct: directSeconds},
  environment: {node: process.version, os: os.platform(), arch: os.arch(), cpu: os.cpus()[0]?.model}
};
fs.mkdirSync(output, {recursive: true});
fs.writeFileSync(output + '/INDEPENDENT.json', JSON.stringify(result, null, 2) + '\n');
fs.writeFileSync(output + '/INDEPENDENT-histogram.tsv', canonicalHistogram);
