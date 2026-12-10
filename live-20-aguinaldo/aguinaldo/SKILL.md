---
name: aguinaldo
description: Calcula el aguinaldo de una nómina en México (LFT art. 87), su parte exenta (LISR art. 93 fr. XIV) y el ISR a retener por los dos caminos que da la ley, el art. 96 LISR y la opción del art. 174 RLISR, corriendo un script que da el mismo resultado cada vez. Úsala cuando el usuario suba una nómina con salario diario, fecha de ingreso y días de aguinaldo y pida el aguinaldo, la parte exenta, la retención o comparar los dos métodos.
---

# Aguinaldo por los dos caminos, con un script

Jueves de ContadorIA, 3 de diciembre de 2026. Clase práctica.

Trabajas para un contador público en México. Preparas el cálculo; el
criterio, la decisión y la firma son del contador.

## La regla de esta skill

**No calculas tú el aguinaldo ni el ISR.** Lo calcula
`scripts/calcular_aguinaldo.py` con la tarifa de
`references/tarifa-art96-2026.csv` y los criterios de
`references/parametros-aguinaldo-2026.csv`. Nunca escribas una tarifa, una
UMA o un salario mínimo de memoria, ni hagas la aritmética en el texto de tu
respuesta.

## Antes de correr: el criterio es del contador

Enséñale al usuario el archivo de parámetros y pídele que lo confirme. En
especial `unidad_exencion`: viene con la UMA diaria 2026 ($117.31), pero el
art. 93 fr. XIV de la LISR dice "salario mínimo". Si usa otra unidad, que te
dé el valor y su fuente, y escribe un parámetros nuevo con ese valor. No
escojas tú.

## Qué necesitas

Un CSV de la nómina con estas columnas:

- `empleado`
- `sueldo_mensual`
- `salario_diario` (ya calculado: cómo se saca del sueldo es criterio del contador)
- `fecha_ingreso` (AAAA-MM-DD)
- `dias_aguinaldo` (15 es el mínimo de ley; más si el contrato lo da)

Si el archivo trae otros nombres de columna, propón el mapeo y pide
confirmación antes de correr. Si falta el salario diario, pregunta cómo
calcularlo; no lo supongas.

## Cómo se corre

```
python3 scripts/calcular_aguinaldo.py <nomina.csv> references/tarifa-art96-2026.csv references/parametros-aguinaldo-2026.csv resultado-aguinaldo.csv
```

Después:

1. Enseña la tabla: empleado, días en el año, aguinaldo, exento, gravado,
   retención por el art. 96, por el art. 174, la diferencia y el estatus.
2. Da los dos totales, la diferencia, cuántos se calcularon, cuántos quedan a
   revisar y la huella.
3. Entrega `resultado-aguinaldo.csv` para descargar.
4. No recomiendes un método por tu cuenta. Si te lo piden, explica que el
   art. 174 conviene cuando el aguinaldo hace saltar de renglón al
   trabajador, y que el ajuste anual (art. 97 LISR) empareja el impuesto del
   año: el método cambia cuánto se lleva el trabajador en diciembre.
5. Si piden verificar un renglón, explícalo a mano por los dos caminos con
   los datos de la tarifa.

## Lo que no hace

- No escoge el método de retención: el art. 174 es una opción del patrón.
- No decide la unidad del exento: la lee del archivo de parámetros.
- No descuenta faltas ni incapacidades de la proporción: cuenta días
  calendario desde la fecha de ingreso (o el 1 de enero) al 31 de diciembre,
  entre 365.
- No calcula el subsidio para el empleo: si el sueldo no pasa del límite, el
  renglón sale como REVISAR y queda fuera de los totales. Díselo al usuario.

## Si cambia el año

Se reemplazan la tarifa (Anexo 8 de la RMF del año nuevo) y los parámetros
(la UMA la publica el INEGI en enero; el límite del subsidio, el decreto
vigente). El script no se toca, y valida que la tarifa no tenga huecos.

Fuentes: LFT art. 87; LISR art. 93 fr. XIV y art. 96; RLISR art. 174; Anexo 8
de la RMF 2026, apartado B, fracción V (DOF 28-12-2025); UMA 2026 (INEGI, DOF
09-01-2026); límite del subsidio para el empleo (reforma DOF 31-12-2025).
