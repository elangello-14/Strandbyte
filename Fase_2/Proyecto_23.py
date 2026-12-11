# ···································································
# El programa recibirá un archivo FASTA y analizará cada secuencia.

# Requisitos funcionales:
    # 1. Leer las secuencias mediante leer_fasta().
    # 2. Validar las secuencias utilizando validar_secuencia().
    # 3. Extraer todos los dinucleótidos consecutivos.
    # 4. Contabilizar las apariciones de cada dinucleótido.
    # 5. Calcular el porcentaje de cada uno respecto al total de 
    #    dinucleótidos.
    # 6. Mostrar los resultados ordenados de mayor a menor frecuencia.

# Importante: este proyecto usará únicamente secuencias 
# que contengan A, T, G y C. Si aparecen bases ambiguas, se identificarán
# y excluirán esas secuencias del análisis.
# ···································································


import sys
sys.path.append("Fase_1")
from Proyecto_11 import leer_fasta
from collections import Counter
from pathlib import Path
from Proyecto_6 import validar_secuencia #type: ignore
import textwrap


# ---------------------------------------------------------------
# CONFIGURACIONES
# ---------------------------------------------------------------

BASES_AMBIGUAS = ("N", "R", "Y", "W", "S")



# ---------------------------------------------------------------
# FUNCIONES DEL PROYECTO
# ---------------------------------------------------------------

def analisis_dinucleotidos(secuencia):
    if not secuencia.strip():
        return "La secuencia no existe"
    
    if not set(secuencia).isdisjoint(BASES_AMBIGUAS):
        return "La secuencia contiene bases ambiguas. Esta se excluye de este proyecto"
    
    dinucleotidos = [secuencia[i:i+2] for i in range(0, len(secuencia))]
    if len(dinucleotidos[-1]) == 1:
        del dinucleotidos[-1] # Eliminamos el nucleótido "suelto"
    
    cantidad_dinucleotidos = Counter(dinucleotidos)
    lista_dinucleotidos_ordenados = cantidad_dinucleotidos.most_common()
    cantidad_total_dinucleotidos = len(secuencia) - 1
    
    info_dinucleotidos = []
    for i in range(0, len(lista_dinucleotidos_ordenados)):
        dinucleotido = lista_dinucleotidos_ordenados[i][0]
        calculo_porcentaje_dinucleotido = cantidad_dinucleotidos[dinucleotido] * 100 / cantidad_total_dinucleotidos
        info_dinucleotidos.append({f"dinucleotido_{i+1}": (dinucleotido, round(calculo_porcentaje_dinucleotido, 2))})
    
    datos = {
        "cantidad_dinucleotidos": cantidad_total_dinucleotidos,
        "lista_dinucleotidos_ordenados": lista_dinucleotidos_ordenados,
        "info_dinucleotidos": info_dinucleotidos
        }
    
    return datos

print(analisis_dinucleotidos("TGCAAAATA"))


# ---------------------------------------------------------------
# PROGRAMA PRINCIPAL
# ---------------------------------------------------------------

def main():
    ruta = Path(input("Escribe la ruta del archivo FASTA: "))
    
    try:
        archivo_fasta = leer_fasta(ruta)
    
    except FileNotFoundError:
        print("La ruta no es correcta")
        return
    
    else:
        for datos in archivo_fasta:
            secuencia = datos["secuencia"]
            analisis = analisis_dinucleotidos(secuencia)
            
            for i in range(0, len(analisis["lista_dinucleotidos_ordenados"])):
                res = f"{analisis["lista_dinucleotidos_ordenados"][i][0]} ---> {analisis["lista_dinucleotidos_ordenados"][i][1]}"
            
            resultado = textwrap.dedent(f'''
            ---- ANÁLISIS DE DINUCLEÓTIDOS ----
            Secuencia de ADN: {secuencia}
            
            - Cantidad de dinucleótidos: {analisis["cantidad_dinucleotidos"]} dinucleótidos
            - Lista ordenada de dinucleótidos: 
            {"".join(analisis["lista_dinucleotidos_ordenados"])}
            
            ''')
            
            print(resultado)

main()