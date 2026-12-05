# Empleos a una milla · Woodstock

**[Abrir el listado para compartir](https://htmlpreview.github.io/?https://github.com/edlopezpm-ops/Madness/blob/add-woodstock-job-directory-2026-11-14/projects/woodstock-jobs/index.html)**

Directorio estático en español de vacantes cerca de **Highway 92 y Trickum Road, Woodstock, Georgia 30188**.

**Corte del 5 de diciembre de 2026 (America/New_York).** El listado contiene **5 vacantes de 4 empleadores** publicadas entre el **5 de noviembre y el 5 de diciembre**, inclusive. No se actualiza automáticamente.

## Criterio de inclusión

- La fecha es la de publicación de una vacante individual, no la de revisión o indexación.
- La ficha del empleador ofrecía postulación en el momento de la revisión. Cuando la fecha no aparecía en el portal, se contrastó con una fuente que enlaza a la misma oferta.
- Se excluyen anuncios sin fecha comprobable, fuera de la ventana de 30 días, vencidos, sin sucursal confirmada o que solo reciben solicitudes generales.
- El radio es de una milla en línea recta desde **34.08771251053, -84.484590489643**. Las distancias aproximadas se calculan con Haversine. Los puestos itinerantes declaran si pueden tener asignaciones fuera del radio.
- El pago se muestra solo si lo publicó el empleador. El listado no garantiza que la vacante siga disponible cuando se abra el enlace.

## Actualización

Actualizar la fecha de corte, la fecha y fuente de publicación de cada fila en `jobs.json`, y confirmar ubicación, vigencia y enlace del empleador. El generador rechaza anuncios de más de 30 días al corte, fechas futuras, vacantes sin fecha y ubicaciones fuera del radio.

```sh
python build.py
python -m unittest discover -s . -p 'test_*.py'
```

Commit de `jobs.json`, `index.html` y cualquier ajuste al generador o a la plantilla en este subdirectorio. Mantener la rama `add-woodstock-job-directory-2026-11-14` mientras se use su enlace público. La página incluye búsqueda, filtro por tipo, mapas, funciones de impresión y compartir, y se puede consultar sin JavaScript. `preview.jpg` es una imagen histórica del diseño inicial de noviembre, no una captura de las vacantes vigentes.

El generador incorpora la marca existente desde `../weekly-leverage/aekr-mark.png`. El HTML es autónomo y no recoge datos de quienes lo consultan. Los enlaces de postulación llevan a terceros.
