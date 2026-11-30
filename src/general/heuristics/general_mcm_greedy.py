"""
Emparelhamento de Cardinalidade Máxima em Grafos Gerais
Algoritmo: Método guloso simples

Complexidade de tempo:  O(V + E)
Complexidade de espaço: O(V) para o vetor de parceiros
Tipo: Aproximado (garantia de 1/2 da cardinalidade máxima)

Descrição:
    Percorre as arestas uma única vez, na ordem da lista de entrada, e aceita
    a aresta {u, v} sempre que u e v estão livres. O resultado é um
    emparelhamento maximal, que tem pelo menos metade da cardinalidade máxima
    em qualquer grafo, bipartido ou não (Cormen et al., Problema 35-4).

    É o Algoritmo "Método guloso simples" do capítulo de cardinalidade
    bipartida (alg:greedy_mcm); a análise de lá não usa a bipartição. A
    diferença para `src/mcm/heuristics/bipartite_mcm_greedy.py` é só a
    interface: aqui os vértices são 0..n-1, sem separação em dois lados.

Fonte:
    T. H. Cormen, C. E. Leiserson, R. L. Rivest, C. Stein, "Introduction to
    Algorithms", 3ª ed., MIT Press, 2009, Problema 35-4.
    V. V. Vazirani, "Approximation Algorithms", Springer, 2001.

Representação do grafo:
    - n: número de vértices (0..n-1)
    - edges: lista de tuplas (u, v)
"""


def max_cardinality_matching_greedy_general(n, edges):
    """
    Emparelhamento maximal pelo método guloso simples.

    Retorno:
        size     : cardinalidade do emparelhamento
        matching : lista de tuplas (u, v) com u < v
    """
    parceiro = [-1] * n
    matching = []
    for u, v in edges:
        if u != v and parceiro[u] == -1 and parceiro[v] == -1:
            parceiro[u] = v
            parceiro[v] = u
            matching.append((u, v) if u < v else (v, u))
    return len(matching), matching


if __name__ == "__main__":
    # Caminho 0-1-2-3: na ordem dada, o guloso pega (1,2) e para com 1 aresta;
    # o máximo é {(0,1), (2,3)}, com 2.
    print(max_cardinality_matching_greedy_general(4, [(1, 2), (0, 1), (2, 3)]))
