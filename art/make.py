"""Draws the two profile headers: the Lorenz equations, as on ahmedberrada.com. Usage: python3 make.py Figtree-700.ttf Figtree-500.ttf"""
import base64, sys
from pathlib import Path
bold, medium = (base64.b64encode(Path(f).read_bytes()).decode() for f in sys.argv[1:3])
x, y, z, dt, points = -3.3564, 0.3627, 27.0, 0.006, []
for i in range(9000):
    def f(a, b, c): return 10 * (b - a), a * (28 - c) - b, a * b - 8 / 3 * c
    k1 = f(x, y, z); k2 = f(*(p + dt / 2 * k for p, k in zip((x, y, z), k1)))
    k3 = f(*(p + dt / 2 * k for p, k in zip((x, y, z), k2))); k4 = f(*(p + dt * k for p, k in zip((x, y, z), k3)))
    x, y, z = (p + dt / 6 * (a + 2 * b + 2 * c + d) for p, a, b, c, d in zip((x, y, z), k1, k2, k3, k4))
    if i > 600 and i % 3 == 0: points.append((900 + 14 * (0.86 * x + 0.5 * y) * 0.9, 372 - 7.4 * z))
line = "M" + "L".join(f"{a:.1f} {b:.1f}" for a, b in points)
for name, ink, soft in (("light", "#0a0a0a", "#555555"), ("dark", "#ffffff", "#b4b4b4")):
    Path(__file__).with_name(f"header-{name}.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 380" role="img" aria-label="Ahmed Berrada, software and AI engineer, Paris">
<style>
@font-face {{ font-family: F; font-weight: 700; src: url(data:font/ttf;base64,{bold}); }}
@font-face {{ font-family: F; font-weight: 500; src: url(data:font/ttf;base64,{medium}); }}
text {{ font-family: F, sans-serif; }}
path {{ stroke-dasharray: 1; animation: d 14s linear both; }}
@keyframes d {{ from {{ stroke-dashoffset: 1; }} to {{ stroke-dashoffset: 0; }} }}
@media (prefers-reduced-motion: reduce) {{ path {{ animation: none; }} }}
</style>
<path pathLength="1" d="{line}" fill="none" stroke="{ink}" stroke-width="0.8" stroke-opacity="0.75" stroke-linejoin="round"/>
<text x="0" y="186" font-size="76" font-weight="700" letter-spacing="-2.7" fill="{ink}">Ahmed Berrada</text>
<text x="3" y="232" font-size="26" font-weight="500" fill="{soft}">Software and AI engineer, Paris</text>
</svg>
''', encoding="utf8")
