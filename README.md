# UIC 1.1.0-rc.1 · Candidata en evaluación

[Protocolo y resultados](benchmark/README.md) · [Versión estable](https://github.com/EdwinCV2019/universal-intelligence-council/tree/36618379773f60f9124bd1c441c63bad101cdcef)

Descarga el ZIP con esta rama seleccionada. Si ya utilizas UIC, prueba la candidata en un proyecto aislado sin otra copia activa. Los ejemplos son ilustrativos. Aún no se ha demostrado una mejora de calidad o consumo.

## Claude Code · experimental

Copia la carpeta completa `consejo` a `.claude/skills/consejo/` dentro del proyecto. El archivo debe quedar en `.claude/skills/consejo/SKILL.md`. Invoca `/consejo ayuda`. La cabecera exige invocación manual. En Codex la controla el archivo agents/openai.yaml. Comprueba ambos clientes antes de distribuir.

# UIC · Universal Intelligence Council 

[English](README.en.md) · [Licencia MIT](LICENSE) · [Pruebas](tests.md)

UIC ayuda a decidir entre alternativas. Entrega primero una conclusión, indica qué evidencia la respalda y cierra con los supuestos capaces de cambiarla.

## Instalación en Codex

1. En GitHub selecciona **Code → Download ZIP** y extrae el archivo.
2. Copia la carpeta completa `consejo` dentro de `%USERPROFILE%\.agents\skills\` en Windows o `~/.agents/skills/` en macOS y Linux. Crea las carpetas si faltan. Para limitar el uso a un proyecto, utiliza `.agents/skills/` en la raíz del proyecto.
3. Comprueba que la ruta termine en `skills/consejo/SKILL.md`. Conserva las subcarpetas. Abre una sesión de Codex y escribe `$consejo ayuda`.

Para actualizar, guarda tus cambios locales antes de reemplazar la carpeta. Para desinstalar, retira únicamente la carpeta consejo de esa ubicación.

## Ejemplo

> $consejo comparar ¿Me conviene pagar 120 al año o 12 al mes si lo usaré entre 6 y 11 meses?

La opción mensual cuesta menos hasta el mes 9. A los 10 meses empatan. El plan anual ahorra 12 si se usa 11 meses. La duración y la posibilidad de cancelar determinan el resultado.

## Modos

| Invocación después de $consejo | Uso |
|---|---|
| Sin modo | Ajustar profundidad a la decisión |
| eco | Obtener una respuesta breve |
| comparar | Evaluar opciones con los mismos criterios |
| auditar o segunda-opinion | Revisar una propuesta |
| actualizar o ampliar | Incorporar cambios o profundizar en un punto |
| riesgos o supuestos | Examinar pérdidas y sensibilidad |
| profundo o exhaustivo | Contrastar escenarios y evidencia |
| ayuda | Mostrar usos |

## Alcance y privacidad

Las cinco perspectivas son crítica, primeros principios, expansión, observación externa y ejecución. Se integran en una respuesta por defecto. El consejo incorpora especialidades solo cuando aportan información decisiva. Los perfiles simulados no equivalen a expertos independientes.

Sin claves API adicionales, scripts ni telemetría propia. El servicio anfitrión determina permisos, tratamiento de datos y consumo. No hay ahorro de tokens garantizado. Evita incluir secretos. Verifica decisiones de alto impacto con profesionales. La instalación en Claude Code queda pendiente de validación.
