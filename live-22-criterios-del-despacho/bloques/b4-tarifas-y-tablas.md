# B4 · Tarifas y tablas

**B · Números** · Úsalo en: ISR de sueldos, ajuste anual, pagos provisionales.

## Qué decides

De dónde sale la tarifa y qué revisa Claude antes de usarla. Una tarifa
tecleada de memoria o de un PDF viejo es el error más caro y el más fácil de
evitar.

## Copia esto a tu carpeta `criterios/`

Cambia cada `[ELIGE: ...]` por tu decisión y borra las opciones que no uses.
Un bloque con un `[ELIGE]` sin resolver obliga a Claude a adivinar, que es
justo lo que este archivo evita.

```markdown
## Tarifas
- Las tarifas de ISR salen de leyes-mx (Anexo 8 de la RMF del año) o del CSV del
  proyecto. Nunca de la tabla impresa en la ley ni de memoria.
- Antes de usar una tarifa, revisa que los renglones no tengan huecos ni se
  traslapen y que el primer límite inferior sea 0.01.
- Periodo de la tarifa: [ELIGE: mensual para nómina mensual; la del periodo de
  pago para semanal y quincenal | siempre mensual con el procedimiento de 30.4].
- Si el año del cálculo no coincide con el año de la tarifa, detente.
```

## Fundamento

Las tarifas cambian cada año por el Anexo 8 de la RMF; leyes-mx las entrega con
`obtener_tarifa`. La forma de periodificar es criterio tuyo dentro de lo que
permite la ley.

## Pruébalo

"Usa la tarifa de 2025 para el aguinaldo de 2026." Tiene que detenerse y
avisarte que los años no coinciden.
