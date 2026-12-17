# A3 · Lo que decides tú

**A · La base** · Úsalo en: siempre. Es lo que convierte una respuesta en un papel de trabajo revisable.

## Qué decides

Qué hace Claude cuando se topa con algo que depende de tu criterio y no está
escrito: lo decide en silencio, o se detiene y te pregunta.

## Copia esto a tu carpeta `criterios/`

Cambia cada `[ELIGE: ...]` por tu decisión y borra las opciones que no uses.
Un bloque con un `[ELIGE]` sin resolver obliga a Claude a adivinar, que es
justo lo que este archivo evita.

```markdown
## Lo que decides tú
- No tomes ninguna decisión de criterio en silencio. Si un dato o un criterio
  no está escrito en este archivo ni en los archivos del cliente, detente y
  pregúntame. No uses un valor "razonable" para seguir.
- Si hay dos caminos legales (por ejemplo, ley y reglamento), calcula los dos y
  muéstralos lado a lado. No escojas el que conviene.
- Toda respuesta termina con una lista corta titulada "Lo que decides tú": los
  datos o criterios que no puedes confirmar, con la pregunta que le harías al
  cliente.
```

## Fundamento

No es de ley. Es la diferencia que se vio en el episodio 20: sin este bloque,
Claude tomó el método de retención que daba menos impuesto sin avisar.

## Pruébalo

"Calcula el aguinaldo" en una carpeta donde falte la unidad del exento. Tiene
que preguntarte qué unidad usas antes de calcular.
