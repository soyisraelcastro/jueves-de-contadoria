# Mismo aguinaldo, dos retenciones: el aguinaldo 2026 con un script

Jueves de ContadorIA · 3 de diciembre de 2026 · Clase práctica. Primer
episodio de la serie “Cierre de año sin sustos”.

La idea en una línea: **lo que es cálculo va en el programa; lo que es
criterio va en un archivo que decides tú.** El programa lee la tarifa, la
nómina y tus parámetros, calcula la retención por los dos caminos que da la
ley y te los enseña lado a lado.

Necesitas Claude con **“Ejecución de código y creación de archivos”**
encendido (Configuración, Capacidades).

---

## 1. El prompt

Sube al chat los tres archivos, `nomina-aguinaldo-2026-ficticio.csv`,
`tarifa-art96-2026.csv` y `parametros-aguinaldo-2026.csv`, y pega esto:

```
No calcules tú el aguinaldo. Escribe un script de Python que lo calcule,
córrelo y enséñame el resultado.

Reglas del script:
1. La tarifa mensual se lee de tarifa-art96-2026.csv (Anexo 8 de la RMF 2026,
   apartado B, fracción V). No escribas ninguna tarifa de memoria.
2. La unidad del exento, los días exentos, el año y el límite del subsidio se
   leen de parametros-aguinaldo-2026.csv. No escribas ninguno de memoria.
3. Aguinaldo = salario_diario × dias_aguinaldo × (días del año desde la fecha
   de ingreso, o desde el 1 de enero, hasta el 31 de diciembre ÷ 365).
   Exento = el menor entre el aguinaldo y unidad_exencion × dias_exentos.
   Gravado = aguinaldo − exento.
4. Calcula la retención por los DOS caminos, en columnas lado a lado, sin
   escoger uno:
   a) Art. 96 LISR: ISR(sueldo_mensual + gravado) − ISR(sueldo_mensual).
   b) Art. 174 RLISR: I = gravado ÷ 365 × 30.4; II = ISR(sueldo + I);
      III = II − ISR(sueldo); tasa = III ÷ I; retención = gravado × tasa.
5. Montos con Decimal. El impuesto marginal se redondea a centavos, mitad
   hacia arriba.
6. Si el sueldo mensual no pasa del límite del subsidio, no calcules la
   retención: márcalo REVISAR (puede aplicar el subsidio para el empleo) y
   déjalo fuera de los totales.
7. Antes de calcular, valida que la tarifa no tenga huecos entre renglones.
8. Por empleado: días en el año, aguinaldo, exento, gravado, retención por
   cada camino, la diferencia y una columna de fundamento.
9. Al final: cuántos se calcularon, cuántos quedan por revisar, el total por
   cada camino, la diferencia y una huella SHA-256 (los primeros 12
   caracteres) del CSV de resultado.

Entrégame el script para descargar y el CSV de resultado.
```

## 2. Las tres pruebas

```
Explícame el renglón del Empleado 04 por los dos caminos, como si lo
calculara a mano.
```

```
Córrelo otra vez, sin cambiar nada, y compara la huella con la anterior.
```

```
El Empleado 08 tiene 15 días de aguinaldo, no 30. Cambia solo ese dato y
vuelve a correr. Dime qué renglones cambiaron.
```

## 3. Qué tiene que salir

| | Art. 96 LISR | Art. 174 RLISR |
|---|---|---|
| Retención (12 calculados) | **$72,615.26** | **$66,870.26** |
| Diferencia | | **$5,745.00** |
| Con el Empleado 08 a 15 días | **$67,061.43** | **$62,401.53** |

Uno a revisar (subsidio): el Empleado 13. Tope exento con la UMA 2026:
117.31 × 30 = **$3,519.30**.

La prueba a mano del Empleado 04: aguinaldo 465.00 × 15 = 6,975.00; exento
3,519.30; gravado 3,455.70.

- Art. 96: ISR(17,405.70) = 1,833.92 − 1,228.00 = **605.92**.
- Art. 174: 3,455.70 ÷ 365 × 30.4 = 287.82; ISR(14,237.82) = 1,274.05;
  1,274.05 − 1,228.00 = 46.05; tasa 46.05 ÷ 287.82 = 15.9996 %;
  3,455.70 × 15.9996 % = **552.90**.

## 4. Lo que este script sí hace y lo que no

- **Sí:** calcula el aguinaldo, la parte exenta y la retención por los dos
  caminos, igual cada vez, con un renglón auditable por empleado.
- **No:** escoge el método. El art. 174 es una opción del patrón.
- **No:** decide la unidad del exento. El art. 93, fr. XIV de la LISR dice
  “salario mínimo”; la práctica general usa la UMA. Es tu criterio, y vive en
  el archivo de parámetros.
- **No:** descuenta faltas ni incapacidades de la proporción.
- **No:** calcula el subsidio para el empleo. Lo señala.

Al final del año el ajuste anual (art. 97 LISR) empareja: el método cambia
cuánto se lleva el trabajador en diciembre, no el impuesto del año.

Claude escribe y corre el programa. **Tú decides el criterio y firmas.**

## Fuentes

- Aguinaldo: LFT art. 87 (vigencia 2026, última reforma DOF 14-05-2026).
- Exención: LISR art. 93, fr. XIV (vigencia 2026, última reforma DOF
  01-04-2024).
- Retención opcional: RLISR art. 174 (última reforma DOF 06-05-2016).
- Tarifa: Anexo 8 de la RMF 2026, apartado B, fracción V, DOF 28-12-2025.
- UMA 2026: diaria $117.31, vigente desde el 1 de febrero de 2026 (INEGI, DOF
  09-01-2026).
- Límite del subsidio para el empleo, $11,492.66 mensuales: reforma al decreto
  publicada en el DOF el 31-12-2025.
