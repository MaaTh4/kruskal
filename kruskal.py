def kruskal(n, arestas):
    """
    n: número de vértices (numerados de 1 a n)
    arestas: lista de tuplas (A, B, C)
             A e B = vértices das pontas, C = peso
    Retorna: (agm, custo, componentes)
    """
    ordenadas = sorted(arestas, key=lambda aresta: aresta[2])

    pai = list(range(n + 1))
    tamanho = [1] * (n + 1)

    def find(x):
        raiz = x
        while pai[raiz] != raiz:
            raiz = pai[raiz]
        while pai[x] != raiz:
            pai[x], x = raiz, pai[x]
        return raiz

    def union(x, y):
        rx, ry = find(x), find(y)
        if rx == ry:
            return False
        if tamanho[rx] < tamanho[ry]:
            rx, ry = ry, rx
        pai[ry] = rx
        tamanho[rx] += tamanho[ry]
        return True

    agm, custo = [], 0
    for A, B, C in ordenadas:
        if union(A, B):
            agm.append((A, B, C))
            custo += C
            if len(agm) == n - 1:
                break

    componentes = n - len(agm)
    return agm, custo, componentes