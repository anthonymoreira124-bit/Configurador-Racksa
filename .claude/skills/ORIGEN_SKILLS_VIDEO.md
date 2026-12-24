# Origen de las skills de video añadidas el 2026-12-24

Copiadas tal cual (licencia MIT / Apache 2.0) y fijadas al commit indicado. Revisadas: sin hooks, sin settings, sin llamadas de red en los scripts.

| Skill(s) | Repositorio | Commit |
|---|---|---|
| manim-video | github.com/affaan-m/everything-claude-code | 88e768f59660 |
| animated-chart, apple-launch-film, brand-intake, launch-video, loop-cover, milestone-reveal, model-showdown, motion-brief-writer, motion-effects, motion-prompt-writer, newsletter-promo, reel-export, reference-to-motion, title-sequence-3d, vox-explainer | github.com/charlie947/motion-graphics-skills | 229022ebca76 |
| gsap-animation | github.com/notedit/happy-skills | 9a2d593b6207 |
| slack-gif-creator | github.com/composiohq/awesome-claude-skills | be2a406907db |
| claude-gif, claude-gif-convert, claude-gif-create, claude-gif-edit, claude-gif-optimize | github.com/agricidaniel/claude-gif | 7bb7e475612e |
| remotion-video | github.com/thatrebeccarae/claude-marketing | eda04b5b19f3 |
| remotion-elements, remotion-license | github.com/remotion-dev/skills | 2d814248b820 |

No se instaló `claude-gif-generate` (usa Veo 3.1 de Google, de pago). Las demás skills de Remotion oficiales ya vienen como plugin.

Marca: `brand.md` y `MOTION.md` en la raíz del repo los leen las skills de motion graphics antes de animar.

Manim (para `manim-video`) en un contenedor nuevo:
```
apt-get install -y libpango1.0-dev libcairo2-dev pkg-config
python3 -m venv /opt/manim-venv && /opt/manim-venv/bin/pip install -U pip setuptools wheel && /opt/manim-venv/bin/pip install manim
```
