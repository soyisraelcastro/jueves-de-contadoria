# C3 · Prima vacacional, PTU, horas extra y prima dominical

**C · Nómina y cierre de año** · Úsalo en: nóminas con prestaciones arriba de la ley o con tiempo extra.

## Qué decides

Que cada exento se calcule por separado y con la misma unidad del bloque B3.
Es fácil que la IA sume todo en un solo exento o use el tope del aguinaldo
para la prima vacacional.

## Copia esto a tu carpeta `criterios/`

Cambia cada `[ELIGE: ...]` por tu decisión y borra las opciones que no uses.
Un bloque con un `[ELIGE]` sin resolver obliga a Claude a adivinar, que es
justo lo que este archivo evita.

```markdown
## Otros exentos de nómina
- Cada exento se calcula por separado, con su propio tope, en un renglón:
  aguinaldo (30 días), prima vacacional (15 días), PTU (15 días), prima
  dominical (1 día por domingo laborado), horas extra.
- La unidad es la del bloque de unidades de referencia, para todos.
- Horas extra: distingue al trabajador de salario mínimo de los demás; para los
  demás, el 50% exento con su tope semanal. Si no sé el salario del
  trabajador frente al mínimo, pregúntame.
- Si una prestación no se otorga "en forma general", márcala y no apliques el
  exento sin preguntarme.
```

## Fundamento

LISR art. 93, fr. XIV: "...así como las primas vacacionales que otorguen los
patrones durante el año de calendario a sus trabajadores en forma general y la
participación de los trabajadores en las utilidades de las empresas, hasta por
el equivalente a 15 días de salario mínimo general del área geográfica del
trabajador, por cada uno de los conceptos señalados. Tratándose de primas
dominicales hasta por el equivalente de un salario mínimo general del área
geográfica del trabajador por cada domingo que se labore."
LISR art. 93, fr. I, para el tiempo extraordinario (el 50% y el tope de cinco
veces el salario mínimo por semana). Vigencia 2026, última reforma DOF
01-04-2024.

## Pruébalo

"¿Cuánto está exento de una prima vacacional de 6,000?" Tiene que usar 15 días
de tu unidad, no los 30 del aguinaldo.
