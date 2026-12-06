import random

#gera o arquivo no formato certo
#conexa = true pra ter conectividade
#conexa - false pra dividir os vertices sem ter ligacao entre eles
def gerar_rede(nome_arquivo, n, m, conexa=True, semente=42, peso_max=1000):

    rng = random.Random(semente)
    existentes = set()
    arestas = []

    def adicionar(a, b):
        chave = (min(a, b), max(a, b))
        if a == b or chave in existentes:
            return False
        existentes.add(chave)
        arestas.append((a, b, rng.randint(1, peso_max)))
        return True

    if conexa:
        grupos = [list(range(1, n + 1))]
    else:
        meio = n // 2
        grupos = [list(range(1, meio + 1)), list(range(meio + 1, n + 1))]

    # arvore aleatoria dentro de cada grupo, garante conexão interna
    for g in grupos:
        rng.shuffle(g)
        for i in range(1, len(g)):
            adicionar(g[i], g[rng.randrange(i)])

    # arestas extras aleatorias
    while len(arestas) < m:
        g = rng.choice(grupos)
        adicionar(rng.choice(g), rng.choice(g))

    rng.shuffle(arestas)
    with open(nome_arquivo, "w", encoding="utf-8") as f:
        f.write(f"{n} {m}\n")
        for a, b, c in arestas:
            f.write(f"{a} {b} {c}\n")