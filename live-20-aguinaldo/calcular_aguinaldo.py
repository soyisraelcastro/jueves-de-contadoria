"""Aguinaldo 2026: el monto, la parte exenta y la retención de ISR por los dos caminos que da la ley.

Jueves de ContadorIA · 3 de diciembre de 2026 · Clase práctica.

Uso:
    python3 calcular_aguinaldo.py nomina.csv tarifa-art96-2026.csv parametros-aguinaldo-2026.csv [resultado.csv]

Nada de la ley vive en este archivo: la tarifa (Anexo 8 RMF 2026, ap. B, fr. V),
la unidad de la exención y los días exentos se leen de los CSV. Si cambian,
cambian los CSV y el script queda igual.

Por empleado:
  1. Aguinaldo = salario_diario x dias_aguinaldo x proporción del año (LFT art. 87).
  2. Exento = hasta unidad_exencion x dias_exentos (LISR art. 93 fr. XIV). Gravado = el resto.
  3. Camino A, art. 96 LISR: ISR(sueldo + gravado) - ISR(sueldo).
  4. Camino B, art. 174 RLISR (opcional para el patrón):
       I   gravado / 365 x 30.4
       II  ISR(sueldo + I)
       III II - ISR(sueldo)
       V   tasa = III / I
       IV  retención = gravado x tasa

Lo que NO hace: el subsidio para el empleo (si el sueldo no pasa del límite,
sale REVISAR), descontar faltas o incapacidades de la proporción, ni decidir
qué unidad usar para la exención. Eso lo decides tú.
"""

import csv
import hashlib
import sys
from datetime import date
from decimal import ROUND_HALF_UP, Decimal

CENTAVO = Decimal("0.01")


def pesos(texto):
    return Decimal(str(texto).replace(",", "").strip() or "0")


def redondea(monto):
    return monto.quantize(CENTAVO, rounding=ROUND_HALF_UP)


def lee_tarifa(ruta):
    with open(ruta, newline="", encoding="utf-8-sig") as f:
        renglones = [
            {
                "renglon": int(r["renglon"]),
                "li": pesos(r["limite_inferior"]),
                "ls": pesos(r["limite_superior"]) if r["limite_superior"].strip() else None,
                "cuota": pesos(r["cuota_fija"]),
                "tasa": pesos(r["porcentaje_excedente"]) / 100,
            }
            for r in csv.DictReader(f)
        ]
    for antes, despues in zip(renglones, renglones[1:]):
        if antes["ls"] is None or despues["li"] != antes["ls"] + CENTAVO:
            sys.exit(f"La tarifa tiene un hueco entre los renglones {antes['renglon']} y {despues['renglon']}.")
    return renglones


def lee_parametros(ruta):
    with open(ruta, newline="", encoding="utf-8-sig") as f:
        p = {r["parametro"]: r["valor"] for r in csv.DictReader(f)}
    faltan = {"anio", "unidad_exencion", "dias_exentos", "limite_subsidio"} - set(p)
    if faltan:
        sys.exit(f"Faltan parámetros: {', '.join(sorted(faltan))}.")
    return p


def isr(base, tarifa):
    for r in tarifa:
        if base >= r["li"] and (r["ls"] is None or base <= r["ls"]):
            return r["cuota"] + redondea((base - r["li"]) * r["tasa"]), r["renglon"]
    sys.exit(f"Ninguna tarifa cubre la base {base}.")


def proporcion(fecha_ingreso, anio):
    inicio_anio, fin_anio = date(anio, 1, 1), date(anio, 12, 31)
    dias_anio = (fin_anio - inicio_anio).days + 1
    desde = max(date.fromisoformat(fecha_ingreso), inicio_anio)
    dias = (fin_anio - desde).days + 1
    return Decimal(dias) / Decimal(dias_anio), dias


