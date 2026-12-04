from kruskal import kruskal


def main():
    # entrada rede.txt
    with open("rede.txt", "r", encoding="utf-8") as arquivo:
        dados = arquivo.read().split()

    n, m = int(dados[0]), int(dados[1])

    arestas = []
    pos = 2
    for _ in range(m):
        A, B, C = int(dados[pos]), int(dados[pos + 1]), int(dados[pos + 2])
        arestas.append((A, B, C))
        pos += 3

    agm, custo, componentes = kruskal(n, arestas)

    custo_total = sum(C for _, _, C in arestas)
    economia = custo_total - custo
    percentual = (economia / custo_total * 100) if custo_total > 0 else 0.0
    percentual_txt = f"{percentual:.2f}".replace(".", ",")

    # Monta a saída em uma lista de linhas
    linhas = []
    linhas.append("=== CONECTA BRASIL ===\n")
    linhas.append(f"Municípios analisados: {n}")
    linhas.append(f"Conexões disponíveis: {m}\n")

    linhas.append("Conexões selecionadas:\n")
    for A, B, C in agm:
        linhas.append(f"{A} - {B} | Custo: {C}")

    linhas.append("\n----------------------------\n")
    linhas.append(f"Total de conexões: {len(agm)}")
    linhas.append(f"Custo total: {custo}\n")
    linhas.append(f"Custo de todas as conexões: {custo_total}")
    linhas.append(f"Economia obtida: {economia}")
    linhas.append(f"Economia percentual: {percentual_txt}%\n")

    if componentes == 1:
        linhas.append("Situação: REDE COMPLETAMENTE CONECTADA")
    else:
        linhas.append(f"Situação: REDE NÃO CONECTADA ({componentes} grupos isolados)")

    #saida historico.txt
    with open("historico.txt", "w", encoding="utf-8") as saida:
        saida.write("\n".join(linhas) + "\n")

    print("Resultado gravado em historico.txt")


main()