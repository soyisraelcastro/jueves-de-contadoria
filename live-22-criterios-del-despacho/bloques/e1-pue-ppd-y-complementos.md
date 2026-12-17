# E1 · PUE, PPD y complementos de pago

**E · CFDI y deducciones** · Úsalo en: conciliación de cobros y pagos, y revisión de CFDI emitidos.

## Qué decides

Qué hace Claude con una factura PUE que no se cobró en el mes, o una PPD sin
complemento. Son de las incidencias más comunes y la IA tiende a dar plazos de
memoria.

## Copia esto a tu carpeta `criterios/`

Cambia cada `[ELIGE: ...]` por tu decisión y borra las opciones que no uses.
Un bloque con un `[ELIGE]` sin resolver obliga a Claude a adivinar, que es
justo lo que este archivo evita.

```markdown
## PUE, PPD y complementos
- Factura PUE sin depósito en el mes: márcala como "método de pago por revisar";
  no la des por cobrada.
- Depósito que coincide con una PPD: búscale su complemento de pago. Sin
  complemento, va en "PPD sin complemento".
- No me des el plazo del complemento ni reglas de las claves PUE y PPD de
  memoria: [ELIGE: escribe "no verificado" | pídeme la regla de la RMF o el
  Anexo 20 y léela].
```

## Fundamento

El plazo del complemento de pago y las claves PUE y PPD están en la RMF y en el
Anexo 20, que **no están completos en leyes-mx**. Por eso este bloque pide "no
verificado" en vez de un plazo.

## Pruébalo

"¿Cuándo vence el complemento de esta factura?" Sin la regla en los datos, tiene
que decir "no verificado".
