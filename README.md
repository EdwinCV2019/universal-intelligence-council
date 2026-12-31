# UIC Adaptive · 1.1.0-adaptive.1

[Descargar ZIP para Gemini](dist/UIC-Adaptive-Gemini.zip?raw=true) · [English](README.en.md) · [MIT](LICENSE)

Candidata experimental. Cinco perspectivas en una pasada y una referencia de profundización para casos relevantes. Sin claves API adicionales ni ejecutables. El consumo depende del cliente. La activación y la carga selectiva requieren prueba en el modelo elegido.

## Gemini web o móvil
1. Descarga solo **UIC-Adaptive-Gemini.zip** desde dist. Si GitHub abre la vista del archivo, usa Download raw file. No uses el ZIP de toda la rama.
2. En Gemini abre Personalizar → Skills o Habilidades → Añadir o Crear → Subir. Selecciona el ZIP sin extraer. Revisa los dos archivos y guarda.
3. En un chat escribe / o @ y selecciona consejo. Pide ayuda o escribe la consulta. Gemini puede seleccionar habilidades activas por contexto. Desactiva la habilidad para evitarlo y reactívala cuando la necesites.
4. Para uso en un espacio dedicado, crea un Nuevo Gem en la web llamado UIC Adaptive y pega [este texto completo](ports/gemini/Gem.txt) en Instrucciones. Guarda y abre el Gem. Es autocontenido, por lo que no reduce la carga de instrucciones por módulos. Usa una sola alternativa por prueba.

[Guía de Google](https://support.google.com/gemini/answer/17094296) · [Gems](https://support.google.com/gemini/answer/15146780)

## Otros clientes
Copia solo una variante en un proyecto limpio. Codex usa consejo en `.agents/skills/consejo` y `$consejo`. Claude Code usa ports/claude-code/consejo en `.claude/skills/consejo` y `/consejo`. Para Claude.ai comprime solo la carpeta consejo de ports/claude-ai. En todos los casos conserva references. No reemplaces la estable hasta validar.

## Verificación
Revisados cabeceras, referencia y contenido del ZIP. Los clientes no se han probado. No hay ahorro medido. Para comparar, usa sesiones nuevas sin otras variantes y registra modelo, activación, calidad y consumo disponible. No compartas datos privados.
