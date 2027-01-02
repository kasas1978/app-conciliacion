# Guía Conciliación

PWA estática (sin servidor ni dependencias): `index.html` contiene toda la app,
`sw.js` es el service worker y `manifest.webmanifest` los datos de instalación.
Se publica en GitHub Pages (https://conciliacion.appsfas.com/) cada vez
que se fusiona algo en `main`. Más detalles en `LEEME.txt`.

## Reglas comunes (iguales en todos los repositorios; 25/12/2026)

### Cómo trabajar
- Responde en español, directo y sin tecnicismos. Sin preámbulos, sin contar los pasos y sin resumen final: solo el resultado y las dudas.
- Lee antes de escribir y no releas lo que no ha cambiado.
- Edita solo lo que cambia; no reescribas archivos enteros ni repitas código sin cambios.
- No decidas por tu cuenta: pregunta antes y da todas las opciones de una vez, con pros y contras.
- Si ves un error, un riesgo o una idea excesiva, dilo claramente.
- Prueba antes de dar algo por terminado. Si no puedes probarlo, dilo.

### Publicar
- `main` es lo publicado: GitHub Pages lo sube solo. No borres ni cambies `CNAME`.
- No subas ni fusiones nada en `main` sin confirmación expresa del propietario. Antes di repositorio y rama.
- En cada cambio de la app sube la versión y la caché (abajo se dice dónde); si no, no sale el aviso «Actualizar».
- Nunca guardes contraseñas ni tokens en el repositorio.
- El repositorio es público: en `CLAUDE.md`, `NOTAS.md` y los commits, ni datos personales ni nada de documentos internos.

### Botón atrás
- Desde cualquier menú, ventana o subpantalla vuelve a la pantalla anterior; nunca cierra la app.
- Solo se sale desde la pantalla de inicio y con un aviso. En web: `history.pushState` + `popstate`.

### Contenido
- No inventes nada. No resumas quitando cosas: explicación punto por punto, texto literal aparte y avisar de lo que no se incluya.
- Si cambia una norma, actualiza el texto literal y la explicación.

## Versión
- Sube `conciliacion-vN` en `sw.js` (se muestra al pie del menú principal). En `NOV.items`, solo lo nuevo de esa versión.

## Pruebas

Sirve la carpeta con `python3 -m http.server` y abre `index.html` con Playwright
(Chromium ya instalado). Comprueba que no hay errores en la consola ni avisos de
la Content-Security-Policy, y que las calculadoras y el contador de descansos
siguen funcionando.

## Lista de control (no repetir cotejos)
- Antes de decir que algo está bien, mal o pendiente, ejecuta `python3 control.py` y responde con eso. `CONTROL.md` dice qué se revisó, contra qué y cuándo.
- Revisa solo lo que el programa marque (texto cambiado, norma cambiada, sin revisar) o lo que alguien avise. No vuelvas a cotejar el resto ni pidas al propietario documentos ya usados.
- Después de cotejar un apartado cambiado: `python3 control.py --revisado CLAVE "qué se comprobó"`. Nunca lo apuntes sin haberlo comprobado. Si cambia el BOE, primero `leyes.json` y la explicación, y luego `--boe-revisado NORMA`.
- Ejecútalo antes de cada publicación. «Al día» significa sin cambios desde su revisión, no que sea imposible un error.

## No romper
- La Content-Security-Policy necesita `connect-src` con `'self'`, `https://docs.google.com` (buzón) y `https://kasas1978.goatcounter.com` (contadores).
- `pantalla_calc`: no cambies el orden de las tres primeras calculadoras (`pasarALactancia()` usa el índice 2). Las nuevas van al final.
- Bajas: rige la Instrucción 1/2013 con los cambios de la 35/2016 y la 77/2018. No vuelvas al texto de 2013.
- Descansos por guardia «on call» activada: 7.c y 8.b, no 8.c (la tabla del Anexo I tiene una errata).
- Son «asuntos particulares»; «asuntos propios» es solo la licencia sin sueldo.
- Buscador: para afinar, añade sinónimos o `data-keywords`; no toques los puntos.
- RDL 42/2026: ya se aplica a los militares (criterio DIGENPER 17/12/2026). Cuando cambie la Orden DEF/253/2015, revisa `AVISO_RDL`, el desplegable y las frases «aún no se ha modificado».
- `leyes.json`: `om76` está también en la app Vacantes y `om51` en Compensación. Si cambian, actualiza las dos.
- `.well-known/assetlinks.json` tiene la huella vacía a propósito (la app no está en Google Play). No inventes huellas ni copies las de Residencias.
- Si cambia qué datos recoge la app, actualiza `privacidad.html`.

## Detalle
`NOTAS.md`: buzón, calculadoras, calendario, contadores, Google Play, RDL 42/2026, buscador, bajas y texto de las normas. Lee solo el apartado que vayas a tocar y apunta ahí los cambios de cada versión, no aquí.
