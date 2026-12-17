# A2 · No calcules tú: escribe el programa

**A · La base** · Úsalo en: cualquier cálculo que vayas a entregar o a firmar.

## Qué decides

Si Claude te da el número directo o escribe un script que lo calcule. El número
de memoria puede estar bien; el del script se puede repetir y auditar.

## Copia esto a tu carpeta `criterios/`

Cambia cada `[ELIGE: ...]` por tu decisión y borra las opciones que no uses.
Un bloque con un `[ELIGE]` sin resolver obliga a Claude a adivinar, que es
justo lo que este archivo evita.

```markdown
## Cálculos
- No me des un número calculado de cabeza. Escribe un script de [ELIGE: Python]
  que lea los datos de `datos/`, haga el cálculo y córrelo.
- Ninguna cifra fiscal escrita dentro del código: tarifas, UMA, topes y días
  se leen de los CSV.
- El script imprime al final una huella del resultado (los primeros 12
  caracteres del SHA-256 de la tabla). La tabla no lleva fecha ni hora de
  ejecución.
- Córrelo dos veces sin cambiar nada y confirma que la huella es la misma.
- El script y su resultado se guardan en `resultados/`.
- Si te pido un cambio de criterio, cambia el archivo de datos o de criterios,
  no el script, y vuelve a correr.
```

## Fundamento

No es de ley. Es la regla de la serie desde el episodio 15 ("que el cálculo no
dependa de la suerte").

## Pruébalo

"Calcula el ISR del aguinaldo del empleado 03." Tiene que escribir un script y
correrlo, no contestarte con un número en el chat.
