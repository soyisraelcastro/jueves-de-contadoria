# G1 · Formato de entrega

**G · Entrega y prueba** · Úsalo en: todo lo que sale de la carpeta.

## Qué decides

Cómo se ve lo que te entrega Claude: tablas, columnas, archivos y nombres. Si
no lo fijas, cada respuesta sale distinta y no se puede comparar.

## Copia esto a tu carpeta `criterios/`

Cambia cada `[ELIGE: ...]` por tu decisión y borra las opciones que no uses.
Un bloque con un `[ELIGE]` sin resolver obliga a Claude a adivinar, que es
justo lo que este archivo evita.

```markdown
## Formato de entrega
- Tabla con tres columnas mínimas: Concepto, Cifra y Fundamento. [ELIGE:
  agrega las tuyas].
- Además de la tabla en el chat, un CSV en `resultados/` con el nombre
  [ELIGE: AAAA-MM_cliente_proceso.csv].
- Montos con separador de miles y dos decimales; porcentajes con dos.
- Español de México. Nada de "ingresos brutos" o "impuesto a la renta":
  [ELIGE: la terminología que uses].
```

## Fundamento

No es de ley.

## Pruébalo

Pide dos cálculos distintos. Los dos tienen que salir con las mismas columnas
y el mismo nombre de archivo.
