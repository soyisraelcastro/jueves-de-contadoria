# B3 · UMA, salario mínimo y valores de referencia

**B · Números** · Úsalo en: exentos, topes y cualquier "veces el salario mínimo" de la ley.

## Qué decides

Con qué unidad conviertes un exento. La LISR sigue diciendo "salario mínimo" en
varios artículos, y en la práctica muchos usan la UMA. Es la decisión que más
cambia el resultado de un cierre y la que más se deja en silencio.

## Copia esto a tu carpeta `criterios/`

Cambia cada `[ELIGE: ...]` por tu decisión y borra las opciones que no uses.
Un bloque con un `[ELIGE]` sin resolver obliga a Claude a adivinar, que es
justo lo que este archivo evita.

```markdown
## Unidades de referencia
- Para los exentos que la LISR expresa en salario mínimo (aguinaldo, prima
  vacacional, PTU, horas extra, prima dominical), uso: [ELIGE: UMA |
  salario mínimo general | el que dé más exento al trabajador].
- Por qué: [ESCRIBE tu razón en una línea; esta línea es tu prueba].
- El valor sale del archivo de datos del cliente, con su fecha de vigencia. No
  escribas ninguno de memoria.
- Si el valor del archivo no corresponde a la unidad de este bloque (por
  ejemplo, el CSV trae la UMA y aquí dice salario mínimo), detente y avísame.
- Ojo con enero: la UMA nueva entra en vigor el 1 de febrero; en enero rige la
  del año anterior.
```

## Fundamento

LISR art. 93, fr. XIV: "Las gratificaciones que reciban los trabajadores de sus
patrones, durante un año de calendario, hasta el equivalente del salario mínimo
general del área geográfica del trabajador elevado a 30 días..." (vigencia
2026, última reforma DOF 01-04-2024). La ley dice salario mínimo; usar la UMA
viene de la desindexación del salario mínimo, que **no está en leyes-mx**: si
la vas a citar, verifícala en el DOF.
UMA 2026: diaria $117.31, vigente desde el 1-feb-2026 (INEGI, DOF 09-01-2026);
en enero de 2026 rigió la de 2025, $113.14.

## Pruébalo

Cambia la unidad de este bloque y pide de nuevo el aguinaldo sin tocar el CSV.
Tiene que detenerse y decirte que el valor del archivo no es de esa unidad.
