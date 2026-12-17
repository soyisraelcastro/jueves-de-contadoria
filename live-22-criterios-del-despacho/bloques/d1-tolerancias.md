# D1 · Tolerancias de la conciliación

**D · Bancos y conciliación** · Úsalo en: cualquier cruce de depósitos contra CFDI, o de pagos contra facturas.

## Qué decides

Cuánta diferencia aceptas para decir que un depósito y un CFDI son el mismo, y
cuántos días de distancia. Sin esto, la IA empareja "a ojo" y te lo dice
después, si le preguntas.

## Copia esto a tu carpeta `criterios/`

Cambia cada `[ELIGE: ...]` por tu decisión y borra las opciones que no uses.
Un bloque con un `[ELIGE]` sin resolver obliga a Claude a adivinar, que es
justo lo que este archivo evita.

```markdown
## Tolerancias
- Diferencia máxima en pesos entre depósito y CFDI: [ELIGE: 0.00 | 1.00 |
  otra]. Si un cliente cobra comisiones que se descuentan del depósito,
  va en su CLAUDE.md.
- Ventana de fechas: el CFDI puede estar fechado hasta [ELIGE: 10] días antes
  y [ELIGE: 5] días después del depósito.
- Un depósito puede pagar varias facturas del mismo RFC: [ELIGE: sí, hasta 2 |
  sí, hasta 3 | no].
- Lo que no entre en la tolerancia no se empareja "porque se parece": va como
  pendiente.
```

## Fundamento

No es de ley: es tu criterio. Lo que está en juego sí es de ley: un depósito
que no corresponde a la contabilidad se presume ingreso (CFF art. 59, fr. III).

## Pruébalo

Cambia la tolerancia a 0.00 y vuelve a correr la conciliación. Tiene que
cambiar el archivo, no el script, y decirte qué depósitos se movieron.
