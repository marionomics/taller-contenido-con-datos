"""Cuentas del Registro de campañas (pestaña Publicaciones, exportada como CSV).

Uso:
    python analizar_registro.py registro.csv [--umbral 2]

Sólo cuenta. No escribe publicaciones.
Calcula: interacciones (me gusta + comentarios + compartidos + guardados),
tasa de interacción (interacciones / alcance), mediana, outliers
(tasa >= umbral x mediana) y resúmenes por Tema, Formato y Objetivo.
Usa sólo la biblioteca estándar de Python.
"""
import argparse
import csv
import statistics
import sys
import unicodedata


def norm(texto):
    texto = unicodedata.normalize("NFKD", str(texto)).encode("ascii", "ignore").decode()
    return "".join(c for c in texto.lower() if c.isalnum())


# nombre interno -> posibles encabezados (normalizados)
COLUMNAS = {
    "fecha": ["fecha"],
    "formato": ["formato"],
    "tema": ["tema"],
    "gancho": ["ganchoprimeralinea", "gancho"],
    "objetivo": ["objetivo"],
    "alcance": ["alcance", "cuentasalcanzadas"],
    "likes": ["megusta", "likes"],
    "comentarios": ["comentarios"],
    "compartidos": ["compartidos", "vecesquesecompartio"],
    "guardados": ["guardados"],
    "visitas": ["visitasalperfil"],
    "inversion": ["inversionenanuncios", "inversion"],
    "ventas": ["ventasatribuidas", "ventas"],
}


def numero(valor):
    s = str(valor or "").strip().replace("$", "").replace("%", "").replace(" ", "")
    if not s or s in {"-", "—"}:
        return None
    # "1,408" (miles) -> 1408 ; "3,5" (decimal) -> 3.5
    if "," in s and "." not in s:
        partes = s.split(",")
        s = s.replace(",", "") if len(partes[-1]) == 3 else s.replace(",", ".")
    else:
        s = s.replace(",", "")
    try:
        return float(s)
    except ValueError:
        return None


def leer(ruta):
    with open(ruta, encoding="utf-8-sig", newline="") as f:
        muestra = f.read(4096)
        f.seek(0)
        try:
            dialecto = csv.Sniffer().sniff(muestra, delimiters=",;\t")
        except csv.Error:
            dialecto = csv.excel
        lector = csv.reader(f, dialecto)
        filas = list(lector)
    if not filas:
        sys.exit("El CSV está vacío.")
    encabezados = [norm(h) for h in filas[0]]
    indice = {}
    for clave, opciones in COLUMNAS.items():
        for op in opciones:
            if op in encabezados:
                indice[clave] = encabezados.index(op)
                break
    faltan = [c for c in ("alcance", "likes") if c not in indice]
    if faltan:
        sys.exit(f"No encontré las columnas {faltan}. Encabezados leídos: {filas[0]}")

    pubs = []
    for fila in filas[1:]:
        def get(clave):
            i = indice.get(clave)
            return fila[i].strip() if i is not None and i < len(fila) else ""
        alcance = numero(get("alcance"))
        if not alcance:
            continue  # fila vacía o sin alcance
        inter = sum(numero(get(k)) or 0 for k in ("likes", "comentarios", "compartidos", "guardados"))
        inversion = numero(get("inversion")) or 0
        ventas = numero(get("ventas")) or 0
        pubs.append({
            "fecha": get("fecha"), "formato": get("formato") or "(sin formato)",
            "tema": get("tema") or "(sin tema)", "objetivo": get("objetivo") or "(sin objetivo)",
            "gancho": get("gancho"), "alcance": alcance, "interacciones": inter,
            "tasa": inter / alcance, "guardados": numero(get("guardados")) or 0,
            "compartidos": numero(get("compartidos")) or 0,
            "inversion": inversion, "ventas": ventas,
            "retorno": (ventas - inversion) / inversion if inversion else None,
        })
    return pubs


