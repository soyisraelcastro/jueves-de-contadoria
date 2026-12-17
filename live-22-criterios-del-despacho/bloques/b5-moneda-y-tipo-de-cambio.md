# B5 · Moneda extranjera y tipo de cambio

**B · Números** · Úsalo en: clientes con facturas, cuentas o pagos en dólares u otra moneda.

## Qué decides

Qué tipo de cambio se usa para cada cosa y de dónde sale. La ley da la regla;
de dónde lo tomas y cómo lo guardas es tuyo.

## Copia esto a tu carpeta `criterios/`

Cambia cada `[ELIGE: ...]` por tu decisión y borra las opciones que no uses.
Un bloque con un `[ELIGE]` sin resolver obliga a Claude a adivinar, que es
justo lo que este archivo evita.

```markdown
## Moneda extranjera
- Todo lo que entregues va en pesos (MXN); la moneda original va en una
  columna aparte, nunca sustituida.
- Tipo de cambio: el de adquisición de la moneda si el cliente lo tiene
  documentado; si no, el que publica Banxico en el DOF el día anterior a la
  causación. El valor sale del archivo de datos, con su fecha. No escribas
  ninguno de memoria.
- Para el CFDI en moneda extranjera uso: [ELIGE: el tipo de cambio que trae el
  CFDI | el del DOF].
- Si falta el tipo de cambio de un día, pregúntame; no uses el del día más
  cercano por tu cuenta.
```

## Fundamento

CFF art. 20, tercer párrafo: "se considerará el tipo de cambio a que se haya
adquirido la moneda extranjera de que se trate y no habiendo adquisición, se
estará al tipo de cambio que el Banco de México publique en el Diario Oficial
de la Federación el día anterior a aquél en que se causen las
contribuciones..." (vigencia 2026, última reforma DOF 09-04-2026).

## Pruébalo

Dale un depósito en dólares sin tipo de cambio en los datos. Tiene que
pedírtelo, no buscarlo.
