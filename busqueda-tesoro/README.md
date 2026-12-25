# Búsqueda del tesoro navideña

Juego para la familia en Navidad 2026. Los equipos buscan personajes impresos escondidos por la casa;
cada personaje vale puntos. Hay pistas (verdaderas y falsas), cadenas de pistas, piezas marcadas que restan
y tarjetas de ruleta (robo, doble, mala suerte, nada).

## Personajes y puntos

| Personaje | Puntos |
|---|---|
| Galleta de jengibre | 1 |
| Bastón de caramelo | 3 |
| Esfera | 3 |
| Reno | 5 |
| Muñeco de nieve | 5 |
| Duende | 10 |
| Santa | 15 |
| Duende travieso | 20 |

Las cantidades y reglas completas están en la última hoja de `imprimibles/hojas-para-recortar.pdf` ("Solo organizadores").

## Qué hay en cada carpeta

- **`paginas/`**: se abren con doble clic en el navegador y se proyectan en la tele.
  - `ruleta.html`: las dos ruletas del juego (qué pasa y qué pieza).
  - `cronometro.html`: cronómetro navideño para la ronda.
  - `conteo-final.html`: conteo de puntos por equipo al final, con piezas marcadas y efectos de la ruleta.
  - `personajes.html`: lienzo con los diseños de todos los personajes.
  - `diseno-tarjetas-de-pistas.html`: vista del diseño de las tarjetas de pistas.
- **`imprimibles/`**: PDF tamaño carta listos para imprimir y recortar.
  - `hojas-para-recortar.pdf`: portada, 8 hojas de piezas y tarjetas de ruleta, y la hoja "Solo organizadores".
  - `tarjetas-de-pistas.pdf`: las 15 pistas definitivas.
  - `propuesta-tarjetas-de-pistas.pdf` y `pistas-ejemplo.pdf`: borradores y ejemplos de pistas.
- **`personajes/`**: SVG de cada personaje (`personaje-*`), la pieza con marco y puntos (`pieza-*`),
  sus versiones marcadas (`*-marcado` / `*-marcada`), la tarjeta de ruleta y la rueda.
- **`generadores/`**: scripts de Python que produjeron las páginas y los PDF.

## Reglas que se acordaron

- Una pieza marcada (detalle de color azul en el dibujo) resta su propio valor. El duende travieso nunca va marcado.
- Robo y mala suerte solo afectan piezas normales. Doble duplica todas las piezas de ese tipo del equipo.
- Cualquier personaje puede firmar cualquier pista; solo la hoja de organizadores dice cuáles son falsas.

## Regenerar

```bash
# Páginas que incrustan los personajes (desde la raíz del repo)
python3 busqueda-tesoro/generadores/ruleta-build.py busqueda-tesoro/generadores/ruleta-tpl.html busqueda-tesoro/paginas/ruleta.html
python3 busqueda-tesoro/generadores/conteo/build.py busqueda-tesoro/generadores/conteo/conteo-tpl.html busqueda-tesoro/paginas/conteo-final.html
python3 busqueda-tesoro/generadores/cronometro/build.py busqueda-tesoro/generadores/cronometro/tpl.html busqueda-tesoro/paginas/cronometro.html
```

`make.py` genera los SVG de personajes, `sheets.py` arma el PDF para recortar (usa `cairosvg` y `pypdf`)
y `pistas/pistas.py` las tarjetas de pistas desde `pistas-definitivas.json`. Estos se escribieron para un
entorno de trabajo puntual, así que `sheets.py` y `board.py` todavía tienen rutas absolutas que hay que ajustar antes de correrlos.

## También existe

Se publicaron en Claude dos resúmenes que no están aquí como archivo: el póster para participantes y la guía para organizadores.
