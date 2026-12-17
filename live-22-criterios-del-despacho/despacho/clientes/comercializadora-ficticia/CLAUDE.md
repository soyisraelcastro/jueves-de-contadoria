# Comercializadora (cliente ficticio)

La misma comercializadora de la serie: 13 trabajadores, nómina mensual, una
cuenta en el banco. Los criterios del despacho están en la carpeta de arriba;
aquí solo va lo que este cliente hace distinto.

## Ficha

- Persona moral, régimen general. RFC ficticio CFI010101AA0.
- Nómina mensual. Aguinaldo: 15 días; los directivos, 30 por contrato (la
  columna `dias_aguinaldo` de `datos/nomina-aguinaldo-2026-ficticio.csv`).
- Cuenta propia: terminación 4521.
- Préstamos documentados: ninguno todavía.

## Lo que este cliente hace distinto

- **Método de retención: art. 174 del RLISR.** Lo decidió el patrón el
  1-dic-2026, por correo, para que el trabajador reciba más en diciembre. No
  muestres los dos: usa el 174 y dilo en la respuesta.

## Los datos

- Aguinaldo: `datos/nomina-aguinaldo-2026-ficticio.csv`,
  `datos/parametros-aguinaldo-2026.csv` y `datos/tarifa-art96-2026.csv`.
- Conciliación de noviembre: `datos/estado-de-cuenta-noviembre-2026-ficticio.csv`,
  `datos/cfdi-emitidos-noviembre-2026-ficticio.csv` y
  `datos/criterios-conciliacion.csv`.
