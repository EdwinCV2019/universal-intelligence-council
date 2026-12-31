# UIC Adaptive · candidata 2
[ZIP para Gemini](dist/UIC-Adaptive-Gemini.zip?raw=true) · [Prueba guiada](pruebas/README.md) · [English](README.en.md) · [MIT](LICENSE)

Usa cinco perspectivas y consulta una referencia cuando la decisión lo justifica. Sin claves adicionales ni ejecutables en la distribución. No se ha medido el consumo. La carga selectiva depende del cliente.

## Gemini personal
En [Gemini web](https://gemini.google.com/) abre Personalizar → Skills → Crear → Subir. Selecciona solo UIC-Adaptive-Gemini.zip sin extraer. Guarda y selecciona consejo-adaptive con / o @ según la interfaz. Desactiva consejo al comparar. Para impedir el uso automático, desactiva también consejo-adaptive cuando termines. La instrucción de activación voluntaria no controla por sí sola al cliente. [Ayuda oficial](https://support.google.com/gemini/answer/17094296).

## ChatGPT y Codex
Si ya aparece UIC Adaptive en tus skills, selecciona esa entrada o escribe `$consejo-adaptive ayuda`. Para Codex local copia consejo-adaptive a .agents/skills/consejo-adaptive. La estable conserva el nombre consejo. No instales dos copias con el mismo nombre.

## Claude
Para Claude Code copia ports/claude-code/consejo-adaptive dentro de .claude/skills y usa /consejo-adaptive. Para Claude.ai comprime la carpeta consejo-adaptive de ports/claude-ai y súbela si tu cuenta admite skills.

## Mantenimiento
Edita solo los Markdown de consejo-adaptive. Desde la raíz ejecuta python3 tools/build.py para regenerar las copias y el ZIP. Python solo se usa al preparar distribuciones. Las pruebas se mantienen fuera de la skill. No subas datos privados ni respuestas personales a este repositorio público.
