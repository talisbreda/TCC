"""
Emparelhamento de Cardinalidade Máxima em Grafos Gerais
Algoritmo: Crescimento de caminho (Path Growing) com pesos unitários

Complexidade de tempo:  O(V + E)
Complexidade de espaço: O(V + E)
Tipo: Aproximado (garantia de 1/2 da cardinalidade máxima)

Descrição:
    A versão de cardinalidade do crescimento de caminho é o Path Growing de
    Drake e Hougardy aplicado com todos os pesos iguais a 1 (Seção
    p:h_path_growing_card do texto). Este arquivo é só um adaptador: atribui
    peso 1 a cada aresta e chama a implementação ponderada já avaliada,
    `general_path_growing.py` (Algoritmo alg:path_growing). Com pesos iguais, a
    "aresta mais pesada" do passo de crescimento é qualquer aresta disponível,
    e o retorno é o maior entre os dois emparelhamentos alternados. A garantia
    de 1/2 é o caso particular da garantia ponderada (Drake e Hougardy,
    Teorema 2).

Fonte:
    D. E. Drake, S. Hougardy, "A simple approximation algorithm for the
    weighted matching problem", Information Processing Letters 85 (2003)
    211-213.

Representação do grafo:
    - n: número de vértices (0..n-1)
    - edges: lista de tuplas (u, v)
"""

import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location(
    "general_path_growing", Path(__file__).resolve().parent / "general_path_growing.py")
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
_path_growing_ponderado = _mod.max_weight_matching_path_growing


def max_cardinality_matching_path_growing(n, edges):
    """
    Emparelhamento pelo crescimento de caminho, com pesos unitários.

    Retorno:
        size     : cardinalidade do emparelhamento
        matching : lista de tuplas (u, v) com u < v
    """
    _, matching = _path_growing_ponderado(n, [(u, v, 1) for u, v in edges])
    return len(matching), matching


if __name__ == "__main__":
    print(max_cardinality_matching_path_growing(4, [(0, 1), (1, 2), (2, 3)]))
