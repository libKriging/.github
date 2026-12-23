"""libKriging logo (SVG): real conditional simulations of a Gaussian process (Matern 5/2) through 3 observations.

Usage: python logo.py   (requires numpy, matplotlib and the Inter font; the text is converted to paths)
"""
import os
import numpy as np
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties
BLUE, NAVY, ORANGE = "#2a6fdb", "#16325c", "#edae49"
def k(a, b, t):
    d = np.sqrt(5) * np.abs(a[:, None] - b[None]) / t; return (1 + d + d * d / 3) * np.exp(-d)
def gp(X, y, x, t):
    R = k(X, X, t) + 1e-10 * np.eye(len(X)); K = k(x, X, t); A = np.linalg.solve(R, K.T).T
    C = k(x, x, t) - A @ K.T; return A @ y, np.sqrt(np.clip(np.diag(C), 0, None)), C
def path(x, y, move=True):
    dx = np.gradient(x); m = np.gradient(y); s = f"{'M' if move else 'L'}{x[0]:.1f},{y[0]:.1f}"
    for i in range(len(x) - 1):
        s += f"C{x[i]+dx[i]/3:.1f},{y[i]+m[i]/3:.1f} {x[i+1]-dx[i+1]/3:.1f},{y[i+1]-m[i+1]/3:.1f} {x[i+1]:.1f},{y[i+1]:.1f}"
    return s
def text(s, x, y, size, col, w="bold"):
    p = TextPath((0, 0), s, size=size, prop=FontProperties(family="Inter", weight=w)); d = ""; v = p.vertices * [1, -1] + [x, y]; i = 0
    while i < len(v):
        c = p.codes[i]; n = {1: 1, 2: 1, 3: 2, 4: 3, 79: 1}[c]
        d += "Z" if c == 79 else "MLQC"[c - 1] + " ".join(f"{a:.1f},{b:.1f}" for a, b in v[i:i + n]); i += n
    return f'<path fill="{col}" d="{d}"/>', p.get_extents().x1
def dot(x, y, r, c, ring="#fff", w=4): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" stroke="{ring}" stroke-width="{w}"/>'

def icon():
    """Hexagon (R sticker format): conditional simulations through the observations."""
    X = np.array([.2, .52, .82]); y = np.array([.45, -.5, .35]); x = np.linspace(0, 1, 49); m, s, Cv = gp(X, y, x, .3)
    L = np.linalg.cholesky(Cv + 1e-8 * np.eye(49)); Z = np.random.default_rng(4).normal(size=(49, 9)); f = lambda v: 100 - 58 * v
    h = "M100,6L181.4,53V147L100,194L18.6,147V53Z"; px = 14 + 172 * x; cols = [BLUE, "#7fb0ff", "#fff"]
    return (f'<clipPath id="h"><path d="{h}"/></clipPath><path d="{h}" fill="{NAVY}"/><g clip-path="url(#h)" fill="none" stroke-width="3.5" stroke-opacity=".85">'
            + "".join(f'<path stroke="{cols[i % 3]}" d="{path(px, f(m + L @ Z[:, i]))}"/>' for i in range(9)) + "</g>"
            + f'<path d="{h}" fill="none" stroke="{BLUE}" stroke-width="9" stroke-linejoin="round"/>' + "".join(dot(14 + 172 * a, f(b), 11, ORANGE, NAVY, 4) for a, b in zip(X, y)))
def small():
    """Simplified icon for small sizes (favicon): same observations, mean and interval instead of the simulations."""
    X = np.array([.2, .52, .82]); y = np.array([.45, -.5, .35]); x = np.linspace(0, 1, 49); m, s, _ = gp(X, y, x, .3); f = lambda v: 100 - 78 * v
    h = "M100,6L181.4,53V147L100,194L18.6,147V53Z"; px = 14 + 172 * x; lo, hi = f(m - 1.5 * s), f(m + 1.5 * s)
    return (f'<clipPath id="s"><path d="{h}"/></clipPath><path d="{h}" fill="{NAVY}" stroke="{BLUE}" stroke-width="10" stroke-linejoin="round"/>'
            f'<g clip-path="url(#s)"><path fill="{BLUE}" d="{path(px, hi)}{path(px[::-1], lo[::-1], False)}Z"/><path fill="none" stroke="#fff" stroke-width="13" d="{path(px, f(m))}"/></g>'
            + "".join(dot(14 + 172 * a, f(b), 17, ORANGE, NAVY, 5) for a, b in zip(X, y)))
def svg(b, w=200, h=200): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">{b}</svg>'
def full(dark=False):
    c = "#fff" if dark else NAVY; t1, w1 = text("lib", 225, 135, 100, "#7fb0ff" if dark else BLUE, "regular"); t2, w2 = text("Kriging", 225 + w1 + 7, 135, 100, c)
    return svg(icon() + t1 + t2, int(225 + w1 + w2 + 25))
for name, content in {"libkriging-icon": svg(icon()), "libkriging-icon-small": svg(small()), "libkriging": full(), "libkriging-dark": full(True)}.items():
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), name + ".svg"), "w") as fh:
        fh.write(content + "\n")
