# Ruleta del intercambio

Ruleta navideña en pantalla para el intercambio de regalos de Navidad 2026.
Se escriben los nombres de los participantes y se gira para ver a quién le toca dar o recibir.
Los nombres no vienen en el archivo: se escriben cada vez y el navegador los recuerda en ese equipo.

## Cómo usarla

Abrir `ruleta-intercambio.html` con doble clic en el navegador y proyectarla en la tele. No hay nada que imprimir.

## Regenerar

Usa los personajes de la búsqueda del tesoro:

```bash
python3 intercambio/generadores/build.py intercambio/generadores/tpl.html intercambio/ruleta-intercambio.html
```
