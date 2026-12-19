"""Calculadora elétrica simples: corrente, queda de tensão e disjuntor sugerido.
Feita por Jean Marques — engenheiro eletricista e estudante de Eng. de Software.
"""
import math

def corrente(potencia_w, tensao_v, fp=0.92, trifasico=False):
    if trifasico:
        return potencia_w / (math.sqrt(3) * tensao_v * fp)
    return potencia_w / (tensao_v * fp)

def queda_tensao(corrente_a, comprimento_m, secao_mm2, tensao_v, trifasico=False):
    rho = 0.0178  # cobre
    fator = math.sqrt(3) if trifasico else 2
    queda_v = fator * rho * comprimento_m * corrente_a / secao_mm2
    return queda_v, queda_v / tensao_v * 100

def disjuntor_sugerido(corrente_a):
    for d in [10,16,20,25,32,40,50,63,80,100,125]:
        if d >= corrente_a * 1.25:
            return d
    return None

if __name__ == "__main__":
    p = float(input("Potência (W): ")); v = float(input("Tensão (V): "))
    tri = input("Trifásico? s/n: ").lower() == "s"
    i = corrente(p, v, trifasico=tri)
    print(f"Corrente: {i:.2f} A | Disjuntor sugerido: {disjuntor_sugerido(i)} A")
