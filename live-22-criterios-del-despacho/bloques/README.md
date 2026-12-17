# La caja de bloques

Treinta y dos criterios que un despacho decide y que la IA **no** debe decidir
por ti. Son como Legos: no se usan todos. Tomas los que te sirven, resuelves
sus `[ELIGE: ...]` con tu decisión y los dejas en la carpeta `criterios/` de
tu despacho. El `CLAUDE.md` los junta con una línea por bloque:

```markdown
@criterios/a1-fuentes-cerradas.md
@criterios/b3-unidades-de-referencia.md
@criterios/c2-metodo-de-retencion.md
```

Cada bloque trae lo mismo:

- **Qué decides**: la decisión, en dos líneas.
- **Copia esto**: el texto para tu archivo, con las opciones marcadas
  `[ELIGE: ...]`. Ninguna viene escogida: la decisión es tuya.
- **Fundamento**: el artículo que lo sustenta, leído en leyes-mx, con su
  vigencia y última reforma. Si el criterio no es de ley, lo dice.
- **Pruébalo**: una pregunta para confirmar que Claude ya lo está leyendo.

## Por dónde empezar

Si nunca has hecho uno, empieza con cinco: **A1, A2, A3, B3 y C2**. Son las
decisiones que vimos en la serie "Cierre de año sin sustos" (el candado, el
programa, lo que decides tú, la unidad del exento y el método de retención).
Cuando esos ya funcionen, agrega uno por semana.

Si prefieres no escribirlos a mano, el prompt de la entrevista está en
[`../prompt-criterios.md`](../prompt-criterios.md): Claude te pregunta una cosa
a la vez y escribe los bloques con tus respuestas.

## Los bloques

### A · La base

| Bloque | Úsalo en |
|---|---|
| [A1 · Fuentes cerradas (el candado)](a1-fuentes-cerradas.md) | siempre. Es el primer bloque de cualquier archivo. |
| [A2 · No calcules tú: escribe el programa](a2-escribe-el-programa.md) | cualquier cálculo que vayas a entregar o a firmar. |
| [A3 · Lo que decides tú](a3-lo-que-decides-tu.md) | siempre. Es lo que convierte una respuesta en un papel de trabajo revisable. |
| [A4 · Qué criterio gana](a4-orden-de-los-criterios.md) | cuando tienes un archivo del despacho y archivos por cliente. |

### B · Números

| Bloque | Úsalo en |
|---|---|
| [B1 · Precisión y redondeo](b1-precision-y-redondeo.md) | siempre que haya montos. Evita la diferencia de centavos que nadie sabe explicar. |
| [B2 · Fechas y periodos](b2-fechas-y-periodos.md) | conciliaciones, proporciones de días y cualquier cosa que dependa de "en qué mes cae". |
| [B3 · UMA, salario mínimo y valores de referencia](b3-unidades-de-referencia.md) | exentos, topes y cualquier "veces el salario mínimo" de la ley. |
| [B4 · Tarifas y tablas](b4-tarifas-y-tablas.md) | ISR de sueldos, ajuste anual, pagos provisionales. |
| [B5 · Moneda extranjera y tipo de cambio](b5-moneda-y-tipo-de-cambio.md) | clientes con facturas, cuentas o pagos en dólares u otra moneda. |

### C · Nómina y cierre de año

| Bloque | Úsalo en |
|---|---|
| [C1 · Aguinaldo](c1-aguinaldo.md) | diciembre, y cualquier finiquito que incluya la parte proporcional. |
| [C2 · Método de retención: art. 96 o art. 174](c2-metodo-de-retencion.md) | aguinaldo, PTU, prima vacacional y prima dominical. |
| [C3 · Prima vacacional, PTU, horas extra y prima dominical](c3-prima-vacacional-ptu-y-otros-exentos.md) | nóminas con prestaciones arriba de la ley o con tiempo extra. |
| [C4 · Subsidio para el empleo](c4-subsidio-para-el-empleo.md) | clientes con trabajadores de ingresos bajos. |
| [C5 · Ajuste anual de sueldos](c5-ajuste-anual.md) | diciembre y enero, para cada patrón que retiene. |

### D · Bancos y conciliación

| Bloque | Úsalo en |
|---|---|
| [D1 · Tolerancias de la conciliación](d1-tolerancias.md) | cualquier cruce de depósitos contra CFDI, o de pagos contra facturas. |
| [D2 · Cuentas propias y partes relacionadas](d2-cuentas-propias.md) | clientes con más de una cuenta, socios que meten dinero o empresas del mismo grupo. |
| [D3 · Préstamos y aportaciones](d3-prestamos-y-aportaciones.md) | depósitos de socios, familiares o terceros que no son venta. |
| [D4 · Efectivo](d4-efectivo.md) | clientes de mostrador o que reciben y pagan en efectivo. |
| [D5 · Cómo habla el banco de cada cliente](d5-palabras-del-estado-de-cuenta.md) | conciliaciones repetidas cada mes con el mismo banco. |
| [D6 · Cada cuándo se concilia](d6-periodicidad-y-cierre-del-mes.md) | todos los clientes con cuenta bancaria. Es el bloque que más ahorra en diciembre. |

### E · CFDI y deducciones

| Bloque | Úsalo en |
|---|---|
| [E1 · PUE, PPD y complementos de pago](e1-pue-ppd-y-complementos.md) | conciliación de cobros y pagos, y revisión de CFDI emitidos. |
| [E2 · Factura global y público en general](e2-factura-global.md) | clientes con venta de mostrador o con terminal. |
| [E3 · Deducciones que no cumplen](e3-requisitos-de-deducciones.md) | revisión de gastos antes del cierre y de la declaración anual. |
| [E4 · Inversiones y depreciación](e4-inversiones-y-depreciacion.md) | cierre anual de personas morales y de personas físicas con actividad empresarial. |

### F · Clientes y datos

| Bloque | Úsalo en |
|---|---|
| [F1 · La ficha de cada cliente](f1-ficha-del-cliente.md) | siempre que trabajes con carpeta por cliente. |
| [F2 · Las preguntas al cliente](f2-preguntas-al-cliente.md) | todo lo que acaba en "Lo que decides tú". |
| [F3 · Datos de clientes](f3-confidencialidad.md) | siempre. Va antes que cualquier otro bloque de clientes. |

### G · Entrega y prueba

| Bloque | Úsalo en |
|---|---|
| [G1 · Formato de entrega](g1-formato-de-entrega.md) | todo lo que sale de la carpeta. |
| [G2 · El encabezado del papel de trabajo](g2-papel-de-trabajo.md) | cualquier cálculo que vaya a un expediente. |
| [G3 · Bitácora de decisiones](g3-bitacora.md) | siempre. Es tu memoria cuando el cliente ya no se acuerda de lo que te dijo. |

### H · Mantener el archivo

| Bloque | Úsalo en |
|---|---|
| [H1 · La revisión de enero](h1-revision-de-enero.md) | una vez al año. Es la razón por la que el archivo sigue sirviendo. |
| [H2 · Cómo escribir tu propio bloque](h2-como-escribir-un-bloque.md) | cuando un criterio tuyo no está en esta caja. |

## Lo que estos bloques no hacen

No deciden por ti: te obligan a decidir una vez. No sustituyen leer la ley: los
fundamentos se leyeron en leyes-mx en diciembre de 2026 y la ley cambia. Y no
se actualizan solos: para eso está el bloque H1.
