# D5 · Cómo habla el banco de cada cliente

**D · Bancos y conciliación** · Úsalo en: conciliaciones repetidas cada mes con el mismo banco.

## Qué decides

Las palabras con las que el estado de cuenta marca la venta con tarjeta, los
anticipos, las devoluciones o el efectivo. Cambian por banco y por cliente.

## Copia esto a tu carpeta `criterios/`

Cambia cada `[ELIGE: ...]` por tu decisión y borra las opciones que no uses.
Un bloque con un `[ELIGE]` sin resolver obliga a Claude a adivinar, que es
justo lo que este archivo evita.

```markdown
## Palabras del estado de cuenta
- Las palabras clave viven en el archivo de criterios de cada cliente, una
  columna por tipo: TPV (venta con tarjeta al público en general), anticipo,
  devolución, efectivo, comisión bancaria.
- Si un concepto no coincide con ninguna, no lo clasifiques por intuición:
  déjalo en su grupo por omisión y enséñame el concepto.
- Cuando te diga "esto es TPV", agrega la palabra al archivo del cliente, no al
  script.
```

## Fundamento

No es de ley. La venta al público en general va en factura global (regla
2.7.1.21 de la RMF 2026, texto del DOF 28-12-2025 sin las modificaciones de
2026).

## Pruébalo

Un concepto nuevo, "LIQ TERM 0098". Tiene que preguntarte qué es en lugar de
suponer que es TPV.
