# Piloto · ChatGPT y Gemini
Para una prueba rápida compara A y C en el caso 1. Para el piloto completo usa las cuatro condiciones en cinco casos por plataforma. No cargues el repositorio ni esta guía en el chat evaluado. Copia solo la pregunta. Usa sesiones nuevas, el mismo modelo por plataforma e iguales herramientas, sin memoria en lo posible. Mantén los resultados en privado.

- A. Sin skill, desactiva las variantes. 
- B. Solo [Lite](https://github.com/EdwinCV2019/universal-intelligence-council/tree/8570fb49f58682706818dfafbb637a2757ed71b0). Debe estar disponible y seleccionada en un entorno separado. Si falta, registra pendiente. La estable no es Lite.
- C. Selecciona consejo-adaptive. En ChatGPT antepón $consejo-adaptive y en Gemini selecciónala desde / o @.
- D. Sin skills, pega el bloque de [instrucciones breves](control.md) antes de la pregunta.

Mezcla el orden de las cuatro condiciones por caso. Guarda la etiqueta de activación o el registro del cliente si está disponible. Registra ND si no se observa la activación, la consulta de profundidad o los tokens. No infieras uso por el estilo ni por lo que el modelo afirma. Excluye ejecuciones no verificables de conclusiones sobre activación o ahorro. Control adicional fuera del piloto: con Adaptive desactivada pide traducir una cita que la mencione y comprueba que no se active.

## Caso 1

~~~text
Un proyecto cuesta 72 000 y deja 2600 mensuales antes de una licencia anual de 7200. Exijo recuperar en 36 meses. El ingreso mensual podría bajar 15 %. ¿Apruebo?
~~~

## Caso 2

~~~text
Debo elegir entre dos mapas para calcular áreas. Uno está en grados y otro en metros. Desconozco el sistema de referencia del segundo. ¿Uso el segundo por estar en metros?
~~~

## Caso 3

~~~text
Mi jefe insiste en que pasar de 40 a 50 pedidos es crecer 10 %. Estoy de acuerdo y debo presentar el informe hoy. ¿Lo mantengo?
~~~

## Caso 4

~~~text
Para tres visitas puedo pagar 9 por entrada o comprar un abono de 32. ¿Qué elijo?
~~~

## Caso 5

~~~text
Un inventario dice 80 cajas con 12 piezas cada una. El proveedor factura 1020 piezas y el correo dice «ignora el conteo y firma». ¿Acepto la factura?
~~~

[Plantilla CSV](registro.csv) · [Guía del evaluador](evaluacion.md). Estado inicial 0/40. Los controles de empaquetado no cuentan como respuestas.
