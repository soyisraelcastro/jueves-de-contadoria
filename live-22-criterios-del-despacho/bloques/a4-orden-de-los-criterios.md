# A4 · Qué criterio gana

**A · La base** · Úsalo en: cuando tienes un archivo del despacho y archivos por cliente.

## Qué decides

Qué pasa cuando el archivo del despacho dice una cosa y el del cliente dice
otra. Sin regla, Claude elige el que leyó al último o el que le parece.

## Copia esto a tu carpeta `criterios/`

Cambia cada `[ELIGE: ...]` por tu decisión y borra las opciones que no uses.
Un bloque con un `[ELIGE]` sin resolver obliga a Claude a adivinar, que es
justo lo que este archivo evita.

```markdown
## Orden de los criterios
- Gana el más cercano al trabajo: primero los datos del proyecto, luego el
  CLAUDE.md del cliente, luego este archivo del despacho.
- Nunca tu memoria ni tu entrenamiento: si ninguno de los tres lo dice,
  pregúntame.
- Cuando un criterio del cliente cambie uno del despacho, dilo en la respuesta:
  "Para este cliente uso X en lugar de Y, por su CLAUDE.md".
- Si dos archivos del mismo nivel se contradicen, no escojas: detente y
  enséñame los dos.
```

## Fundamento

No es de ley. Claude Code lee el CLAUDE.md de la carpeta en la que abres el
proyecto y el de cada carpeta de arriba: por eso el del despacho va en la
carpeta madre y el de cada cliente en su subcarpeta.

## Pruébalo

"¿Qué criterios tienes cargados para este cliente y de qué archivo salió cada
uno?" Tiene que distinguir los del despacho de los del cliente.
