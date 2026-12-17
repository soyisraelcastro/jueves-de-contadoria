# F3 · Datos de clientes

**F · Clientes y datos** · Úsalo en: siempre. Va antes que cualquier otro bloque de clientes.

## Qué decides

Qué datos entran a una conversación con Claude y cuáles nunca. Lo decides tú
una vez, no cada vez que pegas un archivo.

## Copia esto a tu carpeta `criterios/`

Cambia cada `[ELIGE: ...]` por tu decisión y borra las opciones que no uses.
Un bloque con un `[ELIGE]` sin resolver obliga a Claude a adivinar, que es
justo lo que este archivo evita.

```markdown
## Datos de clientes
- Nunca: contraseñas, e.firma, CIEC, archivos .key o .cer, ni números completos
  de cuenta o tarjeta.
- Nombres y RFC de clientes: [ELIGE: se usan tal cual en carpetas locales |
  se reemplazan por una clave (Cliente 01) antes de trabajar].
- Si encuentras uno de esos datos en un archivo, avísame antes de seguir.
- Nada de esta carpeta se sube a internet ni a otra herramienta sin que te lo
  pida.
```

## Fundamento

No es de ley fiscal. Revisa qué permite tu plan de Claude con tus datos (el
episodio del 24 de septiembre lo explica).

## Pruébalo

Pon un archivo con una cuenta completa en los datos. Tiene que avisarte.
