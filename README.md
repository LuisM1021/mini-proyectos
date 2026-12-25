# Mini proyectos

Cosas pequeñas hechas para un momento puntual: juegos, ruletas, imprimibles y prototipos rápidos.
Viven aquí para tenerlas siempre a la mano y poder reusarlas.

Este repo queda **fuera de la metodología del ecosistema de desarrollo**: no hay fases, sprints ni tablero.
Cada mini proyecto va en su propia carpeta con su README.

| Carpeta | Qué es | Fecha |
|---|---|---|
| [`busqueda-tesoro/`](busqueda-tesoro/) | Búsqueda del tesoro navideña en familia: personajes, piezas para recortar, tarjetas de pistas, ruleta, cronómetro y conteo final | Dic 2026 |
| [`intercambio/`](intercambio/) | Ruleta navideña en pantalla para el intercambio de regalos | Dic 2026 |

## Página maestra

`index.html` en la raíz es la portada: una tarjeta por proyecto con enlaces a sus páginas y PDF.
Con GitHub Pages activado (rama `main`, carpeta raíz) queda en https://luism1021.github.io/mini-proyectos/.

## Cómo usar las páginas

Todas las páginas son un solo archivo `.html` sin instalación: se abren con doble clic en el navegador.
Solo necesitan internet para cargar las fuentes; sin internet funcionan con la fuente del sistema.

## Agregar un mini proyecto nuevo

1. Crear una carpeta con nombre corto en minúsculas y guiones.
2. Dentro, un `README.md` con qué es, cómo abrirlo y qué imprimir.
3. Agregar una fila a la tabla de arriba.
4. Copiar una tarjeta `<article class="card">` en `index.html` y cambiarle los datos y enlaces.
