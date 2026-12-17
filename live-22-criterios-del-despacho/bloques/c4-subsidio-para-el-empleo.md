# C4 · Subsidio para el empleo

**C · Nómina y cierre de año** · Úsalo en: clientes con trabajadores de ingresos bajos.

## Qué decides

Qué hace Claude cuando un trabajador queda cerca o debajo del tope. Si no lo
escribes, puede ignorarlo o aplicarlo con la mecánica vieja de la tabla.

## Copia esto a tu carpeta `criterios/`

Cambia cada `[ELIGE: ...]` por tu decisión y borra las opciones que no uses.
Un bloque con un `[ELIGE]` sin resolver obliga a Claude a adivinar, que es
justo lo que este archivo evita.

```markdown
## Subsidio para el empleo
- Los parámetros salen de leyes-mx (`obtener_subsidio_empleo`) o del CSV del
  proyecto, con la fecha del decreto. Nunca de la tabla anterior a mayo de 2024.
- Si el ingreso del mes de un trabajador no pasa del tope, [ELIGE: calcúlalo
  con el decreto vigente | márcalo como "revisar subsidio" y no lo calcules].
- En enero, el porcentaje y la UMA cambian: usa los del mes que se paga.
```

## Fundamento

Decreto del subsidio para el empleo (DOF 01-05-2024) con su reforma del DOF
31-12-2025: desde el 1-ene-2026 el tope de ingresos mensuales es $11,492.66 y
el subsidio mensual máximo es la UMA mensual por 15.02% (15.59% en enero de
2026). Se aplica contra el ISR del art. 96 de la LISR.

## Pruébalo

"¿Le aplica subsidio al trabajador de intendencia?" Tiene que decirte de qué
decreto sacó el tope.
