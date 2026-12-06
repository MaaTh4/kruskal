import time
import tracemalloc

from gerador import gerar_rede
from kruskal import kruskal

CENARIOS = [
    ("A - Pequena rede", "rede_A.txt", 100, 500, True),
    ("B - Rede regional", "rede_B.txt", 5000, 25000, True),
    ("C - Rede nacional", "rede_C.txt", 50000, 250000, True),
    ("D - Desconexa (teste)", "rede_D.txt", 1000, 5000, False),
]


def ler_rede(caminho):
    with open(caminho, "r", encoding="utf-8") as f:
        dados = f.read().split()
    n, m = int(dados[0]), int(dados[1])
    arestas = []
    pos = 2
    for _ in range(m):
        arestas.append((int(dados[pos]), int(dados[pos + 1]), int(dados[pos + 2])))
        pos += 3
    return n, m, arestas


def processar(caminho):
    n, m, arestas = ler_rede(caminho)
    agm, custo, comp = kruskal(n, arestas)
    return n, m, agm, custo, comp


def executar(caminho, repeticoes=5):
    # Tempo: várias repetições
    tempos = []
    for _ in range(repeticoes):
        t0 = time.perf_counter()
        resultado = processar(caminho)
        tempos.append(time.perf_counter() - t0)
    # Memória: uma execução separada com tracemalloc
    tracemalloc.start()
    processar(caminho)
    _, pico = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    n, m, agm, custo, comp = resultado
    return {
        "n": n, "m": m, "tempo": min(tempos), "tempo_medio": sum(tempos) / len(tempos),
        "memoria_mb": pico / (1024 * 1024), "selecionadas": len(agm),
        "descartadas": m - len(agm), "custo": custo, "componentes": comp,
    }


def main():
    linhas = []
    cab = (f"{'Cenário':<24}{'V':>8}{'E':>9}{'Tempo(s)':>10}{'Mem(MB)':>9}"
           f"{'Selec.':>9}{'Descart.':>10}{'Custo':>10}  Situação")
    linhas.append(cab)
    linhas.append("-" * len(cab))
    for nome, arq, n, m, conexa in CENARIOS:
        gerar_rede(arq, n, m, conexa=conexa)
        r = executar(arq)
        sit = "CONECTADA" if r["componentes"] == 1 else f"NÃO CONECTADA ({r['componentes']} grupos)"
        linhas.append(f"{nome:<24}{r['n']:>8}{r['m']:>9}{r['tempo']:>10.4f}{r['memoria_mb']:>9.1f}"
                      f"{r['selecionadas']:>9}{r['descartadas']:>10}{r['custo']:>10}  {sit}")
    texto = "\n".join(linhas)
    print(texto)
    with open("resultados_experimentos.txt", "w", encoding="utf-8") as f:
        f.write(texto + "\n")


main()