def pct(x):
    return f"{x * 100:.1f}%"


def resumen(pubs, campo):
    grupos = {}
    for p in pubs:
        grupos.setdefault(p[campo], []).append(p)
    print(f"\n## Por {campo}")
    print(f"{'':<22}{'n':>4}{'tasa mediana':>14}{'alcance mediano':>17}{'ventas':>10}")
    for nombre, g in sorted(grupos.items(), key=lambda kv: -statistics.median(p["tasa"] for p in kv[1])):
        aviso = "  (muestra chica)" if len(g) < 3 else ""
        print(f"{nombre[:21]:<22}{len(g):>4}{pct(statistics.median(p['tasa'] for p in g)):>14}"
              f"{statistics.median(p['alcance'] for p in g):>17,.0f}{sum(p['ventas'] for p in g):>10,.0f}{aviso}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv")
    ap.add_argument("--umbral", type=float, default=2.0, help="veces la mediana para outlier (default 2)")
    args = ap.parse_args()

    pubs = leer(args.csv)
    if not pubs:
        sys.exit("No hay publicaciones con alcance capturado.")
    mediana = statistics.median(p["tasa"] for p in pubs)
    print(f"# Registro de campañas: {len(pubs)} publicaciones")
    if len(pubs) < 15:
        print("Aviso: con menos de 15 publicaciones, todo lo que sigue son pistas, no conclusiones.")
    print(f"Tasa de interacción mediana: {pct(mediana)}  ·  umbral de outlier: {args.umbral}x = {pct(mediana * args.umbral)}")

    print("\n## Todas las publicaciones (de mayor a menor tasa)")
    for p in sorted(pubs, key=lambda p: -p["tasa"]):
        veces = p["tasa"] / mediana if mediana else 0
        marca = "  << OUTLIER" if mediana and veces >= args.umbral else ""
        print(f"- {p['fecha']} | {p['formato']} | {p['tema']} | obj: {p['objetivo']} | "
              f"alcance {p['alcance']:,.0f} | tasa {pct(p['tasa'])} ({veces:.1f}x) | "
              f"guardados {p['guardados']:.0f} | compartidos {p['compartidos']:.0f}{marca}")
        print(f"    gancho: {p['gancho']}")

    for campo in ("tema", "formato", "objetivo"):
        resumen(pubs, campo)

    print("\n## Cada objetivo con su métrica")
    por_obj = {}
    for p in pubs:
        por_obj.setdefault(norm(p["objetivo"]), []).append(p)
    if "alcance" in por_obj:
        mejor = max(por_obj["alcance"], key=lambda p: p["alcance"])
        print(f"- Alcance -> mayor alcance: {mejor['fecha']} '{mejor['gancho']}' ({mejor['alcance']:,.0f})")
    if "interaccion" in por_obj:
        mejor = max(por_obj["interaccion"], key=lambda p: p["tasa"])
        print(f"- Interacción -> mayor tasa: {mejor['fecha']} '{mejor['gancho']}' ({pct(mejor['tasa'])})")
    if "venta" in por_obj:
        con_venta = [p for p in por_obj["venta"] if p["ventas"]]
        if con_venta:
            mejor = max(con_venta, key=lambda p: p["ventas"])
            ret = f", retorno {pct(mejor['retorno'])}" if mejor["retorno"] is not None else ""
            print(f"- Venta -> más ventas atribuidas: {mejor['fecha']} '{mejor['gancho']}' (${mejor['ventas']:,.0f}{ret})")
        else:
            print("- Venta -> ninguna publicación de venta tiene ventas atribuidas capturadas.")
    inversion = sum(p["inversion"] for p in pubs)
    if inversion:
        ventas = sum(p["ventas"] for p in pubs)
        print(f"\nInversión total en anuncios: ${inversion:,.0f} · ventas atribuidas: ${ventas:,.0f} "
              f"(aproximadas: atribuir ventas a una publicación es inexacto en negocios pequeños)")


if __name__ == "__main__":
    main()