def calcula(nomina, tarifa, p):
    anio = int(p["anio"])
    tope_exento = redondea(pesos(p["unidad_exencion"]) * pesos(p["dias_exentos"]))
    limite_subsidio = pesos(p["limite_subsidio"])
    filas = []
    for e in nomina:
        sueldo = pesos(e["sueldo_mensual"])
        prop, dias = proporcion(e["fecha_ingreso"], anio)
        aguinaldo = redondea(pesos(e["salario_diario"]) * pesos(e["dias_aguinaldo"]) * prop)
        exento = min(aguinaldo, tope_exento)
        gravado = aguinaldo - exento
        revisar = sueldo <= limite_subsidio

        isr_sueldo, _ = isr(sueldo, tarifa)
        isr_a, renglon_a = isr(sueldo + gravado, tarifa)
        ret_a = isr_a - isr_sueldo

        if gravado > 0:
            mensualizado = redondea(gravado / 365 * Decimal("30.4"))
            isr_b, _ = isr(sueldo + mensualizado, tarifa)
            diferencia = isr_b - isr_sueldo
            tasa = diferencia / mensualizado
            ret_b = redondea(gravado * tasa)
        else:
            mensualizado, tasa, ret_b = Decimal("0"), Decimal("0"), Decimal("0")

        filas.append({
            "empleado": e["empleado"],
            "dias_en_el_anio": dias,
            "aguinaldo": f"{aguinaldo:.2f}",
            "exento": f"{exento:.2f}",
            "gravado": f"{gravado:.2f}",
            "ret_art96": "" if revisar else f"{ret_a:.2f}",
            "renglon_art96": renglon_a,
            "tasa_art174": f"{tasa * 100:.4f}",
            "ret_art174": "" if revisar else f"{ret_b:.2f}",
            "diferencia": "" if revisar else f"{ret_a - ret_b:.2f}",
            "estatus": "REVISAR: sueldo dentro del límite del subsidio" if revisar else "CALCULADO",
            "fundamento": "LFT 87; LISR 93-XIV; LISR 96 y Anexo 8 RMF 2026; RLISR 174",
        })
    return filas, tope_exento


def main():
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    tarifa = lee_tarifa(sys.argv[2])
    p = lee_parametros(sys.argv[3])
    with open(sys.argv[1], newline="", encoding="utf-8-sig") as f:
        nomina = list(csv.DictReader(f))
    filas, tope = calcula(nomina, tarifa, p)

    salida = sys.argv[4] if len(sys.argv) > 4 else "resultado-aguinaldo.csv"
    with open(salida, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(filas[0]))
        w.writeheader()
        w.writerows(filas)

    print(f"Tope exento: {tope:,.2f}\n")
    for x in filas:
        print(f"{x['empleado']:<12} días {x['dias_en_el_anio']:>3}  aguinaldo {Decimal(x['aguinaldo']):>10,.2f}  "
              f"gravado {Decimal(x['gravado']):>10,.2f}  art.96 {x['ret_art96'] or '—':>9}  "
              f"art.174 {x['ret_art174'] or '—':>9}  dif {x['diferencia'] or '—':>8}  {x['estatus']}")

    calc = [x for x in filas if x["estatus"] == "CALCULADO"]
    total_a = sum(Decimal(x["ret_art96"]) for x in calc)
    total_b = sum(Decimal(x["ret_art174"]) for x in calc)
    total_ag = sum(Decimal(x["aguinaldo"]) for x in filas)
    with open(salida, "rb") as f:
        huella = hashlib.sha256(f.read()).hexdigest()[:12]
    print()
    print(f"Aguinaldo total: {total_ag:,.2f}")
    print(f"Calculados: {len(calc)} · A revisar: {len(filas) - len(calc)}")
    print(f"Retención art. 96: {total_a:,.2f} · art. 174 RLISR: {total_b:,.2f} · diferencia: {total_a - total_b:,.2f}")
    print(f"Huella del resultado: {huella}")


if __name__ == "__main__":
    main()
