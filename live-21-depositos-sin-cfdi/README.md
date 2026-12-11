# Episodio 21 · Depósitos sin CFDI: el estado de cuenta contra lo facturado

Clase práctica del 10 de diciembre de 2026. Segundo episodio de la serie
**"Cierre de año sin sustos"**.

Un depósito que no está en tu contabilidad se presume ingreso, salvo prueba en
contrario (CFF art. 59, fr. III). El banco no sabe qué es cada depósito; tu cliente sí.
Si le preguntas a la IA "¿qué depósitos no tienen factura?", empareja por monto
y decide en silencio qué es un traspaso, qué es un préstamo y qué es ingreso.
La idea del episodio, la misma de la serie: **lo que es cálculo va en el
programa; lo que es criterio va en un archivo que decides tú.**

## Qué hay aquí

| Archivo | Qué es |
|---|---|
| [`proyecto-depositos-sin-cfdi/`](proyecto-depositos-sin-cfdi/) | La carpeta de trabajo. Ábrela en Claude Desktop (modo Code). |
| [`proyecto-depositos-sin-cfdi/CLAUDE.md`](proyecto-depositos-sin-cfdi/CLAUDE.md) | Lo específico de la conciliación: los criterios no son tuyos, cómo empareja, qué entrega y lo que no resuelve. Importa las reglas generales. |
| [`proyecto-depositos-sin-cfdi/reglas-de-la-serie.md`](proyecto-depositos-sin-cfdi/reglas-de-la-serie.md) | Las reglas de siempre (las del episodio 18): escribir el script, la huella y el candado. |
| [`proyecto-depositos-sin-cfdi/datos/`](proyecto-depositos-sin-cfdi/datos/) | El estado de cuenta de noviembre (14 depósitos y 5 retiros), los CFDI emitidos y **el criterio**: tolerancia, días, cuentas propias, préstamos documentados, palabras clave y umbrales, cada renglón con quién lo decide. |
| [`prompt-depositos-sin-cfdi.md`](prompt-depositos-sin-cfdi.md) | Cómo se hace en la clase: primero sin criterios, después con el CLAUDE.md y un prompt de una línea, las tres pruebas y lo que tiene que salir, caso por caso. |
| [`conciliar_depositos.py`](conciliar_depositos.py) | Mi script de referencia: `python3 conciliar_depositos.py proyecto-depositos-sin-cfdi/datos`. El que escriba Claude será otro; el resultado tiene que ser el mismo. |

**Todo es inventado.** La comercializadora no existe y los RFC con 010101 son
ficticios a propósito.

## Qué tiene que salir

Sin CFDI: **3 depósitos, $251,400.00** de $689,585.50 depositados. Con el
préstamo del socio documentado en el archivo de criterios: **2 depósitos,
$166,400.00**, sin tocar el script. El detalle, caso por caso, está en
`prompt-depositos-sin-cfdi.md`.

El programa señala, clasifica y te dice qué hacer. **La prueba en contrario y
la firma siguen siendo tuyas.**
