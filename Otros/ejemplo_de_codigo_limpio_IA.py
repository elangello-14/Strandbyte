# ····················································································
# ATENCIÓN: Archivo generado con IA para analizar la limpieza de código profesional
# ····················································································


from collections import Counter
from pathlib import Path
import textwrap

from Proyecto_11 import leer_fasta #type: ignore
from Proyecto_6 import validar_secuencia #type: ignore


# ---------------------------------------------------------------------
# CONFIGURACIÓN
# ---------------------------------------------------------------------

BASES_CANONICAS = ("A", "T", "G", "C")
BASES_AMBIGUAS = ("N", "R", "Y", "W", "S")


# ---------------------------------------------------------------------
# FUNCIONES DE ANÁLISIS
# ---------------------------------------------------------------------

def analizar_secuencia(secuencia):
    """Calcula la composición y el contenido GC de una secuencia."""

    if not secuencia or not secuencia.strip():
        raise ValueError("La secuencia está vacía.")

    contador = Counter(secuencia)
    longitud = len(secuencia)

    bases_canonicas = sum(contador[base] for base in BASES_CANONICAS)
    bases_gc = contador["G"] + contador["C"]

    porcentaje_gc = (
        round(bases_gc * 100 / bases_canonicas, 2)
        if bases_canonicas
        else None
    )

    factor_porcentaje = 100 / longitud

    datos = {
        "secuencia": secuencia,
        "longitud": longitud,
        "porcentaje_gc": porcentaje_gc,
        "bases_canonicas": bases_canonicas,
        "bases": {
            base: contador[base]
            for base in BASES_CANONICAS
        },
        "porcentaje_bases": {
            base: round(contador[base] * factor_porcentaje, 2)
            for base in BASES_CANONICAS
        },
    }

    if any(contador[base] for base in BASES_AMBIGUAS):
        datos["bases_ambiguas"] = {
            base: contador[base]
            for base in BASES_AMBIGUAS
        }

        datos["porcentaje_bases_ambiguas"] = {
            base: round(contador[base] * factor_porcentaje, 2)
            for base in BASES_AMBIGUAS
        }

    return datos


# ---------------------------------------------------------------------
# PRESENTACIÓN DE RESULTADOS
# ---------------------------------------------------------------------

def mostrar_resultados(analisis):
    """Muestra un resumen legible del análisis."""

    porcentaje_gc = (
        f'{analisis["porcentaje_gc"]}%'
        if analisis["porcentaje_gc"] is not None
        else "N/D"
    )

    lineas = [
        "------------------------------------",
        f'Secuencia: {analisis["secuencia"]}',
        f'Longitud: {analisis["longitud"]} nt',
        f'GC%: {porcentaje_gc}',
        "Conteo de bases:",
    ]

    for base, cantidad in analisis["bases"].items():
        porcentaje = analisis["porcentaje_bases"][base]
        lineas.append(f"    {base}: {cantidad} ({porcentaje}%)")

    if "bases_ambiguas" in analisis:
        lineas.append("Bases ambiguas:")

        for base, cantidad in analisis["bases_ambiguas"].items():
            porcentaje = analisis["porcentaje_bases_ambiguas"][base]
            lineas.append(f"    {base}: {cantidad} ({porcentaje}%)")

    lineas.append("------------------------------------")

    print("\n".join(lineas))


# ---------------------------------------------------------------------
# PROGRAMA PRINCIPAL
# ---------------------------------------------------------------------

def main():
    ruta = Path(input("Introduce la ruta del archivo FASTA: "))

    try:
        registros = leer_fasta(ruta)

    except FileNotFoundError:
        print("Error: no se ha encontrado el archivo.")
        return

    if not registros:
        print("El archivo FASTA no contiene registros.")
        return

    for registro in registros:
        secuencia = registro["secuencia"]

        if not secuencia or not secuencia.strip():
            print("Advertencia: se ha encontrado una secuencia vacía.")
            continue

        estado = validar_secuencia(secuencia)

        if not estado:
            print("Error: la secuencia contiene caracteres no válidos.")
            continue

        analisis = analizar_secuencia(secuencia)
        mostrar_resultados(analisis)


if __name__ == "__main__":
    main()
