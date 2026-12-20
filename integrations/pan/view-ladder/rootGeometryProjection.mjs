export const ROOT_GEOMETRY_SCHEMA = "pan.root-geometry/v1";

/** Project a v1 root snapshot onto two caller-supplied axes for display. */
export function projectRootSnapshot(snapshot, axes) {
  if (snapshot?.schema !== ROOT_GEOMETRY_SCHEMA ||
      !Number.isInteger(snapshot.dimension) || snapshot.dimension < 1 ||
      !Array.isArray(snapshot.roots) || snapshot.roots.length !== snapshot.rootCount ||
      typeof snapshot.geometry !== "string") {
    throw new TypeError("invalid root geometry snapshot");
  }
  if (!Array.isArray(axes) || axes.length !== 2 || axes.some(axis =>
    !Array.isArray(axis) || axis.length !== snapshot.dimension || !axis.every(Number.isFinite)
  )) {
    throw new TypeError("projection requires two finite axes of the snapshot dimension");
  }

  return snapshot.roots.map(({ id, coordinates }, index) => {
    if (id !== snapshot.geometry + ":" + index ||
        !Array.isArray(coordinates) || coordinates.length !== snapshot.dimension) {
      throw new TypeError("invalid root identity or coordinates");
    }
    const vector = coordinates.map(parseRational);
    const [x, y] = axes.map(axis => vector.reduce((sum, value, i) => sum + value * axis[i], 0));
    if (!Number.isFinite(x) || !Number.isFinite(y)) {
      throw new RangeError("projection exceeds numeric range");
    }
    return { id, x, y };
  });
}

function parseRational(value) {
  const match = typeof value === "string" && /^(-?(?:0|[1-9][0-9]*))(?:\/([1-9][0-9]*))?$/.exec(value);
  if (!match || match[0] !== value) {
    throw new TypeError("expected a rational coordinate");
  }
  const [, numerator, denominator = "1"] = match;
  const n = Number(numerator);
  const d = Number(denominator);
  if (!Number.isSafeInteger(n) || !Number.isSafeInteger(d)) {
    throw new RangeError("coordinate exceeds numeric range");
  }
  return n / d;
}
