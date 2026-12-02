"""Gera as animações do README (versões dark e light):

  method-*.svg  pipeline do método de desenvolvimento com agentes
  arch-*.svg    fluxo de duas reservas concorrentes na arquitetura do Luxclin
  stats-*.svg   números que contam até o valor
  stack-*.svg   ícones da stack entrando em sequência

Rodar: python3 assets/make_anims.py
Ícones: Simple Icons (CC0), em assets/icons/.
"""
import re
from pathlib import Path

OUT = Path(__file__).parent
THEMES = {
    "dark": dict(bg1="#0d1117", bg2="#161b22", panel="#161b22", line="#30363d", name="#f0f6fc", sub="#8b949e",
                 accent="#e5484d", accent2="#f2994a", ok="#3fb950", bad="#f85149", glow="#ffffff"),
    "light": dict(bg1="#ffffff", bg2="#f6f8fa", panel="#ffffff", line="#d0d7de", name="#1f2328", sub="#59636e",
                  accent="#c00000", accent2="#d9730d", ok="#1a7f37", bad="#cf222e", glow="#ffffff"),
}
FONT = "font-family:'Segoe UI',Ubuntu,'Helvetica Neue',Arial,sans-serif"
MONO = "font-family:ui-monospace,SFMono-Regular,'DejaVu Sans Mono',Menlo,Consolas,monospace"
REDUCED = "@media (prefers-reduced-motion: reduce){*{animation:none!important}}"


def frame(w, h, t, body, style, label):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{label}">
<title>{label}</title>
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t['bg1']}"/><stop offset="1" stop-color="{t['bg2']}"/></linearGradient>
  <linearGradient id="ac" x1="0" x2="1"><stop offset="0" stop-color="{t['accent']}"/><stop offset="1" stop-color="{t['accent2']}"/></linearGradient>
