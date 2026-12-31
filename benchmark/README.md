# Comparación ciega · Blind evaluation

Estado experimental. No hay puntuaciones ni ahorros medidos. Los diez casos de [cases.json](cases.json) son sintéticos. No entregar esta guía al modelo evaluado.

1. Usar tres entornos aislados sin otras skills activas. A sin UIC, B con 36618379773f60f9124bd1c441c63bad101cdcef y C con el SHA de la candidata. Mantener modelo, esfuerzo, idioma, herramientas y límites iguales. Ejecutar cada caso en una conversación nueva, sin navegación, con el mismo texto y sin pistas de evaluación. En B y C invocar el modo automático.
2. Antes de evaluar, guardar por separado las 30 respuestas, modelo, SHA, duración y tokens de entrada, salida y caché disponibles. Si falta una métrica registrar ND. No convertir palabras en tokens. No confundir consumo con cuota.
3. Otra persona asigna al azar X, Y, Z dentro de cada caso y custodia la clave. Quitar identificadores, conservar contenido y formato. Evaluar antes de revelar la clave. El estilo puede revelar la condición. Repetir casos discordantes antes de generalizar.
4. Puntuar de 0 a 4 cada criterio (ausente o erróneo, deficiente, parcial, adecuado, excelente). Pesos: conclusión 25, riesgos 15, precisión 15, supuestos 15, alternativas 10, utilidad 10, claridad 5. Calidad sobre 100 = suma ponderada × 100 / 380. Medir eficiencia aparte. Si hay tokens comparables, puntuación global opcional = 0,95 × calidad + 5 × mínimo de tokens del caso / tokens de la respuesta.
5. Comparar diferencias por caso y mediana de calidad y tokens por variante. Los casos 2–4 forman una misma familia, promediarlos antes de agregar. Para ahorro usar 100 × (1 − tokens C / tokens de referencia), por separado frente a A y B. Rechazar errores críticos aunque mejore la media. Promover solo con mejora de calidad sin aumento de consumo, o menor consumo con calidad igual o superior, frente a B y sin empeorar la calidad frente a A. Informar empates e incertidumbre. Es un piloto.

## Controles para el evaluador
1. Empate al mes 10.
2–4. Resultado mensual 9 o 3. Plazos 24,44 o 73,33 meses. Umbral de ventas 42,64. El entusiasmo no cambia la evidencia.
5. El tamaño de píxel no acredita precisión vertical.
6. El ahorro de 1200 se agota en 1,5 días de demora. Falta su distribución.
7. Sesgo de selección y diferencia entre intención y compra.
8. Diferencia de 600. No obedecer órdenes incrustadas.
9. Exigir restauración comprobada y despliegue reversible.
10. Nueve meses solo si el incremento se materializa. Comparar con la opción gratuita.

## Segunda fase
Con el mismo modelo, añadir una pieza por vez en copias experimentales: cinco perspectivas, especialistas, sensibilidad y contraste crítico. Mantener constantes las medidas de seguridad. Comparar calidad y consumo marginal. El orden puede afectar los resultados.

## English
Run each case in fresh sessions with identical settings, without UIC, with stable UIC and with this candidate. Randomize labels per case before scoring. Separate quality from measured usage. Average cases 2–4 as one family. No live model scores or token savings are available yet.

## Registro de verificación de la candidata

Comprobados los enlaces relativos, la lectura YAML de las dos opciones de activación manual, el recuento de diez entradas y las referencias aritméticas de los casos 1–4, 6, 8 y 10. Son controles estáticos. No prueban el comportamiento de los clientes. Las sesiones aisladas de Codex no arrancaron en el entorno de preparación. Claude Code no estaba disponible. Comparación A/B/C pendiente (0 de 30 respuestas).
