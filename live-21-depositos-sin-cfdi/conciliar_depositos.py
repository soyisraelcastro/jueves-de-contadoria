#!/usr/bin/env python3
"""Conciliación de depósitos contra CFDI emitidos: qué depósito tiene CFDI y cuál no.

Jueves de ContadorIA, episodio 21 (10 de diciembre de 2026). Script de
referencia: el que escribe Claude en vivo será otro, con otra huella. Lo que
importa es que la huella no cambie entre una corrida y la siguiente.

Lee tres archivos de la carpeta datos/ (o de la que se pase como argumento):

  estado-de-cuenta-*.csv   fecha, concepto, rfc_ordenante, cuenta_ordenante, deposito, retiro
  cfdi-emitidos-*.csv      folio, fecha, tipo (I/P), metodo_pago, rfc_receptor, nombre_receptor, total, folio_relacionado
  criterios-conciliacion.csv  parametro, valor, quien_lo_decide

Ninguna cifra ni criterio va escrito aquí: tolerancia, días, cuentas propias,
préstamos documentados, palabras clave y umbrales salen del archivo de criterios.

Uso:  python3 conciliar_depositos.py [carpeta_datos] [carpeta_resultados]
"""

import csv
import glob
import hashlib
import io
import os
import sys
from datetime import date
from decimal import Decimal
from itertools import combinations

DATOS = sys.argv[1] if len(sys.argv) > 1 else "datos"
RESULTADOS = sys.argv[2] if len(sys.argv) > 2 else "resultados"

FUND = {
    "sin_cfdi": "CFF art. 59 fr. III: se presume ingreso, salvo prueba en contrario",
    "traspaso": "Prueba en contrario (CFF art. 59 fr. III): estado de cuenta de la cuenta de origen",
    "prestamo": "Prueba en contrario (CFF art. 59 fr. III): contrato y transferencia de origen",
    "devolucion": "Pide el CFDI de egreso al proveedor (CFF art. 29, devoluciones)",
    "publico": "RMF 2026 regla 2.7.1.21: CFDI global con RFC genérico",
    "anticipo": "CFF art. 29: CFDI por los ingresos que se perciban",
    "ppd": "CFF art. 29-A: un CFDI por cada pago posterior (complemento de pago)",
    "con_cfdi": "Conciliado",
}


