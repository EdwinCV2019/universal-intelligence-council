# UIC v02 · candidata
[ZIP para Gemini](dist/UIC-v02-Gemini.zip?raw=true) · [Prueba guiada](pruebas/README.md) · [English](README.en.md) · [MIT](LICENSE)

Usa cinco perspectivas y consulta una referencia cuando la decisión lo justifica. Sin claves adicionales ni ejecutables en la distribución. No se ha medido el consumo. La carga selectiva depende del cliente.

## Uso rápido

`$uic ¿Qué opción conviene?` · `$uic eco` para una síntesis · `$uic profundo` para ampliar. Respuestas normalmente inferiores a 150 palabras, salvo riesgos o necesidad de precisión.

## Gemini personal
En [Gemini web](https://gemini.google.com/) abre Personalizar → Skills → Crear → Subir. Selecciona solo UIC-v02-Gemini.zip sin extraer. Guarda y selecciona uic con / o @ según la interfaz. Desactiva consejo al comparar. Para impedir el uso automático, desactiva también uic cuando termines. La instrucción de activación voluntaria no controla por sí sola al cliente. [Ayuda oficial](https://support.google.com/gemini/answer/17094296).

## ChatGPT y Codex
Si ya aparece UIC Adaptive en tus skills, selecciona esa entrada o escribe `$uic ayuda`. Para Codex local copia uic a .agents/skills/uic. Para migrar, retira la copia local anterior tras comprobar la nueva. No instales dos copias con el mismo nombre.

## Claude
Para Claude Code copia ports/claude-code/uic dentro de .claude/skills y usa /uic. Para Claude.ai comprime la carpeta uic de ports/claude-ai y súbela si tu cuenta admite skills.

## Mantenimiento
Edita solo los Markdown de uic. Desde la raíz ejecuta python3 tools/build.py para regenerar las copias y el ZIP. Python solo se usa al preparar distribuciones. Las pruebas se mantienen fuera de la skill. No subas datos privados ni respuestas personales a este repositorio público.
