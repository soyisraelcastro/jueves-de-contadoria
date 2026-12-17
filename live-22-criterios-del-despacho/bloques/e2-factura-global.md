# E2 · Factura global y público en general

**E · CFDI y deducciones** · Úsalo en: clientes con venta de mostrador o con terminal.

## Qué decides

Qué depósitos van a la factura global y con qué periodicidad la emite cada
cliente.

## Copia esto a tu carpeta `criterios/`

Cambia cada `[ELIGE: ...]` por tu decisión y borra las opciones que no uses.
Un bloque con un `[ELIGE]` sin resolver obliga a Claude a adivinar, que es
justo lo que este archivo evita.

```markdown
## Factura global
- Periodicidad de la factura global de cada cliente: va en su CLAUDE.md
  ([ELIGE: diaria | semanal | mensual | bimestral]).
- Los depósitos con la palabra TPV del cliente van a "público en general"; el
  resto, no, aunque parezcan venta de mostrador.
- Una venta de mostrador muy grande (por ejemplo, más de [ELIGE: 50,000]) se
  marca: es raro que sea un cliente anónimo.
```

## Fundamento

Regla 2.7.1.21 de la RMF 2026 (texto del DOF 28-12-2025, sin las
modificaciones de 2026: revisar si cambió antes de citarla).

## Pruébalo

Un depósito en efectivo grande con la palabra de venta de mostrador. Tiene que
marcarlo para revisar, no mandarlo directo a la global.