def leer(patron):
    rutas = sorted(glob.glob(os.path.join(DATOS, patron)))
    if len(rutas) != 1:
        sys.exit(f"Espero un archivo {patron} en {DATOS}/ y encontré {len(rutas)}.")
    with open(rutas[0], newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def lista(valor):
    return [v.strip().upper() for v in (valor or "").split("|") if v.strip()]


def fecha(s):
    return date.fromisoformat(s)


def pesos(d):
    return f"{d:,.2f}"


crit = {r["parametro"]: r["valor"] for r in leer("criterios-conciliacion.csv")}
TOL = Decimal(crit["tolerancia_pesos"])
ANTES = int(crit["dias_cfdi_antes"])
DESPUES = int(crit["dias_cfdi_despues"])
RFC_PROPIO = crit["contribuyente_rfc"].strip().upper()
PROPIAS = lista(crit["cuentas_propias"])
PRESTAMOS = lista(crit["prestamos_documentados"])
P_TPV = lista(crit["palabras_tpv"])
P_ANT = lista(crit["palabras_anticipo"])
P_EFE = lista(crit["palabras_efectivo"])
P_DEV = lista(crit["palabras_devolucion"])
U_EFE = Decimal(crit["umbral_efectivo_aviso"])
U_PRE = Decimal(crit["umbral_prestamo_efectivo"])

depositos = [r for r in leer("estado-de-cuenta-*.csv") if (r["deposito"] or "").strip()]
cfdis = leer("cfdi-emitidos-*.csv")
for c in cfdis:
    c["_total"] = Decimal(c["total"])
    c["_usado"] = False

# Lo que se puede emparejar con un cobro: ingresos PUE y complementos de pago.
cobrables = [c for c in cfdis if c["tipo"] == "P" or (c["tipo"] == "I" and c["metodo_pago"] == "PUE")]
ppd = [c for c in cfdis if c["tipo"] == "I" and c["metodo_pago"] == "PPD"]
pagados_por_complemento = {c["folio_relacionado"] for c in cfdis if c["tipo"] == "P"}


def en_ventana(c, d):
    dias = (fecha(c["fecha"]) - fecha(d["fecha"])).days
    return -ANTES <= dias <= DESPUES


def tiene(concepto, palabras):
    return any(p in concepto.upper() for p in palabras)


def candidatos(pool, d):
    rfc = (d["rfc_ordenante"] or "").strip().upper()
    return [c for c in pool if not c["_usado"] and rfc and c["rfc_receptor"].upper() == rfc and en_ventana(c, d)]


filas = []
for d in sorted(depositos, key=lambda r: (r["fecha"], r["concepto"])):
    monto = Decimal(d["deposito"])
    concepto = d["concepto"].upper()
    rfc = (d["rfc_ordenante"] or "").strip().upper()
    cuenta = (d["cuenta_ordenante"] or "").strip().upper()
    grupo, folios, fund, nota = None, "", None, ""

    if cuenta in PROPIAS or (rfc and rfc == RFC_PROPIO):
        grupo, fund = "No es ingreso", FUND["traspaso"]
        nota = "Traspaso entre cuentas propias"
    elif rfc in PRESTAMOS:
        grupo, fund = "No es ingreso", FUND["prestamo"]
        nota = "Préstamo documentado"
        if tiene(concepto, P_EFE) and monto > U_PRE:
            nota += f"; en efectivo y mayor a {pesos(U_PRE)}: informar en 15 días (LISR art. 76 fr. XVI)"
    elif tiene(concepto, P_DEV):
        grupo, fund, nota = "No es ingreso", FUND["devolucion"], "Devolución de proveedor"
    else:
        cands = candidatos(cobrables, d)
        uno = [c for c in cands if abs(c["_total"] - monto) <= TOL]
        dos = [] if uno else [
            par for par in combinations(cands, 2)
            if abs(par[0]["_total"] + par[1]["_total"] - monto) <= TOL
        ]
        sin_complemento = [c for c in candidatos(ppd, d)
                           if c["folio"] not in pagados_por_complemento and abs(c["_total"] - monto) <= TOL]
        if uno:
            c = sorted(uno, key=lambda c: (abs(c["_total"] - monto), c["fecha"], c["folio"]))[0]
            c["_usado"] = True
            grupo, folios, fund = "Con CFDI", c["folio"], FUND["con_cfdi"]
            if c["tipo"] == "P":
                nota = f"Complemento de pago de {c['folio_relacionado']}"
        elif dos:
            par = sorted(dos, key=lambda p: (p[0]["folio"], p[1]["folio"]))[0]
            for c in par:
                c["_usado"] = True
            grupo, folios, fund = "Con CFDI", " + ".join(c["folio"] for c in par), FUND["con_cfdi"]
            nota = "Un depósito paga dos facturas"
        elif sin_complemento:
            c = sin_complemento[0]
            c["_usado"] = True
            grupo, folios, fund = "PPD sin complemento", c["folio"], FUND["ppd"]
            nota = "Emite el complemento de pago"
        elif tiene(concepto, P_ANT):
            grupo, fund, nota = "Anticipo sin CFDI", FUND["anticipo"], "Emite el CFDI del anticipo"
        elif tiene(concepto, P_TPV):
            grupo, fund = "Público en general", FUND["publico"]
            nota = "Va en la factura global del periodo (el abono de TPV viene neto de comisión)"
        else:
            grupo, fund, nota = "Sin CFDI", FUND["sin_cfdi"], "Explícalo con un documento o factúralo"
            if tiene(concepto, P_EFE) and monto > U_EFE:
                nota += f"; si es venta en efectivo mayor a {pesos(U_EFE)}, se informa a más tardar el 17 del mes siguiente (LISR art. 76 fr. XV)"

    filas.append({
        "fecha": d["fecha"],
        "concepto": d["concepto"],
        "deposito": f"{monto:.2f}",
        "grupo": grupo,
        "cfdi": folios,
        "que_hacer": nota,
        "fundamento": fund,
    })

# Facturas globales: si hay CFDI al RFC genérico, cubren los abonos de TPV.
globales = sum((c["_total"] for c in cfdis if c["rfc_receptor"].upper() == "XAXX010101000"), Decimal("0"))

sin_deposito = [c for c in cfdis if c["tipo"] == "I" and c["metodo_pago"] == "PUE" and not c["_usado"]
                and c["rfc_receptor"].upper() != "XAXX010101000"]

# Salida: el CSV es la tabla completa; la huella sale de él (sin fecha de ejecución).
buf = io.StringIO()
w = csv.DictWriter(buf, fieldnames=list(filas[0].keys()), lineterminator="\n")
w.writeheader()
w.writerows(filas)
for c in sin_deposito:
    w.writerow({"fecha": c["fecha"], "concepto": f"CFDI {c['folio']} {c['nombre_receptor']}", "deposito": "",
                "grupo": "PUE sin cobro", "cfdi": c["folio"],
                "que_hacer": "No hay depósito: ¿se cobró en otra cuenta o debió ser PPD?",
                "fundamento": "Revisa el método de pago (PUE contra PPD)"})
texto = buf.getvalue()
huella = hashlib.sha256(texto.encode("utf-8")).hexdigest()[:12]

os.makedirs(RESULTADOS, exist_ok=True)
with open(os.path.join(RESULTADOS, "conciliacion-depositos.csv"), "w", encoding="utf-8", newline="") as f:
    f.write(texto)

orden = ["Con CFDI", "No es ingreso", "Público en general", "Anticipo sin CFDI", "PPD sin complemento", "Sin CFDI"]
print(f"{'Fecha':<11} {'Depósito':>12}  {'Grupo':<20} {'CFDI':<16} Concepto")
for r in filas:
    print(f"{r['fecha']:<11} {pesos(Decimal(r['deposito'])):>12}  {r['grupo']:<20} {r['cfdi']:<16} {r['concepto']}")
    if r["que_hacer"] and r["grupo"] != "Con CFDI":
        print(f"{'':<11} {'':>12}  -> {r['que_hacer']} [{r['fundamento']}]")

print("\nResumen")
total = Decimal("0")
for g in orden:
    sub = [Decimal(r["deposito"]) for r in filas if r["grupo"] == g]
    if sub:
        print(f"  {g:<22} {len(sub):>2} depósito(s) {pesos(sum(sub)):>14}")
        total += sum(sub)
print(f"  {'Total de depósitos':<22} {len(filas):>2}             {pesos(total):>14}")

tpv = sum((Decimal(r["deposito"]) for r in filas if r["grupo"] == "Público en general"), Decimal("0"))
if tpv:
    print(f"\nFactura global: abonos de TPV {pesos(tpv)} · CFDI al RFC genérico {pesos(globales)}"
          + (" · FALTA LA FACTURA GLOBAL" if globales == 0 else ""))

if sin_deposito:
    print("\nCFDI PUE sin depósito en el estado de cuenta")
    for c in sin_deposito:
        print(f"  {c['folio']} {c['fecha']} {c['nombre_receptor']} {pesos(c['_total'])}")

print(f"\nHuella: {huella}")
