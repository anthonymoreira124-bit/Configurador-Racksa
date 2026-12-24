---
name: racksa-skills-video
description: Úsala antes de usar manim-video, el pack de motion graphics (motion-effects, animated-chart, milestone-reveal, vox-explainer, title-sequence-3d, reel-export...), gsap-animation o las skills de GIF en un video o pieza de Racksa Ecuador. Dice cómo aplicarlas bien.
---

# Cómo aplicar bien las skills de video en Racksa Ecuador

Lección del 2026-12-24: un demo hecho SOLO con Manim (rack dibujado con cajitas sobre fondo azul) a Anthony le pareció «horrible». La versión que sí funciona es la foto real con las líneas técnicas de Manim encima. Las skills son herramientas; el estilo lo pone Racksa.

## Regla de oro
1. **La base siempre es material real**: fotos y clips de obras de Racksa (banco de fotos, crudos), nítidos y grandes. Nunca dibujos planos, nunca recortes IA, nunca fondos teñidos.
2. **La skill va como capa encima**, no como el video entero.
3. **Titulares fuera de la foto**: en una banda azul profundo arriba (Anton grande + kicker dorado). Nunca encima de la parte importante de la foto.
4. Antes de animar, lee `brand.md` y `MOTION.md` (raíz del repo) y `publicidad/GUIA_VIDEO_FOTO.md` (carpeta del proyecto).
5. Reglas de marca de siempre: los 3 teléfonos, el correo y la web en el cierre oficial (navideño en diciembre); mapa de Ecuador por provincias cuando diga «A nivel nacional»; reutilizar música ya hecha; ≤25 s salvo explicativos con voz; formato nuevo cada vez; sin capacidades no aprobadas.

## Qué skill usar para qué
| Necesidad Racksa | Skill | Cómo usarla bien |
|---|---|---|
| Señalar partes del rack (puntal, viga, posición), cotas, flechas, carga que baja | **manim-video** | `MovingCameraScene` con la foto real como `ImageMobject` (alto 10 u). Mapea los píxeles de la foto a coordenadas, dibuja líneas doradas con glow (`Create`) y etiquetas doradas pequeñas. La cámara hace push-in y paneo. Plantilla: `publicidad/videos/exports/fuente_2026-12-24_manim_foto_real/` (foto.py + componer.py). |
| Contador «+500 clientes», «+20 años» | **milestone-reveal** / **animated-chart** | Encima de una foto real desenfocada o como tarjeta corta de 2-3 s dentro del reel; solo con cifras aprobadas. |
| Texto que se revela con máscara, transiciones finas, tarjetas | **motion-effects** / **gsap-animation** | Efecto puntual (1 por escena) sobre fotos reales, con colores de MOTION.md. |
| Apertura impactante de 2-3 s | **title-sequence-3d** | Solo como gancho inicial; después, fotos reales. |
| Explicativo con voz | **vox-explainer** | Como referencia de ritmo; el formato de Racksa sigue siendo el reel m² con fotos reales y voz ElevenLabs de Anthony. |
| Pasar un 4:5 a reel 9:16 | **reel-export** | Para revisar las zonas seguras y la codificación antes de entregar. |
| Convertir una referencia en un plan | **reference-to-motion** / **motion-brief-writer** | Para proponer la idea como TEXTO primero (Anthony aprueba antes de renderizar). |
| GIF del logo o de la firma de correo | **claude-gif-convert** / **claude-gif-optimize** | Desde un video ya aprobado; no inventar animaciones nuevas del logo. |

No usar: apple-launch-film, model-showdown, newsletter-promo, loop-cover ni slack-gif-creator (no encajan con el nicho industrial), salvo que Anthony lo pida.

## Manim en un contenedor nuevo
```
apt-get install -y libpango1.0-dev libcairo2-dev pkg-config
python3 -m venv /opt/manim-venv && /opt/manim-venv/bin/pip install -U pip setuptools wheel && /opt/manim-venv/bin/pip install manim
```
Fuentes: copiar Anton y Poppins a `~/.fonts` y ejecutar `fc-cache -f`. Un render de 17 s a 1080x1350 con foto tarda unos 3 min. Mantén la cámara dentro de la foto (centro y ≥ −5 + alto/2) para que no aparezcan bordes negros.

## Checklist antes de entregar
- ¿La foto se ve grande y nítida y es protagonista?
- ¿Cada texto se sostiene unos 3,4 s?
- ¿Hay como máximo un acento dorado por pantalla?
- ¿Termina con el cierre oficial y lleva el mapa si dice «a nivel nacional»?
