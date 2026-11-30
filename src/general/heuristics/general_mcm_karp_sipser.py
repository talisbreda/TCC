"""
Emparelhamento de Cardinalidade Máxima em Grafos Gerais
Algoritmo: Karp-Sipser (regra dos vértices de grau 1), em tempo linear

Complexidade de tempo:  O(V + E)
Complexidade de espaço: O(V + E)
Tipo: Aproximado (garantia de 1/2; frequentemente ótimo em grafos esparsos)

Descrição:
    Aplica repetidamente, nesta ordem de prioridade:

      1. se existe vértice v de grau 1, emparelha v com seu único vizinho u e
         remove os dois. A escolha é segura: algum emparelhamento máximo
         contém {u, v}. O argumento de troca não usa a bipartição, então vale
         em grafos gerais;
      2. senão, escolhe uma aresta arbitrária, emparelha seus extremos e os
         remove. É o único passo que pode perder a otimalidade.

    O laço termina quando o grafo residual não tem arestas, então o resultado
    é maximal e tem pelo menos metade da cardinalidade máxima.

    Diferença para a versão bipartida (`src/mcm/heuristics/
    bipartite_mcm_karp_sipser.py`, O(V·E)): aqui os vértices de grau 1 ficam
    numa pilha, alimentada sempre que um grau cai para 1 e validada na
    retirada, e a regra 2 usa um ponteiro que só avança, pois um vértice
    removido ou de grau 0 nunca volta a ter arestas. Cada aresta é removida uma
    única vez, o que dá O(V + E), a complexidade descrita no texto (decisão D11
    da spec técnica).

Fonte:
    R. M. Karp, M. Sipser, "Maximum matchings in sparse random graphs",
    22nd Annual Symposium on Foundations of Computer Science (FOCS), 1981,
    pp. 364-375.

Representação do grafo:
    - n: número de vértices (0..n-1)
    - edges: lista de tuplas (u, v)
"""


def max_cardinality_matching_karp_sipser_general(n, edges):
    """
    Emparelhamento maximal pela heurística de Karp-Sipser, em O(V + E).

    Retorno:
        size     : cardinalidade do emparelhamento
        matching : lista de tuplas (u, v) com u < v
    """
    adj = [set() for _ in range(n)]
    for u, v in edges:
        if u != v:
            adj[u].add(v)
            adj[v].add(u)

    removido = [False] * n
    grau1 = [w for w in range(n) if len(adj[w]) == 1]
    grau1.reverse()          # retira na ordem crescente de índice
    ponteiro = 0             # regra 2: primeiro vértice que ainda pode ter arestas
    matching = []

    def remove(w):
        """Remove w do grafo residual e empilha vizinhos que caem para grau 1."""
        removido[w] = True
        for x in adj[w]:
            adj[x].discard(w)
            if len(adj[x]) == 1:
                grau1.append(x)
        adj[w] = set()

    def emparelha(a, b):
        matching.append((a, b) if a < b else (b, a))
        remove(a)
        remove(b)

    while True:
        # Regra 1: vértice de grau 1 (entradas obsoletas são descartadas).
        while grau1:
            v = grau1.pop()
            if not removido[v] and len(adj[v]) == 1:
                emparelha(v, next(iter(adj[v])))
                break
        else:
            # Regra 2: aresta arbitrária, a partir do primeiro vértice com arestas.
            while ponteiro < n and (removido[ponteiro] or not adj[ponteiro]):
                ponteiro += 1
            if ponteiro == n:
                break        # grafo residual sem arestas
            a = ponteiro
            emparelha(a, next(iter(adj[a])))

    return len(matching), matching


if __name__ == "__main__":
    # Caminho 0-1-2-3: a regra 1 pega (0,1) e depois (2,3), o máximo.
    print(max_cardinality_matching_karp_sipser_general(4, [(0, 1), (1, 2), (2, 3)]))
    # Ciclo de 5 vértices: não há grau 1; a regra 2 abre o ciclo e o resto sai
    # pela regra 1. Máximo = 2.
    print(max_cardinality_matching_karp_sipser_general(
        5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)]))
