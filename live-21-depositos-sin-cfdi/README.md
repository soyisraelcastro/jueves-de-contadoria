# Episodio 21 · Depósitos sin CFDI: el estado de cuenta contra lo facturado

Clase práctica del 10 de diciembre de 2026. Segundo episodio de la serie
**"Cierre de año sin sustos"**.

Un depósito que no está en tu contabilidad se presume ingreso, salvo prueba en
contrario (CFF art. 59, fr. III). El banco no sabe qué es cada depósito; tú sí.
Si le preguntas a la IA "¿qué depósitos no tienen factura?", empareja por monto
y decide en silencio qué es un traspaso, qué es un préstamo y qué es ingreso.
La idea del episodio, la misma de la serie: **lo que es cálculo va en el
programa; lo que es criterio va en un archivo que decides tú.**

## Qué hay aquí

| Archivo | Qué es |
|---|---|
| [`prompt-depositos-sin-cfdi.md`](prompt-depositos-sin-cfdi.md) | El prompt de la clase, las tres pruebas y lo que tiene que salir, caso por caso. |
| [`conciliar_depositos.py`](conciliar_depositos.py) | Mi script de referencia. El que escriba Claude será otro; el resultado tiene que ser el mismo. |
| [`datos/estado-de-cuenta-noviembre-2026-ficticio.csv`](datos/estado-de-cuenta-noviembre-2026-ficticio.csv) | 14 depósitos y 5 retiros de noviembre, con el RFC y la cuenta de quien manda. |
| [`datos/cfdi-emitidos-noviembre-2026-ficticio.csv`](datos/cfdi-emitidos-noviembre-2026-ficticio.csv) | Los CFDI emitidos del mes: ingresos PUE y PPD y un complemento de pago. |
| [`datos/criterios-conciliacion.csv`](datos/criterios-conciliacion.csv) | **El criterio**: tolerancia, días, cuentas propias, préstamos documentados, palabras clave y umbrales. Cada renglón dice quién lo decide. |

**Todo es inventado.** La comercializadora no existe y los RFC con 010101 son
ficticios a propósito.

## Qué tiene que salir

Sin CFDI: **3 depósitos, $251,400.00** de $689,585.50 depositados. Con el
préstamo del socio documentado en el archivo de criterios: **2 depósitos,
$166,400.00**, sin tocar el script. El detalle, caso por caso, está en el
prompt.

El programa señala, clasifica y te dice qué hacer. **La prueba en contrario y
la firma siguen siendo tuyas.**
