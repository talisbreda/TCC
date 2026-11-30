"""
Emparelhamento de Peso Máximo em Grafos Gerais
Algoritmo: Método guloso ordenado

Complexidade de tempo:  O(E log E)  (dominada pela ordenação)
Complexidade de espaço: O(V + E)
Tipo: Aproximado (garantia de 1/2 do peso máximo)

Descrição:
    Ordena as arestas por peso decrescente e as percorre uma vez, aceitando
    {u, v} sempre que u e v estão livres. Empates de peso mantêm a ordem da
    lista de entrada (ordenação estável).

    Garantia: cada aresta da solução ótima que fica de fora é bloqueada por uma
    aresta escolhida antes, logo de peso maior ou igual, e cada aresta escolhida
    bloqueia no máximo duas arestas da solução ótima; o peso obtido é pelo menos
    metade do ótimo (Avis, 1983; mencionado por Drake e Hougardy, 2003).

Fonte:
    D. Avis, "A survey of heuristics for the weighted matching problem",
    Networks 13 (1983) 475-493.
    D. E. Drake, S. Hougardy, "A simple approximation algorithm for the
    weighted matching problem", Information Processing Letters 85 (2003)
    211-213.

Representação do grafo:
    - n: número de vértices (0..n-1)
    - edges: lista de tuplas (u, v, w) com peso w
"""


def max_weight_matching_greedy_sorted(n, edges):
    """
    Emparelhamento pelo método guloso ordenado.

    Retorno:
        total_weight : soma dos pesos das arestas emparelhadas
        matching     : lista de tuplas (u, v) com u < v
    """
    livre = [True] * n
    total = 0
    matching = []
    for u, v, w in sorted(edges, key=lambda e: -e[2]):
        if u != v and livre[u] and livre[v]:
            livre[u] = livre[v] = False
            total += w
            matching.append((u, v) if u < v else (v, u))
    return total, matching


if __name__ == "__main__":
    # Caminho 0-1-2-3 com pesos 2, 3, 2: o guloso pega (1,2) com peso 3;
    # o ótimo é {(0,1), (2,3)}, com peso 4.
    print(max_weight_matching_greedy_sorted(4, [(0, 1, 2), (1, 2, 3), (2, 3, 2)]))
