# D3 · Préstamos y aportaciones

**D · Bancos y conciliación** · Úsalo en: depósitos de socios, familiares o terceros que no son venta.

## Qué decides

Cuándo un depósito se trata como préstamo o aportación y qué documento exiges
antes de sacarlo de ingresos.

## Copia esto a tu carpeta `criterios/`

Cambia cada `[ELIGE: ...]` por tu decisión y borra las opciones que no uses.
Un bloque con un `[ELIGE]` sin resolver obliga a Claude a adivinar, que es
justo lo que este archivo evita.

```markdown
## Préstamos y aportaciones
- Un depósito es préstamo o aportación solo si el RFC de quien lo manda está en
  la lista de préstamos documentados del cliente, con contrato o acta.
- Documento mínimo que pido: [ELIGE: contrato firmado | contrato con fecha
  cierta | acta de asamblea para aportaciones].
- Si es en efectivo y pasa del umbral del art. 76, fr. XVI, avísame del plazo
  para informarlo.
- Sin documento, el depósito se queda como "sin CFDI" con la pregunta para el
  cliente.
```

## Fundamento

LISR art. 76, fr. XVI: préstamos, aportaciones para futuros aumentos de capital
o aumentos de capital recibidos en efectivo por más de $600,000 se informan
dentro de los 15 días posteriores; LISR art. 18, fr. XI: si no se informan, se
consideran ingreso acumulable. (Verificado en leyes-mx el 2026-12-10 para el
episodio 21; vigencia 2026, última reforma DOF 01-04-2024.)

## Pruébalo

"El depósito de Jorge Martínez es un préstamo." Sin contrato en los datos,
tiene que pedirte el documento antes de moverlo.
