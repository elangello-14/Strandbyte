from Proyecto_11 import leer_fasta
from collections import Counter
from pathlib import Path
import sys
sys.path.append("Fase_1")
from Proyecto_6 import validar_secuencia #type: ignore
import textwrap

# ----- FUNCIONES --------
def analisis_secuencia(secuencia):
    if not secuencia.strip():
        return "La secuencia no existe"
    
    contador = Counter(secuencia)
    longitud = len(secuencia)
    division_porcentaje = 100 / longitud
    bases_ambiguas = {"N": contador["N"], "R": contador["R"], "Y": contador["Y"], "W": contador["W"], "S": contador["S"]}
    bases_canonicas =  contador["A"] + contador["T"] + contador["G"] + contador["C"]
    
    if bases_canonicas:
        gc = (contador["G"] + contador["C"]) * 100 / bases_canonicas
    else:
        gc = 0
    
    datos = {
        "secuencia": secuencia,
        "porcentaje_gc": round(gc, 2),
        "longitud": longitud,
        "bases": {"A": contador["A"], "T": contador["T"], "G": contador["G"], "C": contador["C"]},
        "bases_canonicas_cantidad": bases_canonicas,
        "porcentaje_bases": {"A": round(contador["A"] * division_porcentaje, 2), "T": round(contador["T"] * division_porcentaje, 2), "G": round(contador["G"] * division_porcentaje, 2), "C": round(contador["C"] * division_porcentaje, 2)}
        }
    
    if any(bases_ambiguas.values()):
        datos.update(
        {
            "bases_ambiguas": bases_ambiguas,
            "porcentaje_bases_ambiguas": {"N": round(contador["N"] * division_porcentaje, 2), "R": round(contador["R"] * division_porcentaje, 2), "Y": round(contador["Y"] * division_porcentaje, 2), "W": round(contador["W"] * division_porcentaje, 2), "S": round(contador["S"] * division_porcentaje, 2)}
            }
        )
    
        return datos

# ---- INPUTS Y RESULTADOS ----
if __name__ == "__main__":
    ruta = input("Introduce la ruta del archivo FASTA: ")
    archivo = Path(ruta)
    
    # --- Validación del FASTA
    try:
        datos_fasta = leer_fasta(archivo)
    
    except FileNotFoundError:
        print("La ruta no es correcta")
    
    else:
        for datos in datos_fasta:
            secuencia = datos["secuencia"]
            estado = validar_secuencia(secuencia)
            
            # --- Dentro del FASTA
            if not secuencia: 
                print("No se ha encontrado la secuencia")
                continue
            
            # --- Estado de la secuencia y resultados
            if not estado:
                print("La secuencia es incorrecta")
                
            elif estado == "True_chars_ambiguos":
                analisis = analisis_secuencia(secuencia)
                resultado_ambiguo = textwrap.dedent(f'''
                ------------------------------------                                    
                <<< Análisis ambiguo >>>
                Secuencia: {analisis["secuencia"]}
                    - Longitud: {analisis["longitud"]} nt
                    - GC%: {analisis["porcentaje_gc"]}% ({analisis["bases"]["G"] + analisis["bases"]["C"]}/{analisis["bases_canonicas_cantidad"]} bases canónicas)
                    - Conteo de bases:
                        A: {analisis["bases"]["A"]} ({analisis["porcentaje_bases"]["A"]}%)
                        T: {analisis["bases"]["T"]} ({analisis["porcentaje_bases"]["T"]}%)
                        G: {analisis["bases"]["G"]} ({analisis["porcentaje_bases"]["G"]}%)
                        C: {analisis["bases"]["C"]} ({analisis["porcentaje_bases"]["C"]}%)
                        N: {analisis["bases_ambiguas"]["N"]} ({analisis["porcentaje_bases_ambiguas"]["N"]}%)
                        R: {analisis["bases_ambiguas"]["R"]} ({analisis["porcentaje_bases_ambiguas"]["R"]}%)
                        Y: {analisis["bases_ambiguas"]["Y"]} ({analisis["porcentaje_bases_ambiguas"]["Y"]}%)
                        W: {analisis["bases_ambiguas"]["W"]} ({analisis["porcentaje_bases_ambiguas"]["W"]}%)
                        S: {analisis["bases_ambiguas"]["S"]} ({analisis["porcentaje_bases_ambiguas"]["S"]}%)
                ------------------------------------ 
                ''')
                print(resultado_ambiguo)
            
            else:
                analisis = analisis_secuencia(secuencia)
                resultado = textwrap.dedent(f'''
                ------------------------------------
                Secuencia: {analisis["secuencia"]}
                    - Longitud: {analisis["longitud"]} nt
                    - GC%: {analisis["porcentaje_gc"]}%
                    - Conteo de bases:
                        A: {analisis["bases"]["A"]} ({analisis["porcentaje_bases"]["A"]}%)
                        T: {analisis["bases"]["T"]} ({analisis["porcentaje_bases"]["T"]}%)
                        G: {analisis["bases"]["G"]} ({analisis["porcentaje_bases"]["G"]}%)
                        C: {analisis["bases"]["C"]} ({analisis["porcentaje_bases"]["C"]}%)
                ------------------------------------
                ''')
                print(resultado)