</defs>
<style>text{{{FONT}}} .mono{{{MONO}}} {style} {REDUCED}</style>
<rect width="{w}" height="{h}" rx="16" fill="url(#bg)"/>
<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="16" fill="none" stroke="{t['line']}"/>
{body}
</svg>
'''


# ---------------------------------------------------------------- método
def method(t):
    W, H, T = 1200, 300, 12
    xs = [120, 355, 590, 825, 1070]
    stages = [
        ("Tarefa", "refinada antes de", "virar código"),
        ("Plano", "dividido em", "checkpoints"),
        ("Implementação", "agente novo,", "contexto limpo"),
        None,  # portões
        ("Commit", "feito por", "uma pessoa"),
    ]
    # janelas (em %) em que cada etapa está ativa
    act = [(0, 12), (18, 32), (38, 52), (58, 76), (82, 96)]
    pos = [(0, 12), (18, 32), (38, 52), (58, 76), (82, 96)]
    css = [f"""
      .box{{fill:{t['panel']};stroke:{t['line']};stroke-width:2}}
      .tt{{font-size:22px;font-weight:700;fill:{t['name']}}}
      .ss{{font-size:16px;fill:{t['sub']}}}
      .trk{{stroke:{t['line']};stroke-width:3;stroke-dasharray:2 10;stroke-linecap:round}}
      .node{{fill:{t['line']}}}
      .tok{{animation:tok {T}s cubic-bezier(.6,0,.3,1) infinite}}
      .gate{{fill:{t['panel']};stroke:{t['line']};stroke-width:2;animation:gate {T}s infinite}}
      .gdot{{fill:{t['line']};animation:gdot {T}s infinite}}
      .g2{{animation-delay:.35s}}
      .badge{{opacity:0;animation:badge {T}s infinite}}
      .done{{opacity:0;animation:done {T}s infinite}}
      @keyframes gate{{0%,58%{{stroke:{t['line']}}}62%,96%{{stroke:{t['ok']}}}100%{{stroke:{t['line']}}}}}
      @keyframes gdot{{0%,60%{{fill:{t['line']}}}64%,96%{{fill:{t['ok']}}}100%{{fill:{t['line']}}}}}
      @keyframes badge{{0%,24%{{opacity:0;transform:translateY(6px)}}27%,96%{{opacity:1;transform:none}}100%{{opacity:0}}}}
      @keyframes done{{0%,86%{{opacity:0;transform:scale(.8)}}89%,96%{{opacity:1;transform:none}}100%{{opacity:0}}}}
    """]
    kf = []
    for i, (a, b) in enumerate(pos):
        kf.append(f"{a}%{{transform:translateX({xs[i] - xs[0]}px)}}{b}%{{transform:translateX({xs[i] - xs[0]}px)}}")
    css.append("@keyframes tok{" + "".join(kf) + f"97%{{opacity:1;transform:translateX({xs[-1] - xs[0]}px)}}"
               f"99%{{opacity:0;transform:translateX({xs[-1] - xs[0]}px)}}100%{{opacity:0;transform:none}}}}")
    for i, (a, b) in enumerate(act):
        css.append(f".h{i}{{animation:h{i} {T}s infinite}}@keyframes h{i}{{0%,{max(a - 2, 0)}%{{stroke:{t['line']}}}"
                   f"{a + 1}%,{b}%{{stroke:{t['accent']}}}{min(b + 3, 100)}%,100%{{stroke:{t['line']}}}}}")
    body = [f'<text x="40" y="44" style="font-size:15px;font-weight:700;letter-spacing:2px;fill:{t["sub"]}">'
            f'CADA CHECKPOINT PASSA POR ESTE CICLO</text>']
    body.append(f'<line class="trk" x1="{xs[0]}" y1="238" x2="{xs[-1]}" y2="238"/>')
    for i, x in enumerate(xs):
        body.append(f'<circle class="node" cx="{x}" cy="238" r="6"/>')
        if stages[i] is None:
            for j, (lbl, sub, y) in enumerate((("Revisão", "presa ao diff", 72), ("QA", "testes verdes", 140))):
                body.append(f'<rect class="gate h{i}{" g2" if j else ""}" x="{x - 100}" y="{y}" width="200" height="58" rx="12"/>')
                body.append(f'<circle class="gdot{" g2" if j else ""}" cx="{x - 76}" cy="{y + 29}" r="9"/>')
                body.append(f'<text class="tt" x="{x - 58}" y="{y + 26}" style="font-size:19px">{lbl}</text>')
                body.append(f'<text class="ss" x="{x - 58}" y="{y + 46}" style="font-size:14px">{sub}</text>')
            continue
        title, s1, s2 = stages[i]
        body.append(f'<rect class="box h{i}" x="{x - 100}" y="72" width="200" height="126" rx="14"/>')
        body.append(f'<text class="tt" x="{x}" y="118" text-anchor="middle">{title}</text>')
        body.append(f'<text class="ss" x="{x}" y="148" text-anchor="middle">{s1}</text>')
        body.append(f'<text class="ss" x="{x}" y="170" text-anchor="middle">{s2}</text>')
    body.append(f'<g class="badge"><rect x="{xs[1] - 58}" y="58" width="116" height="28" rx="14" fill="{t["ok"]}"/>'
                f'<text x="{xs[1]}" y="78" text-anchor="middle" style="font-size:14px;font-weight:700;fill:#fff">✓ aprovado</text></g>')
    body.append(f'<g class="done" style="transform-origin:{xs[4]}px 72px"><rect x="{xs[4] - 62}" y="58" width="124" height="28" rx="14" fill="url(#ac)"/>'
                f'<text x="{xs[4]}" y="78" text-anchor="middle" class="mono" style="font-size:14px;font-weight:700;fill:#fff">PRONTO</text></g>')
    body.append(f'<g class="tok"><rect x="{xs[0] - 15}" y="223" width="30" height="30" rx="8" fill="url(#ac)"/>'
                f'<path d="M{xs[0] - 6} 238 l4 4 l8 -9" stroke="#fff" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>')
    body.append(f'<text x="40" y="284" class="ss" style="font-size:15px">Os dois portões precisam estar verdes para a tarefa ser dada como pronta. Qualquer edição depois da aprovação apaga o verde.</text>')
    return frame(W, H, t, "\n".join(body), "".join(css),
                 "Ciclo do checkpoint: tarefa, plano, implementação, revisão e QA, commit humano")


# ---------------------------------------------------------------- arquitetura
def arch(t):
    W, H, T = 1200, 300, 9
    xs = [130, 430, 730, 1050]
    nodes = [("Navegador", "cliente da clínica"), ("Web + BFF", "token em cookie httpOnly"),
             ("API Laravel", "escopo por clínica"), ("PostgreSQL", "exclusion constraint GiST")]
    Y = 150
    css = f"""
      .box{{fill:{t['panel']};stroke:{t['line']};stroke-width:2}}
      .tt{{font-size:21px;font-weight:700;fill:{t['name']}}}
      .ss{{font-size:15px;fill:{t['sub']}}}
      .ln{{stroke:{t['line']};stroke-width:3}}
      .a{{animation:a {T}s cubic-bezier(.5,0,.5,1) infinite}}
      .b{{animation:b {T}s cubic-bezier(.5,0,.5,1) infinite}}
      .ok{{opacity:0;animation:ok {T}s infinite}}
      .no{{opacity:0;animation:no {T}s infinite}}
      .db{{animation:db {T}s infinite}}
      @keyframes a{{0%{{transform:translateX(0);opacity:0}}3%{{opacity:1}}32%,34%{{transform:translateX({xs[3] - xs[0] - 190}px);opacity:1}}36%,100%{{transform:translateX({xs[3] - xs[0] - 190}px);opacity:0}}}}
      @keyframes b{{0%,8%{{transform:translateX(0);opacity:0}}11%{{opacity:1}}40%{{transform:translateX({xs[3] - xs[0] - 230}px)}}42%{{transform:translateX({xs[3] - xs[0] - 244}px)}}44%{{transform:translateX({xs[3] - xs[0] - 230}px)}}46%{{transform:translateX({xs[3] - xs[0] - 244}px)}}48%,66%{{transform:translateX({xs[3] - xs[0] - 236}px);opacity:1}}74%,100%{{transform:translateX({xs[3] - xs[0] - 236}px);opacity:0}}}}
      @keyframes ok{{0%,30%{{opacity:0;transform:translateY(8px)}}34%,82%{{opacity:1;transform:none}}88%,100%{{opacity:0}}}}
      @keyframes no{{0%,40%{{opacity:0;transform:translateY(8px)}}44%,82%{{opacity:1;transform:none}}88%,100%{{opacity:0}}}}
      @keyframes db{{0%,39%{{stroke:{t['line']}}}41%,50%{{stroke:{t['bad']}}}56%,100%{{stroke:{t['line']}}}}}
    """
    body = [f'<text x="40" y="44" style="font-size:15px;font-weight:700;letter-spacing:2px;fill:{t["sub"]}">'
            f'DUAS RESERVAS DO MESMO HORÁRIO, AO MESMO TEMPO</text>']
    for i in range(3):
        body.append(f'<line class="ln" x1="{xs[i] + 100}" y1="{Y}" x2="{xs[i + 1] - 100}" y2="{Y}"/>')
        body.append(f'<path d="M{xs[i + 1] - 112} {Y - 7} l12 7 l-12 7z" fill="{t["line"]}"/>')
    body.append(f'<g class="a"><circle cx="{xs[0] + 110}" cy="{Y}" r="10" fill="{t["ok"]}"/></g>')
    body.append(f'<g class="b"><circle cx="{xs[0] + 110}" cy="{Y}" r="10" fill="{t["accent2"]}"/></g>')
    for i, (tt, ss) in enumerate(nodes):
        cls = "box db" if i == 3 else "box"
        body.append(f'<rect class="{cls}" x="{xs[i] - 100}" y="{Y - 50}" width="200" height="100" rx="14"/>')
        body.append(f'<text class="tt" x="{xs[i]}" y="{Y - 6}" text-anchor="middle">{tt}</text>')
        body.append(f'<text class="ss" x="{xs[i]}" y="{Y + 22}" text-anchor="middle">{ss}</text>')
    body.append(f'<g class="ok"><rect x="{xs[3] - 100}" y="{Y + 64}" width="200" height="32" rx="16" fill="{t["ok"]}"/>'
                f'<text x="{xs[3]}" y="{Y + 86}" text-anchor="middle" class="mono" style="font-size:15px;font-weight:700;fill:#fff">201 · reservado</text></g>')
    body.append(f'<g class="no"><rect x="{xs[3] - 100}" y="{Y + 104}" width="200" height="32" rx="16" fill="{t["bad"]}"/>'
                f'<text x="{xs[3]}" y="{Y + 126}" text-anchor="middle" class="mono" style="font-size:15px;font-weight:700;fill:#fff">409 · ocupado</text></g>')
    body.append(f'<text x="40" y="{Y + 92}" class="ss" style="font-size:16px">A primeira reserva passa.</text>')
    body.append(f'<text x="40" y="{Y + 116}" class="ss" style="font-size:16px">A segunda é recusada pelo próprio banco, mesmo que o código erre,</text>')
    body.append(f'<text x="40" y="{Y + 138}" class="ss" style="font-size:16px">e volta com sugestões de horário livre.</text>')
    return frame(W, H, t, "\n".join(body), css,
                 "Duas reservas concorrentes no Luxclin: uma recebe 201, a outra é recusada pelo banco com 409")


# ---------------------------------------------------------------- números
def fmt(v, dec=0):
    s = f"{v:,.{dec}f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return s


def stats(t):
    W, H = 1200, 170
    items = [(6770, "", "testes automatizados"), (95, "%", "de cobertura na API"),
             (1054, "", "commits no Luxclin"), (27, "", "decisões em ADRs")]
    N, DUR = 24, 1.6
    css = [f""".card{{fill:{t['panel']};stroke:{t['line']};stroke-width:2}}
      .num{{font-size:46px;font-weight:700;fill:url(#ac)}}
      .lab{{font-size:17px;fill:{t['sub']}}}
      .f{{opacity:0}}
      @keyframes flash{{0%,100%{{opacity:1}}}}
      @keyframes stay{{to{{opacity:1}}}}
      @keyframes rise{{from{{opacity:0;transform:translateY(10px)}}to{{opacity:1;transform:none}}}}
      .in{{animation:rise .6s ease-out both}}"""]
    body = []
    cw, gap, x0 = 270, 20, 30
    for k, (val, suf, lab) in enumerate(items):
        x = x0 + k * (cw + gap)
        body.append(f'<g class="in" style="animation-delay:{k * .12:.2f}s">')
        body.append(f'<rect class="card" x="{x}" y="25" width="{cw}" height="120" rx="14"/>')
        body.append(f'<rect x="{x}" y="25" width="6" height="120" rx="3" fill="url(#ac)"/>')
        cx = x + cw / 2
        for i in range(1, N + 1):
            p = i / N
            v = round(val * (1 - (1 - p) ** 3))
            delay = 0.3 + DUR * (i - 1) / N
            if i < N:
                st = f"animation:flash {DUR / N:.3f}s linear {delay:.3f}s"
            else:
                st = f"animation:stay .01s linear {delay:.3f}s forwards"
            body.append(f'<text class="num f" style="{st}" x="{cx}" y="95" text-anchor="middle">{fmt(v)}{suf}</text>')
        body.append(f'<text class="lab" x="{cx}" y="126" text-anchor="middle">{lab}</text></g>')
    return frame(W, H, t, "\n".join(body), "".join(css),
                 "6.770 testes automatizados, 95% de cobertura na API, 1.054 commits, 27 ADRs")


# ---------------------------------------------------------------- stack
STACK = [("php", "PHP", "#777BB4"), ("laravel", "Laravel", "#FF2D20"), ("typescript", "TypeScript", "#3178C6"),
         ("nextdotjs", "Next.js", None), ("react", "React", "#61DAFB"), ("expo", "Expo", None),
         ("python", "Python", "#3776AB"), ("fastapi", "FastAPI", "#009688"), ("postgresql", "PostgreSQL", "#4169E1"),
         ("redis", "Redis", "#FF4438"), ("docker", "Docker", "#2496ED"), ("githubactions", "GitHub Actions", "#2088FF")]


def stack(t):
    W, H, T = 1200, 170, 7
    cols, pw, ph, gx, gy = 6, 178, 54, 16, 18
    x0 = (W - (cols * pw + (cols - 1) * gx)) / 2
    css = f""".pill{{fill:{t['panel']};stroke:{t['line']};stroke-width:1.5}}
      .nm{{font-size:17px;font-weight:600;fill:{t['name']}}}
      .in{{animation:pop .5s cubic-bezier(.2,.9,.3,1.3) both}}
      @keyframes pop{{from{{opacity:0;transform:translateY(12px) scale(.96)}}to{{opacity:1;transform:none}}}}
      .sh{{animation:sh {T}s ease-in-out 1.6s infinite}}
      @keyframes sh{{0%{{transform:translateX(-300px)}}45%,100%{{transform:translateX({W + 300}px)}}}}"""
    defs = ['<clipPath id="pills">']
    body = []
    for i, (slug, name, color) in enumerate(STACK):
        r, c = divmod(i, cols)
        x, y = x0 + c * (pw + gx), 27 + r * (ph + gy)
        defs.append(f'<rect x="{x}" y="{y}" width="{pw}" height="{ph}" rx="12"/>')
        d = re.search(r' d="([^"]+)"', (OUT / "icons" / f"{slug}.svg").read_text()).group(1)
        fill = color or t["name"]
        body.append(f'<g class="in" style="animation-delay:{.15 + i * .07:.2f}s">'
                    f'<rect class="pill" x="{x}" y="{y}" width="{pw}" height="{ph}" rx="12"/>'
                    f'<g transform="translate({x + 16} {y + 15}) scale(1)"><path d="{d}" fill="{fill}"/></g>'
                    f'<text class="nm" x="{x + 52}" y="{y + 33}">{name}</text></g>')
    defs.append("</clipPath>"
                f'<linearGradient id="shg" x1="0" x2="1"><stop offset="0" stop-color="{t["glow"]}" stop-opacity="0"/>'
                f'<stop offset=".5" stop-color="{t["glow"]}" stop-opacity=".22"/><stop offset="1" stop-color="{t["glow"]}" stop-opacity="0"/></linearGradient>')
    body.append(f'<g clip-path="url(#pills)"><g transform="skewX(-20)"><rect class="sh" x="-200" y="0" width="200" height="{H}" fill="url(#shg)"/></g></g>')
    return frame(W, H, t, "<defs>" + "".join(defs) + "</defs>\n" + "\n".join(body), css,
                 "Stack: " + ", ".join(n for _, n, _ in STACK))


for fn in (method, arch, stats, stack):
    for name, theme in THEMES.items():
        p = OUT / f"{fn.__name__}-{name}.svg"
        p.write_text(fn(theme), encoding="utf-8")
        print(p.name, p.stat().st_size)
