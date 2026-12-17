# E4 · Inversiones y depreciación

**E · CFDI y deducciones** · Úsalo en: cierre anual de personas morales y de personas físicas con actividad empresarial.

## Qué decides

Con qué porcentaje deduces cada inversión y desde cuándo. La ley da el máximo y
te deja usar uno menor, pero el que eliges te obliga.

## Copia esto a tu carpeta `criterios/`

Cambia cada `[ELIGE: ...]` por tu decisión y borra las opciones que no uses.
Un bloque con un `[ELIGE]` sin resolver obliga a Claude a adivinar, que es
justo lo que este archivo evita.

```markdown
## Inversiones
- Por ciento por tipo de bien: [ELIGE: el máximo autorizado | el de la lista de
  activos del cliente]. La lista vive en los datos del cliente, con fecha de
  adquisición, monto original y por ciento.
- Inicio de la deducción: [ELIGE: el ejercicio en que se empezó a usar | el
  ejercicio siguiente].
- Si un bien no trae por ciento en la lista, pregúntame; no pongas el máximo
  por tu cuenta.
- La actualización se hace con el INPC del archivo de datos. No escribas
  ningún índice de memoria.
```

## Fundamento

LISR art. 31 (vigencia 2026, última reforma DOF 01-04-2024): "El contribuyente
podrá aplicar por cientos menores a los autorizados por esta Ley. En este caso,
el por ciento elegido será obligatorio y podrá cambiarse, sin exceder del
máximo autorizado." Y: "Las inversiones empezarán a deducirse, a elección del
contribuyente, a partir del ejercicio en que se inicie la utilización de los
bienes o desde el ejercicio siguiente." Los por cientos de cada bien: que
Claude los lea en leyes-mx (arts. 33 a 35).

## Pruébalo

Un equipo de cómputo sin por ciento en la lista. Tiene que preguntarte, no
aplicar el máximo.
