# Depósitos sin CFDI: el estado de cuenta contra lo facturado, con un script

Jueves de ContadorIA · 10 de diciembre de 2026 · Clase práctica. Segundo
episodio de la serie “Cierre de año sin sustos”.

La idea en una línea: **un depósito que no está en tu contabilidad se presume
ingreso, salvo prueba en contrario** (CFF art. 59, fr. III). El banco no sabe
qué es cada depósito; tú sí. El programa los empareja con los CFDI y te deja
la lista de lo que todavía no tiene explicación, **antes de que lo cruce el
SAT**.

Y lo mismo que con el aguinaldo: **lo que es cálculo va en el programa; lo que
es criterio va en un archivo que decides tú.** La tolerancia, los días de
ventana, cuáles son tus cuentas propias y qué préstamo tiene contrato no los
adivina el programa: los lee de `criterios-conciliacion.csv`.

Necesitas Claude con **“Ejecución de código y creación de archivos”**
encendido (Configuración, Capacidades).

---

## 1. El prompt

Sube al chat los tres archivos de `datos/`:
`estado-de-cuenta-noviembre-2026-ficticio.csv`,
`cfdi-emitidos-noviembre-2026-ficticio.csv` y `criterios-conciliacion.csv`, y
pega esto:

```
No concilies tú. Escribe un script de Python que concilie los depósitos del
estado de cuenta contra los CFDI emitidos, córrelo y enséñame el resultado.

Reglas del script:
1. Todo criterio se lee de criterios-conciliacion.csv: tolerancia en pesos,
   días de ventana antes y después del depósito, cuentas propias, préstamos
   documentados, palabras clave y umbrales. No escribas ninguno de memoria.
2. Solo los depósitos. Los retiros no se tocan.
3. Un depósito y un CFDI se emparejan si son del mismo RFC, la diferencia no
   pasa de la tolerancia y la fecha del CFDI cae en la ventana. Se emparejan
   ingresos PUE y complementos de pago (tipo P). Cada CFDI se usa una vez.
4. Si un CFDI no alcanza, prueba con dos CFDI del mismo RFC que juntos den
   el depósito (un pago que liquida dos facturas).
5. Clasifica cada depósito en un solo grupo, en este orden:
   a) No es ingreso: cuenta propia, préstamo documentado o devolución.
   b) Con CFDI.
   c) PPD sin complemento: coincide con una factura PPD que no tiene
      complemento de pago.
   d) Anticipo sin CFDI.
   e) Público en general (abonos de TPV): van en la factura global.
   f) Sin CFDI: todo lo demás.
6. A cada depósito ponle qué hacer y su fundamento. Sin CFDI: CFF art. 59,
   fr. III. Si es en efectivo y pasa del umbral de efectivo, avisa que una
   venta así se informa (LISR art. 76, fr. XV). Público en general: regla
   2.7.1.21 de la RMF 2026.
7. Al revés también: lista los CFDI PUE que no tienen depósito.
8. Montos con Decimal.
9. Al final: el resumen por grupo (cuántos y cuánto), el total de depósitos
   y una huella SHA-256 (los primeros 12 caracteres) del CSV de resultado.
   El CSV no lleva fecha ni hora de ejecución.

Entrégame el script para descargar y el CSV de resultado.
```

## 2. Las tres pruebas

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

## 3. Qué tiene que salir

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

## 4. Lo que este script sí hace y lo que no

- **Sí:** empareja cada depósito con su CFDI, igual cada vez, y te deja la
  lista corta de lo que no tiene explicación, con qué hacer y su fundamento.
- **No:** decide qué es un depósito. Que el dinero de Jorge Martínez sea un
  préstamo lo sabes tú, con el contrato en la mano.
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
