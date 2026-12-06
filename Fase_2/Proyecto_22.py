from Proyecto_11 import leer_fasta
from collections import Counter
from pathlib import Path
import sys
sys.path.append("Fase_1")
from Proyecto_6 import validar_secuencia #type: ignore
import textwrap

# ----- FUNCIONES --------
def analisis_secuencia(secuencia):
    contador = Counter(secuencia)
    longitud = len(secuencia)
    
    formula = 100 / longitud
    gc = (contador["G"] + contador["C"]) * 100 / (contador["A"] + contador["T"] + contador["G"] + contador["C"])
    datos = {
        "secuencia": secuencia,
        "porcentaje_gc": round(gc, 2),
        "longitud": longitud,
        "bases": {"A": contador["A"], "T": contador["T"], "G": contador["G"], "C": contador["C"]},
        "porcentaje_bases": {"A": round(contador["A"] * formula, 2), "T": round(contador["T"] * formula, 2), "G": round(contador["G"] * formula, 2), "C": round(contador["C"] * formula, 2)},
        }
    
    bases_ambiguas = {"N": contador["N"], "R": contador["R"], "Y": contador["Y"], "W": contador["W"], "S": contador["S"],}
    
    if any(bases_ambiguas.values()):
        datos.update(
        {
            "bases_ambiguas": bases_ambiguas,
            "porcentaje_bases_ambiguas": {"N": round(contador["N"] * formula, 2), "R": round(contador["R"] * formula, 2), "Y": round(contador["Y"] * formula, 2), "W": round(contador["W"] * formula, 2), "S": round(contador["S"] * formula, 2)}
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
        for i in range(len(datos_fasta)):
            secuencia = datos_fasta[i]["secuencia"]
            contenido = Path(ruta).read_text()
            estado = validar_secuencia(secuencia)
            
            # --- Dentro del FASTA
            if not secuencia: 
                print("No se ha encontrado la secuencia")
                continue
            
            if not contenido:
                print("El archivo está vacío")
            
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
                    - GC%: {analisis["porcentaje_gc"]}%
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