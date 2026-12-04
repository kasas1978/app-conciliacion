# Guía Conciliación

PWA estática (sin servidor ni dependencias): `index.html` contiene toda la app,
`sw.js` es el service worker y `manifest.webmanifest` los datos de instalación.
Se publica en GitHub Pages (https://conciliacion.appsfas.com/) cada vez
que se fusiona algo en `main`. Más detalles en `LEEME.txt`.

## Instrucciones del propietario

- Responde siempre en castellano y con explicaciones sencillas, sin tecnicismos.
- Cuando termines un cambio y lo hayas probado, crea la pull request hacia `main`
  y **fusiónala tú** sin esperar a que te lo pida. Después confirma que se ha
  fusionado.
- Si las pruebas fallan o el cambio es dudoso, no fusiones: explica el problema
  y pregunta.
- Siempre que cambie el contenido de la app, sube la versión en `sw.js`
  (`conciliacion-vN` → `vN+1`). La versión se muestra al pie del menú
  principal.
- No borres ni cambies el archivo `CNAME`.

## Pruebas

Sirve la carpeta con `python3 -m http.server` y abre `index.html` con Playwright
(Chromium ya instalado). Comprueba que no hay errores en la consola ni avisos de
la Content-Security-Policy, y que las calculadoras y el contador de descansos
siguen funcionando.

## Buzón «Pregúntanos» (04/12/2026, conciliacion-v28)
Bloque al final de index.html (clases `bzaj-`): botón flotante «💬 Pregúntanos» abajo a la derecha y ventana con el formulario.
Envía por fetch no-cors al formulario de Google común a las apps (cuenta de Gmail aparte del propietario):
`https://docs.google.com/forms/d/e/1FAIpQLSc4XzfWEud9PoLEq25ov28etiHOUCStXFGeSAMMOui0YPuqNQ/formResponse`
con `entry.372053091` = «Guía Conciliación», `entry.2126165734` = pregunta, `entry.192458388` = correo opcional.
La Content-Security-Policy necesita `connect-src 'self' https://docs.google.com`: no la quites o el buzón deja de enviar.
`window.abrirBuzon(texto)` abre la ventana con la pregunta ya escrita.

## Herramientas añadidas en v30 (05/12/2026)
- Pantallas nuevas: `pantalla_quien` («¿Qué me corresponde?», reglas en `calcQuien()` y `QM_SIT`), `pantalla_modelos` (borradores, `MS_TIPOS`) y `pantalla_glosario`.
- Calculadoras nuevas en `pantalla_calc` (van al final; `pasarALactancia()` usa el índice 2, no cambies el orden de las tres primeras): plazo de respuesta (`calcPlazo`), vacaciones y AP proporcionales (`calcProporcional`), excedencia por cuidado (`calcExcedencia`).
- Calendario: `eventosCal[clave]` + `descargarICS(clave, nombre)`. Copia del contador: `exportarDescansos()` / `importarDescansos()`.
- Botón «Compartir» de la cabecera: `compartirPantalla()`. Días por antigüedad: `diasVacaciones()` y `diasAP()`.
- Cabecera con el degradado común (#7e22ce → #f97316) y theme_color #7e22ce. Fuente de contenido: Guía de Conciliación de noviembre de 2026 (en el Drive del propietario).
