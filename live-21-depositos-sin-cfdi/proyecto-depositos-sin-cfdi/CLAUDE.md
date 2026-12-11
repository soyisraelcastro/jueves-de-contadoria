# Conciliación de depósitos contra CFDI

@reglas-de-la-serie.md

Las reglas generales están en `reglas-de-la-serie.md`. Aquí solo va lo específico
de este proyecto.

## Qué es

Los depósitos del estado de cuenta de `datos/` contra los CFDI que emitió el
cliente en el mismo mes: cuáles tienen CFDI, cuáles no son ingreso y cuáles no
tienen explicación. **No concilies tú: escribe el script, como dicen las reglas.**

## Los criterios no son tuyos

1. Todo criterio se lee de `datos/criterios-conciliacion.csv`: tolerancia en
   pesos, días de ventana antes y después del depósito, cuentas propias,
   préstamos documentados, palabras clave y umbrales. **No escribas ninguno de
   memoria.** Si falta uno, pídemelo.
2. **No decidas qué es un depósito.** Si el concepto o el monto te hacen pensar
   que algo es un préstamo, un traspaso o una devolución, pero no está en los
   criterios, déjalo en su grupo y ponlo en "Lo que decides tú", con la pregunta
   que le harías al cliente.
3. Si te pido un cambio de criterio, cambia el archivo de criterios, no el
   script, y vuelve a correr.

## Cómo empareja

4. Solo los depósitos. Los retiros no se tocan.
5. Un depósito y un CFDI se emparejan si son del mismo RFC, la diferencia no
   pasa de la tolerancia y la fecha del CFDI cae en la ventana. Se emparejan
   ingresos PUE y complementos de pago (tipo P). Cada CFDI se usa una vez.
6. Si un CFDI no alcanza, prueba con dos CFDI del mismo RFC que juntos den el
   depósito (un pago que liquida dos facturas).
7. Cada depósito va en un solo grupo, en este orden:
   a) No es ingreso: cuenta propia, préstamo documentado o devolución.
   b) Con CFDI.
   c) PPD sin complemento: coincide con una factura PPD que no tiene
      complemento de pago.
   d) Anticipo sin CFDI.
   e) Público en general (abonos de TPV): van en la factura global.
   f) Sin CFDI: todo lo demás.
8. Al revés también: lista los CFDI PUE que no tienen depósito.
9. Montos con Decimal, nunca con float.

## Qué entrega

Aquí el renglón no es por concepto sino **por depósito**: fecha, concepto,
monto, grupo, CFDI con el que se emparejó, qué hacer y fundamento. Sin CFDI:
CFF art. 59, fr. III. Si es en efectivo y pasa del umbral de efectivo, avisa que
una venta así se informa (LISR art. 76, fr. XV). Público en general: regla
2.7.1.21 de la RMF 2026. Al final, el resumen por grupo (cuántos y cuánto), el
total de depósitos y la huella.

## Lo que esto no resuelve

Este cruce responde "¿el depósito está facturado?" (CFF art. 29). El CFF art.
59, fr. III, pregunta otra cosa: "¿está registrado en la contabilidad?". Eso se
cierra contra el auxiliar de bancos. Que un depósito tenga CFDI no lo saca de la
presunción si no está registrado.

“No es ingreso” no es la prueba: la prueba es el estado de cuenta de origen, el
contrato o el CFDI de egreso. Y qué es cada depósito lo sabe el cliente.
