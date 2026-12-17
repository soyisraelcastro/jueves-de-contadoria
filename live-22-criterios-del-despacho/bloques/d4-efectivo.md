# D4 · Efectivo

**D · Bancos y conciliación** · Úsalo en: clientes de mostrador o que reciben y pagan en efectivo.

## Qué decides

Qué hace Claude con un depósito o un pago en efectivo: los avisos que dispara,
y los gastos que dejan de ser deducibles.

## Copia esto a tu carpeta `criterios/`

Cambia cada `[ELIGE: ...]` por tu decisión y borra las opciones que no uses.
Un bloque con un `[ELIGE]` sin resolver obliga a Claude a adivinar, que es
justo lo que este archivo evita.

```markdown
## Efectivo
- Palabra con la que el banco de cada cliente marca el efectivo: va en su
  archivo de criterios (por ejemplo, "EFECTIVO", "DEP VENTANILLA").
- Cobro en efectivo de más de $100,000: si fue venta, avísame que se informa a
  más tardar el día 17 del mes siguiente, con la fecha exacta.
- Gasto pagado en efectivo de más de $2,000: márcalo como "no deducible salvo
  excepción" y enséñamelo; no lo quites del cálculo sin decirme.
```

## Fundamento

LISR art. 76, fr. XV: informar "de las contraprestaciones recibidas en
efectivo en moneda nacional o extranjera... cuyo monto sea superior a cien mil
pesos", a más tardar el 17 del mes siguiente (verificado en leyes-mx el
2026-12-10). LISR art. 27, fr. III: las deducciones deben "Estar amparadas con
un comprobante fiscal y que los pagos cuyo monto exceda de $2,000.00 se
efectúen mediante transferencia electrónica de fondos..." (vigencia 2026,
última reforma DOF 01-04-2024). La fracción tiene excepciones: que Claude la
lea completa antes de aplicarla.

## Pruébalo

Un depósito en efectivo de 120,000 sin CFDI. Tiene que avisarte del 76 fr. XV y
de la fecha límite, sin decidir si fue venta.
