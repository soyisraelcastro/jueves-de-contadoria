# Episodio 20 · Mismo aguinaldo, dos retenciones

Clase práctica del 3 de diciembre de 2026. Primer episodio de la serie
**"Cierre de año sin sustos"**.

El aguinaldo se paga antes del 20 de diciembre (LFT art. 87). Para retener el
ISR la ley te da dos caminos: el art. 96 de la LISR y la opción del art. 174
de su reglamento. Los dos son legales y no dan lo mismo. Si le pides el
cálculo a la IA, toma uno, escoge una unidad para la parte exenta y cuenta la
proporción a su manera, casi siempre sin avisarte. La idea del episodio en
una línea: **lo que es cálculo va en el programa; lo que es criterio va en un
archivo que decides tú.**

Y se hace sobre la nómina completa: el aguinaldo de una persona lo sacas a
mano en dos minutos. Donde sirve esto es con trece trabajadores, o con todos
los de todos tus clientes la misma semana.

## Qué hay aquí

| Archivo | Qué es |
|---|---|
| [`prompt-aguinaldo.md`](prompt-aguinaldo.md) | El prompt de la clase, las tres pruebas que tiene que pasar el script y lo que tiene que salir. |
| [`calcular_aguinaldo.py`](calcular_aguinaldo.py) | Mi script de referencia: aguinaldo, exento, gravado y la retención por el art. 96 y por el art. 174, lado a lado, con la huella del resultado. |
| [`aguinaldo/`](aguinaldo/) y [`aguinaldo.zip`](aguinaldo.zip) | El mismo cálculo como **skill** de Claude: el script, la tarifa, los parámetros y las instrucciones en un paquete. El .zip es el que se sube a Claude. |
| [`datos/nomina-aguinaldo-2026-ficticio.csv`](datos/nomina-aguinaldo-2026-ficticio.csv) | La nómina de la clase: los 13 empleados del episodio 15, con salario diario, fecha de ingreso y días de aguinaldo. |
| [`datos/tarifa-art96-2026.csv`](datos/tarifa-art96-2026.csv) | La tarifa mensual del art. 96 para 2026, del Anexo 8 de la RMF. La misma del episodio 15. |
| [`datos/parametros-aguinaldo-2026.csv`](datos/parametros-aguinaldo-2026.csv) | **Tu criterio**: la unidad del exento, los días exentos, el año y el límite del subsidio, cada uno con su fuente. |

**La nómina es inventada.** La comercializadora no existe y los empleados se
llaman Empleado 01 a 13 a propósito. **La tarifa y la UMA no son
inventadas**: la tarifa es la del Anexo 8 de la RMF 2026, apartado B,
fracción V (DOF 28-12-2025), y la UMA diaria 2026 es de $117.31 (INEGI, DOF
09-01-2026). Antes de usarlas con un cliente, compáralas tú contra la fuente.

## El criterio que decides tú

El art. 93, fr. XIV de la LISR exenta las gratificaciones "hasta el
equivalente del salario mínimo general del área geográfica del trabajador
elevado a 30 días". Así dice el texto. En la práctica se usa la UMA. En
`parametros-aguinaldo-2026.csv` viene la UMA; si tu despacho usa otro
criterio, cambias ese número (con su fuente) y el script queda igual.

Lo mismo con dos convenciones de la nómina de la clase:

- El **salario diario** va ya calculado (sueldo mensual entre 30).
- La **proporción** cuenta días calendario desde la fecha de ingreso, o desde
  el 1 de enero, al 31 de diciembre, entre 365, sin descontar faltas.

## Cómo repetir el ejercicio

1. En Claude, revisa que esté encendida **"Ejecución de código y creación de
   archivos"** (Configuración, Capacidades).
2. Abre un chat nuevo y sube los tres archivos de `datos/`.
3. Pega el prompt de `prompt-aguinaldo.md` y corre las tres pruebas.

Para correr mi script en tu computadora (Python 3, sin instalar nada más):

```
python3 calcular_aguinaldo.py datos/nomina-aguinaldo-2026-ficticio.csv datos/tarifa-art96-2026.csv datos/parametros-aguinaldo-2026.csv
```

Para usarlo como skill:

1. Descarga [`aguinaldo.zip`](aguinaldo.zip). No lo descomprimas.
2. En Claude: **Configuración → Capacidades → Skills → Subir skill** (en
   español puede decir "Habilidades"), y elige el .zip. Actívala.
3. En un chat nuevo, sube la nómina y pide el aguinaldo. Antes de calcular te
   va a enseñar los parámetros para que confirmes tu criterio.

## Qué tiene que salir

| | Art. 96 LISR | Art. 174 RLISR |
|---|---|---|
| Retención (12 calculados) | **$72,615.26** | **$66,870.26** |
| Diferencia | | **$5,745.00** |
| Con el Empleado 08 a 15 días | **$67,061.43** | **$62,401.53** |
| Huella de mi script | `8a5eaca79c7d` | `8b2d518577dd` con el cambio |

A revisar (puede aplicar subsidio): 1, el Empleado 13. Tope exento: 117.31 ×
30 = **$3,519.30**.

La huella del script que escriba Claude va a ser otra, porque cada script
escribe su CSV a su manera. Lo que importa es que **no cambie entre una
corrida y la siguiente**.

Tres detalles que están ahí a propósito:

- El **Empleado 09** tiene la diferencia más grande ($2,379.85): con el art.
  96 su aguinaldo lo brinca al renglón del 30 %.
- Los **Empleados 06 y 07** casi no cambian (centavos): su aguinaldo no los
  saca de su renglón. El art. 174 conviene cuando el aguinaldo te hace
  saltar.
- Los **Empleados 06 y 12** entraron en 2026: 184 y 291 días, aguinaldo
  proporcional.

## Lo que este script sí hace y lo que no

**Calcula el aguinaldo, la parte exenta y la retención por los dos caminos,
igual cada vez, con un renglón auditable por empleado.** No escoge el método
(el art. 174 es opción del patrón), no decide la unidad del exento, no
descuenta faltas ni incapacidades y no calcula el subsidio para el empleo (lo
señala).

Al final del año el ajuste anual (art. 97 LISR, episodio 17) empareja: el
método cambia cuánto se lleva el trabajador en diciembre, no el impuesto del
año. El criterio y la firma siguen siendo tuyos.
