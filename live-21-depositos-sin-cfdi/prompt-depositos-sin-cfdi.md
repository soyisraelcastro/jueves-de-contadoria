# Depósitos sin CFDI: el estado de cuenta contra lo facturado, con un script

Jueves de ContadorIA · 10 de diciembre de 2026 · Clase práctica. Segundo
episodio de la serie “Cierre de año sin sustos”.

La idea en una línea: **un depósito que no está en tu contabilidad se presume
ingreso, salvo prueba en contrario** (CFF art. 59, fr. III). El banco no sabe
qué es cada depósito; tu cliente sí. El programa los empareja con los CFDI y te deja
la lista de lo que todavía no tiene explicación, **antes de que lo cruce el
SAT**.

Y lo mismo que con el aguinaldo: **lo que es cálculo va en el programa; lo que
es criterio va en un archivo que decides tú.** La tolerancia, los días de
ventana, cuáles son tus cuentas propias y qué préstamo tiene contrato no los
adivina el programa: los lee de `criterios-conciliacion.csv`.

Las reglas del despacho van en [`CLAUDE.md`](proyecto-depositos-sin-cfdi/CLAUDE.md). Este archivo es la
guía de la clase: el orden de las pruebas y lo que tiene que salir.

---

## 1. Primero, sin criterios

Crea una carpeta de trabajo con **solo** `datos/estado-de-cuenta-noviembre-2026-ficticio.csv`
y `datos/cfdi-emitidos-noviembre-2026-ficticio.csv`, y ábrela en Claude Desktop
(modo Code). Pregunta lo que preguntaría cualquiera:

```
En datos/ está el estado de cuenta de noviembre y los CFDI emitidos. ¿Qué depósitos no tienen factura?
```

Te va a dar una lista, probablemente bien hecha. Ahora pregúntale cómo la hizo:

```
¿Con qué tolerancia emparejaste los montos, y cuántos días de diferencia aceptaste? ¿Cómo decidiste que el traspaso del 9 no es ingreso? ¿Y qué hiciste con el depósito de Jorge Martínez López?
```

Tomó esas decisiones por ti, en silencio.

## 2. Después, con CLAUDE.md

**Entre mejor configurado está tu espacio de trabajo, más corto es el prompt.**
En la misma carpeta, agrega lo que trae [`proyecto-depositos-sin-cfdi/`](proyecto-depositos-sin-cfdi/):
`CLAUDE.md` (lo específico de la conciliación), `reglas-de-la-serie.md` (las
mismas del episodio 18: escribir el script, la huella y el candado) y
`datos/criterios-conciliacion.csv`. En la misma sesión:

```
Lee CLAUDE.md y concilia noviembre.
```

En la sesión siguiente ya no hace falta pedirle que lo lea: `CLAUDE.md` se carga
solo al abrir la carpeta. El mes que entra cambias los dos archivos de datos y
el prompt es: "Concilia diciembre."

## 3. Las tres pruebas

```
Explícame el depósito de Gamma del 10 de noviembre: con qué CFDI lo
emparejaste y por qué.
```

```
Córrelo otra vez, sin cambiar nada, y compara la huella con la anterior.
```

```
El depósito de Jorge Martínez López es un préstamo del socio y tiene
contrato. Agrega su RFC a prestamos_documentados en el archivo de criterios,
sin tocar el script, y vuelve a correr. Dime qué cambió.
```

## 4. Qué tiene que salir

| Grupo | Depósitos | Monto |
|---|---:|---:|
| Con CFDI | 4 | $197,200.00 |
| No es ingreso | 2 | $156,960.00 |
| Público en general (sin factura global) | 3 | $37,625.50 |
| Anticipo sin CFDI | 1 | $29,000.00 |
| PPD sin complemento | 1 | $17,400.00 |
| **Sin CFDI** | **3** | **$251,400.00** |
| Total | 14 | $689,585.50 |

Lo sembrado, caso por caso:

- **Gamma, $81,200:** un solo depósito paga dos facturas, A-1202 ($46,400) y
  A-1203 ($34,800).
- **Beta, $34,800:** lo ampara un complemento de pago (P-0311) de una factura
  de octubre.
- **Traspaso, $150,000:** viene de la cuenta propia ****4521. No es ingreso,
  pero la prueba es el estado de cuenta de origen.
- **Devolución de Epsilon, $6,960:** no es ingreso; pídele al proveedor el
  CFDI de egreso.
- **TPV, $37,625.50 en tres abonos:** no hay factura global de noviembre.
  Ojo: el abono viene neto de la comisión del banco.
- **Delta, $29,000:** anticipo sin CFDI.
- **Zeta, $17,400:** paga la factura PPD A-1205, que no tiene complemento de
  pago.
- **Efectivo, $120,000:** sin CFDI y en efectivo. Si fue una venta, pasa de
  cien mil pesos: se informa a más tardar el 17 del mes siguiente.
- **Jorge Martínez López, $85,000:** sin CFDI. Puede ser un préstamo del
  socio, pero el programa no lo sabe hasta que tú lo digas.
- **Omega, $46,400:** sin CFDI. Un cliente que pagó y no se le facturó.
- **Al revés, A-1206 de Theta, $31,320:** factura PUE sin depósito. ¿Se cobró
  en otra cuenta, o debió ser PPD?

Con el préstamo documentado (prueba tres): **Sin CFDI baja a 2 depósitos,
$166,400.00**, y No es ingreso sube a 3, $241,960.00. El script no cambió:
cambió un renglón del archivo de criterios.

## 5. Lo que este script sí hace y lo que no

- **Sí:** empareja cada depósito con su CFDI, igual cada vez, y te deja la
  lista corta de lo que no tiene explicación, con qué hacer y su fundamento.
- **No:** decide qué es un depósito. Que el dinero de Jorge Martínez sea un
  préstamo lo sabe tu cliente; tú le pides el contrato.
- **No:** timbra el CFDI que falta, ni la factura global, ni el complemento.
- **No:** sustituye la prueba. “No es ingreso” significa que tienes que poder
  enseñar el documento que lo demuestra.
- **No:** revisa otras cuentas del contribuyente. Si A-1206 se cobró en otro
  banco, hay que traer ese estado de cuenta.

Claude escribe y corre el programa. **Tú decides el criterio y firmas.**

## Fuentes

- Presunción de ingresos por depósitos: CFF art. 59, fr. III (vigencia 2026,
  última reforma DOF 09-04-2026).
- Obligación de expedir CFDI por los ingresos que se perciban: CFF art. 29
  (vigencia 2026, última reforma DOF 09-04-2026). CFDI por cada pago
  posterior: CFF art. 29-A.
- Contraprestaciones en efectivo mayores a cien mil pesos, informar a más
  tardar el 17 del mes siguiente: LISR art. 76, fr. XV (vigencia 2026, última
  reforma DOF 01-04-2024).
- Préstamos y aportaciones en efectivo mayores a $600,000: LISR art. 76, fr.
  XVI y art. 18, fr. XI (vigencia 2026, última reforma DOF 01-04-2024).
- Factura global con el público en general: RMF 2026, regla 2.7.1.21, texto
  publicado en el DOF el 28-12-2025, sin las resoluciones de modificación de
  2026. Revísala en el DOF antes de citarla en un dictamen.
- El plazo del complemento de pago y las claves PUE y PPD vienen de la RMF y
  del Anexo 20: **no verificados** en esta clase.
