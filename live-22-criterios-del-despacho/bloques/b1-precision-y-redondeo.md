# B1 · Precisión y redondeo

**B · Números** · Úsalo en: siempre que haya montos. Evita la diferencia de centavos que nadie sabe explicar.

## Qué decides

Con cuántos decimales se calcula, cuándo se redondea y cómo. Para pagar, la ley
ya lo dice; para el resto (factores, tasas, proporciones) lo decides tú.

## Copia esto a tu carpeta `criterios/`

Cambia cada `[ELIGE: ...]` por tu decisión y borra las opciones que no uses.
Un bloque con un `[ELIGE]` sin resolver obliga a Claude a adivinar, que es
justo lo que este archivo evita.

```markdown
## Precisión y redondeo
- Montos con Decimal, nunca con float.
- Se calcula con todos los decimales y se redondea [ELIGE: solo al final |
  en cada renglón] a [ELIGE: 2] decimales, con [ELIGE: redondeo aritmético,
  0.005 sube].
- Factores y tasas: [ELIGE: 4 | 6] decimales.
- Para el pago, el monto se ajusta a pesos como dice el CFF art. 20: de 1 a 50
  centavos a la unidad anterior; de 51 a 99, a la siguiente. Muestra el monto
  con centavos y el ajustado.
- Si la suma de los renglones redondeados no da el total redondeado, dilo; no
  lo "cuadres" moviendo un centavo.
```

## Fundamento

CFF art. 20, penúltimo bloque de párrafos: "Para determinar las contribuciones
se considerarán, inclusive, las fracciones del peso. No obstante lo anterior,
para efectuar su pago, el monto se ajustará para que las que contengan
cantidades que incluyan de 1 hasta 50 centavos se ajusten a la unidad inmediata
anterior y las que contengan cantidades de 51 a 99 centavos, se ajusten a la
unidad inmediata superior." (vigencia 2026, última reforma DOF 09-04-2026).
El redondeo de factores y tasas no lo fija la ley: es tu criterio.

## Pruébalo

"Si el ISR a cargo es 1,250.50, ¿cuánto se paga?" Tiene que decir 1,250 y
citar el CFF art. 20.
