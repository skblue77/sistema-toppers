// galaxy.js
const STARS = 130000;
const ARMS = 4;
const TURN = 2 * Math.PI;

// every star picks an arm, then drifts a little
export function star(i, rnd) {
  const u = Math.pow(rnd(), 0.62);
  const radius = 30 + u * 650;
  const arm = (i % ARMS) * TURN / ARMS;
  const swirl = Math.log(radius / 30) * -1.5;
  const drift = (rnd() + rnd() - 1) * 0.45;
  const angle = arm + swirl + drift;

  return {
    x: Math.cos(angle) * radius,
    y: Math.sin(angle) * radius,
    z: (rnd() + rnd() - 1) * (130 * (1 - u) + 16),
    size: 0.5 + 1.9 * rnd() ** 4,
    light: (0.16 + 0.8 * rnd() ** 3) * (1.5 - u),
    warm: Math.exp(-u * 5),
  };
}

// stars near the center turn faster
export const spin = (t, radius) =>
  t * 1.6 / (0.35 + radius / 400);

export function makeGalaxy(rnd) {
  const stars = [];
  for (let i = 0; i < STARS; i++) {
    stars.push(star(i, rnd));
  }
  return stars;
}
