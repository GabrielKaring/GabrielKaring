"""Gera assets/header-dark.svg e assets/header-light.svg (cabeçalho animado do perfil).

Rodar: python3 assets/make_header.py
"""
from pathlib import Path

PHRASES = [
    "Full-stack no SeuConte",
    "Criador do Luxclin",
    "Automação de fluxo no GitHub",
    "Desenvolvimento com agentes de IA",
]
W, H = 1200, 250
CHAR = 17.0          # largura forçada de cada caractere da linha digitada (textLength)
CYCLE = 4.0          # segundos por frase
TOTAL = CYCLE * len(PHRASES)
X0, Y_TYPE = 112, 182

THEMES = {
    "dark": dict(bg1="#0d1117", bg2="#161b22", name="#f0f6fc", sub="#8b949e", accent="#e5484d",
                 accent2="#f2994a", type="#c9d1d9", grid="#21262d"),
    "light": dict(bg1="#ffffff", bg2="#f6f8fa", name="#1f2328", sub="#59636e", accent="#c00000",
                  accent2="#d9730d", type="#1f2328", grid="#eaeef2"),
}


def svg(t):
    type_pct = 1.4 / TOTAL * 100      # digitando
    hold_pct = 3.3 / TOTAL * 100      # fim da pausa
    erase_pct = 3.7 / TOTAL * 100     # apagado
    css_phr = []
    clips = []
    texts = []
    for i, p in enumerate(PHRASES):
        w = len(p) * CHAR
        clips.append(f'<clipPath id="c{i}"><rect class="r{i}" x="{X0}" y="{Y_TYPE - 30}" width="{w:.0f}" height="42"/></clipPath>')
        texts.append(f'<text clip-path="url(#c{i})" x="{X0}" y="{Y_TYPE}" textLength="{w:.0f}" '
                     f'lengthAdjust="spacingAndGlyphs" class="type">{p}</text>')
        css_phr.append(
            f".r{i}{{transform-box:fill-box;transform-origin:left;transform:scaleX(0);"
            f"animation:k{i} {TOTAL:.0f}s steps(1,end) infinite}}"
        )
        # keyframes com degraus: um caractere por passo
        n = len(p)
        start = i * CYCLE / TOTAL * 100
        frames = [f"0%{{transform:scaleX(0)}}"]
        for c in range(1, n + 1):
            pct = start + type_pct * c / n
            frames.append(f"{pct:.3f}%{{transform:scaleX({c / n:.4f})}}")
        frames.append(f"{start + hold_pct:.3f}%{{transform:scaleX(1)}}")
        for c in range(n - 1, -1, -1):
            pct = start + hold_pct + (erase_pct - hold_pct) * (n - c) / n
            frames.append(f"{pct:.3f}%{{transform:scaleX({c / n:.4f})}}")
        frames.append("100%{transform:scaleX(0)}")
        css_phr.append(f"@keyframes k{i}{{{''.join(frames)}}}")

    dots = "".join(
        f'<circle class="dot" style="animation-delay:-{i * 0.9:.1f}s" cx="{860 + (i % 5) * 62}" cy="{48 + (i // 5) * 52}" r="4"/>'
        for i in range(15)
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Gabriel Karing — {', '.join(PHRASES)}">
<title>Gabriel Karing</title>
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t['bg1']}"/><stop offset="1" stop-color="{t['bg2']}"/></linearGradient>
  <linearGradient id="ac" x1="0" x2="1"><stop offset="0" stop-color="{t['accent']}"/><stop offset="1" stop-color="{t['accent2']}"/></linearGradient>
  {''.join(clips)}
</defs>
<style>
  text{{font-family:'Segoe UI',Ubuntu,'Helvetica Neue',Arial,sans-serif}}
  .name{{font-size:58px;font-weight:700;fill:{t['name']}}}
  .sub{{font-size:22px;fill:{t['sub']}}}
  .type{{font-family:ui-monospace,SFMono-Regular,'DejaVu Sans Mono',Menlo,Consolas,monospace;font-size:28px;fill:{t['type']}}}
  .prompt{{font-family:ui-monospace,SFMono-Regular,'DejaVu Sans Mono',Menlo,Consolas,monospace;font-size:28px;font-weight:700;fill:url(#ac)}}
  .bar{{transform-box:fill-box;transform-origin:left;animation:grow 1.2s cubic-bezier(.2,.8,.2,1) both}}
  @keyframes grow{{from{{transform:scaleX(0)}}to{{transform:scaleX(1)}}}}
  .in{{animation:rise .9s ease-out both}}
  .in2{{animation:rise .9s .25s ease-out both}}
  @keyframes rise{{from{{opacity:0;transform:translateY(12px)}}to{{opacity:1;transform:none}}}}
  .dot{{fill:{t['accent']};opacity:.15;animation:pulse 3.6s ease-in-out infinite}}
  @keyframes pulse{{0%,100%{{opacity:.10}}50%{{opacity:.55}}}}
  {''.join(css_phr)}
  @media (prefers-reduced-motion: reduce){{*{{animation:none!important}}}}
</style>
<rect width="{W}" height="{H}" rx="18" fill="url(#bg)"/>
<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="18" fill="none" stroke="{t['grid']}"/>
{dots}
<rect class="bar" x="72" y="44" width="8" height="160" rx="4" fill="url(#ac)"/>
<g class="in"><text class="name" x="110" y="98">Gabriel Karing</text></g>
<g class="in2"><text class="sub" x="112" y="134">Engenharia de Software · Laravel · Next.js · React Native · FastAPI</text></g>
<text class="prompt" x="{X0 - 2}" y="{Y_TYPE}" text-anchor="end">›</text>
{''.join(texts)}
</svg>
'''


out = Path(__file__).parent
for name, theme in THEMES.items():
    (out / f"header-{name}.svg").write_text(svg(theme), encoding="utf-8")
    print(out / f"header-{name}.svg")
