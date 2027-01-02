# Guía Conciliación: notas

Detalle e historial de versiones. No hace falta leerlo entero: busca el apartado de lo que vayas a tocar.

## Buzón «Pregúntanos» (04/12/2026, conciliacion-v28)
Bloque al final de index.html (clases `bzaj-`): botón flotante «💬 Pregúntanos» abajo a la derecha y ventana con el formulario.
Envía por fetch no-cors al formulario de Google común a las apps (cuenta de Gmail aparte del propietario):
`https://docs.google.com/forms/d/e/1FAIpQLSc4XzfWEud9PoLEq25ov28etiHOUCStXFGeSAMMOui0YPuqNQ/formResponse`
con `entry.372053091` = «Guía Conciliación», `entry.2126165734` = pregunta, `entry.192458388` = correo opcional.
Cola de reenvío (conciliacion-v42): si no hay conexión o falla el envío, la pregunta se guarda en `localStorage` (`bzajCola`, máximo 20) y se envía sola al volver la conexión.
La Content-Security-Policy necesita `connect-src 'self' https://docs.google.com`: no la quites o el buzón deja de enviar.
`window.abrirBuzon(texto)` abre la ventana con la pregunta ya escrita.

## Herramientas añadidas en v30 (05/12/2026)
- Pantallas nuevas: `pantalla_quien` («¿Qué me corresponde?», reglas en `calcQuien()` y `QM_SIT`), `pantalla_modelos` (borradores, `MS_TIPOS`) y `pantalla_glosario`.
- Calculadoras nuevas en `pantalla_calc` (van al final; `pasarALactancia()` usa el índice 2, no cambies el orden de las tres primeras): plazo de respuesta (`calcPlazo`), vacaciones y AP proporcionales (`calcProporcional`), excedencia por cuidado (`calcExcedencia`).
- Calendario: `eventosCal[clave]` + `descargarICS(clave, nombre)`. Copia del contador: `exportarDescansos()` / `importarDescansos()`.
- Botón «Compartir» de la cabecera: `compartirPantalla()`. Días por antigüedad: `diasVacaciones()` y `diasAP()`.
- Cabecera con el degradado común (#7e22ce → #f97316) y theme_color #7e22ce. Fuente de contenido: Guía de Conciliación de diciembre de 2026.

## Cambios v31 (05/12/2026)
- Calculadora de fallecimiento/enfermedad: `cfGrado` tiene varias opciones con el mismo valor (`1`, `2`, `conviviente`, `no` = 3er grado o más).
- `irACalc(idBoton)` abre una calculadora concreta; `recordatorioEnero()` descarga el .ics del 31 de enero (botón `btnRecordatorio` de la calculadora de antigüedad).
- `MS_TIPOS`: el 6º elemento, si existe, sustituye al destinatario (excedencia → Subsecretario de Defensa).
- Numeración de las pantallas 8 y 10 igualada a la de la guía. Los 6 días se llaman siempre «asuntos particulares»; «asuntos propios» es solo la licencia sin sueldo.
- v34: apartado «Si te dan la baja» en la pantalla 3 y modelo de parte de baja, según la Instrucción 1/2013 de la **Subsecretaría** de Defensa (no SEDEF). Las orientaciones del ET de descansos no están en BOE ni BOD; la tabla de su Anexo I (orientaciones de marzo de 2017, cotejadas enteras en v36) remite por error al 8.c para las guardias «on call» activadas: lo correcto (texto del cuerpo) es 7.c y, si hay activación, 8.b.

## Contador GoatCounter (v47)
`kasas1978.goatcounter.com`: visitas `/conciliacion` y evento `instalacion-conciliacion` (una vez, `localStorage` `gcInstalada`). No cuenta los dispositivos con `noContar`.

## Contadores visibles (conciliacion-v48)
Al pie de la app, el elemento `#vis` muestra «👁 N visitas · 📲 M instalaciones» leyendo `kasas1978.goatcounter.com/counter/<ruta>.json` (visitas = la ruta de la app; instalaciones = el evento `instalacion-<app>`). Necesita activar en GoatCounter > Settings «Allow adding visitor counts on your website». Los últimos números se guardan en `localStorage` (`gcVisitas`, `gcInst`) y no se muestra nada si falla. Leer el contador no suma visitas, así que la exclusión `noContar` no cambia. La Content-Security-Policy necesita `connect-src` con `https://kasas1978.goatcounter.com`: no la quites.

## Preparación para Google Play (conciliacion-v57, 16/12/2026)
- `privacidad.html`: política de privacidad (la pide Play), enlazada desde «Marco Legal y Aviso». Si cambias qué datos recoge la app, actualízala.
- `.well-known/assetlinks.json`: lleva el paquete `com.guiaconciliacion.app` y **`sha256_cert_fingerprints` vacío a propósito**: a 20/12/2026 Conciliación no está en Google Play (solo Residencias). Mientras no se publique en Play, no molesta a nadie. No inventar huellas ni copiar las de Residencias (cada app tiene su clave).
- Cuando se suba a Play (hecho así en Residencias, 20/12/2026): Play Console › la app › *Firma de apps* (Integridad de la app) › «Clave de firma de la app». Copiar la **SHA-256 de la «Clave clásica»** (imprescindible: es la que comprueban hoy los móviles) y, si se quiere, la SHA-256 de la «Clave de criptografía poscuántica» (beta, no estorba). Las SHA-1 no hacen falta. Si la huella de la clave de subida (PWABuilder) es distinta, añadirla también. Validar el JSON, publicar y comprobar que `https://conciliacion.appsfas.com/.well-known/assetlinks.json` las sirve. Si un tester ve la barra del navegador, que desinstale y reinstale (Android guarda la comprobación en caché).
- `play/`: icono 512, gráfico de función 1024×500 y 3 capturas 780×1560 (Play exige proporción máxima 2:1; las de `screenshots/` miden 780×1688).

## Aviso del RDL 42/2026 (conciliacion-v67, 20/12/2026)
- En el menú, `<details id="avisoRdl">`: cerrado solo se ve el titular y «Ver qué cambia».
- `notaRdl()` ya no existe (v91): las calculadoras dan directamente los días del criterio.
- Ventana de novedades: `NOV.items` lleva solo lo nuevo de cada versión (antes acumulaba 14 puntos).

## Buscador del menú (conciliacion-v68, 20/12/2026)
- `terminosBusqueda()` devuelve grupos: cada palabra útil (sin `PALABRAS_VACIAS`) se busca por su raíz (`raiz()`) o por sus alternativas de `SINONIMOS` (muerte → fallec/duelo, caso → matrimonio/boda, familiares, hospital, sueldo, mudanza, examen…). `cumple(texto, grupos)`: todas las palabras, cualquier alternativa.
- Los resultados se ordenan por puntos (palabras clave del botón 3, título de apartado 2, texto 1; frase exacta +5; con faltas, la puntuación de MiniSearch) moviendo los botones de `#listaMenu`; sin búsqueda vuelve el orden original.
- Si ningún apartado coincide pero sí el aviso del RDL (eutanasia, paliativos…), se despliega `#avisoRdl`. Si no hay nada, `#msgSinResultados` ofrece «Pregúntanos» con el texto buscado.
- Batería de 42 frases en la prueba: el apartado esperado sale entre los 3 primeros en 42 (antes 16). Para afinar, mejor añadir sinónimos o palabras clave (`data-keywords`) que tocar los puntos.
- Mientras hay búsqueda (v71-v72), `#calculadoraGlobal`, el botón de Telegram (`.tgx`) y `#avisoRdl` llevan la clase `oculto-busqueda` (el aviso se ve si coincide). En pruebas con Playwright, toca el buscador antes de escribir: sin un toque el navegador no activa el control del botón atrás y la ✕ abre «¿Salir de la aplicación?» (solo pasa en la prueba).

## Sueldo de baja (conciliacion-v74, 22/12/2026)
- La Instrucción 1/2013 (bajas) está modificada por la **Instrucción 77/2018** (BOD 241, 12/12/2018): 100 % del sueldo en todas las bajas, recaída en menos de 6 meses y residencia fuera del domicilio solo en España, con permiso del jefe e informe de la Sanidad Militar. No vuelvas al texto de 2013.
- También la modificó la **Instrucción 35/2016** (BOD 108, 03/06/2016), añadida en v75: disposición adicional 3ª (en activo pendiente de destino: decide el Delegado o Subdelegado de Defensa o el jefe de la unidad de dependencia; la baja cuenta desde la fecha del informe médico) y casilla de recaída en el informe.

## Texto de las normas (conciliacion-v80, 23/12/2026)
- `leyes.json`: texto literal de 11 normas del BOE, cotejado con su API oficial. Formato: `{id, g (grupo), t (título), s (de qué va), f (id del BOE), v (última actualización), todo (¿entera?), a: [[ancla, título, html, capítulo]]}`. Las normas del Anexo I de la Orden DEF/253/2015 son `ani~1` a `ani~12`.
- `normas.js`: visor en ventana (`<dialog id="ajn">`). Cualquier elemento con `data-ley="o253/a5"` abre ese artículo; `verNorma(ref, busqueda)` hace lo mismo desde código. Pantalla `pantalla_normas` con la lista.
- Los artículos de las líneas `.fuente` llevan enlace `data-ley`. Si añades un apartado, enlaza también sus artículos.
- Si el BOE modifica una norma, hay que actualizar `leyes.json` además de la explicación. Regla del propietario: no resumir quitando cosas; texto literal completo aparte y avisar de lo que no se incluya (las orientaciones del ET no están en el BOE).
- v81: añadida la OM 76/2011 completa (`om76`, del BOD; el campo `pdf` cambia el enlace del visor). Es copia de la de la app Vacantes: si cambia, actualiza las dos. El art. 19 está copiado de la guía oficial porque falta el BOD de la OM 12/2013.
- v82: `om66` (OM 66/2016 completa, **derogada**: 66/2016 → 35/2019 → 6/2022 → 51/2023) porque la cita el art. 13 de la Orden DEF/253/2015, y `om51` (solo áreas geográficas de la OM 51/2023, la vigente; copia de la app Compensación, actualiza las dos). El PDF de la 66/2016 está en la web del INVIED con la letra codificada: cotejada carácter a carácter.
- v83: `crit` = los criterios de DIGENPER que cita la guía (nueve; diez desde la v91, con el del 17/12/2026) (copiados de la guía; los de 23/04/2019 y 08/07/2026 la guía los parafrasea). El campo `src` sustituye la frase de procedencia del visor. Con cada guía nueva, revisa si hay criterios nuevos.

## Aviso RDL 42/2026 convalidado (conciliacion-v84, 23/12/2026)
- Texto único: constante `AVISO_RDL` en `index.html`; rellena todos los `.txt-aviso-rdl` (inicio y fichas/calculadoras de fallecimiento y nacimiento). Con `''` desaparece de todas partes.
- El desplegable «Ver qué cambia» y las notas `notaRdl()` van aparte: revisarlos también cuando salga la orden de Defensa.
- v87 (28/12/2026): desplegable cotejado con el BOE (BOE-A-2026-24700, art. 2.º, comparado con la redacción anterior de los art. 48 y 49 del EBEP; convalidación BOE-A-2026-27039). No se detalla lo del Estatuto de los Trabajadores.
- Discapacidad y parto múltiple: ver la v91.

## Licencia por estudios (conciliacion-v85, 28/12/2026)
- El 6.2 recoge todos los puntos de los artículos 17, 19 y 24 de la Orden DEF/253/2015. No volver a resumirlo.

## Cotejo completo con las normas y la guía (conciliacion-v85, 28/12/2026)
- Apartados 1 a 12 comparados con `leyes.json` y con la guía de noviembre de 2026. Al editar, no vuelvas a quitar esos detalles.
- Silencio: positivo en permisos, reducciones y licencias (Orden DEF/253/2015, art. 23 y 24); **negativo a los 3 meses** en excedencias (RD 1111/2015, art. 45.3) y destinos (RD 456/2011, art. 31.3).
- Mudanza: «sin cambio de localidad de destino», no «misma localidad».
- Interrupción de vacaciones: el art. 5.7 no nombra la lactancia acumulada ni el riesgo en embarazo o lactancia; los añade la guía (pág. 18). La app lo dice así.
- Hijo con cáncer: lo que solo está en el RD 1148/2011 (Seguridad Social) va aparte y con aviso de confirmarlo en la unidad.
- Cotejados también calculadoras, «¿Qué me corresponde?», modelos, tabla del Anexo I, glosario y áreas geográficas (`om51` y `om76` son idénticas a las publicadas en Compensación y Vacantes).
- Orientaciones del ET (marzo de 2017): ya cotejadas enteras en la v36; ese texto no ha cambiado desde entonces. Directiva JEMAD 09/26, Resolución 430/03314/25 y OM 12/2013: la app solo recoge lo que dice la guía de noviembre de 2026, ya cotejada. No están pendientes: no volver a pedirlas al propietario; los originales solo servirían para ampliar.
- v86: bajas cotejadas con el texto de la Instrucción 1/2013 de la app Bajas FAS (`app-bajasmedicas`), sin contradicciones. El detalle vive allí: aquí solo lo básico y el enlace, no lo repitas. En el modelo de parte de baja se añadió el apartado quinto (contingencia profesional) y el aviso del código de diagnóstico del anexo II.

## Aviso del RDL 31/2026 (conciliacion-v89, 29/12/2026)
- En la ficha del cáncer (pantalla5). Cotejado entero con el BOE (BOE-A-2026-21872; convalidación BOE-A-2026-24292): no toca la Orden DEF/253/2015 ni el EBEP; cambia los art. 190 a 192 de la LGSS y el 37.6 del Estatuto de los Trabajadores. Es distinto del RDL 42/2026.
- Las bajas especiales (semana 39, menstruación, menopausia) de su art. 4 son solo para funcionarias civiles del ISFAS (art. 18 del RDLeg 1/2000), no para militares.
- Sin aclarar: si el militar conserva el sueldo íntegro cuando el otro cobra la prestación al 50 % a la vez (art. 16.2 de la Orden). La app dice que se pregunte en la unidad.
- Pensiones (viudedad, orfandad, terrorismo): fuera de la app a propósito.

## Lista de control (28/12/2026)
- `control.py` (igual en Conciliación y Compensación) compara cada apartado con la huella guardada en `control.json` y las fechas por artículo de la API del BOE. `CONTROL.md` se genera solo. No forma parte de la app: no va en `sw.js` ni necesita subir versión.
- Pantalla, función o norma nueva: el programa avisa de que no está en la lista. Añádela a `apartados` en `control.json` (o a `no_es_contenido` si es solo funcionamiento).
- No ve los cambios del BOD, de la guía ni de la web del INVIED: salen en «A mano».

## Licencias (conciliacion-v90, 01/01/2027)
- Fichas 6.1 y 6.2: el punto del disfrute lleva el texto literal del art. 24.5 de la Orden DEF/253/2015. En la 6.2 se quita el ejemplo de «una hora cada día», que no está en la norma.

## Guía de diciembre de 2026 (conciliacion-v91, 02/01/2027)
- Comparada palabra por palabra con la de noviembre. Todo lo nuevo viene del criterio de DIGENPER del 17/12/2026 (`crit/c261217`), que aplica a los militares la Ley 4/2026 y el RDL 42/2026. El propietario decidió ponerlo como dato principal; la Orden DEF/253/2015 sigue sin cambiar y la app lo avisa.
- Fallecimiento: 10 días (`cfGrado` índices 0-1) o 3/5. Los +2 por desplazamiento no se suman: la guía no aclara si siguen.
- Nacimiento y adopción: `semanaNueva` si la fecha es desde el 26/11/2026. `semanasAmpliacion()`: 1 semana por progenitor (2 si es monoparental) por discapacidad y por cada hijo a partir del segundo (guía, pág. 31).
- Lactancia acumulada: mínimo semana 17, o 28 en monoparentales (`clMono`).
- Sin aclarar en la guía: fecha de efecto en fallecimiento, las 13 semanas restantes de la norma 7ª y si en el cáncer sigue haciendo falta el ingreso de larga duración.
- Páginas citadas actualizadas a la edición de diciembre: desde la 25 se desplazan entre 1 y 4.
- Cuando cambie la Orden: `leyes.json`, `AVISO_RDL`, el desplegable y las frases «aún no se ha modificado».
