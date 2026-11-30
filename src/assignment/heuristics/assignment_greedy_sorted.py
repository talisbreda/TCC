"""
Problema de Atribuição Linear
Algoritmo: Heurística gulosa ordenada

Complexidade de tempo:  O(n² log n), isto é, O(E log E) com E = n²
Complexidade de espaço: O(n²) para a lista ordenada de posições
Tipo: Heurística (sem garantia de aproximação neste problema)

Descrição:
    Percorre as n² posições da matriz em ordem crescente de custo (empates pela
    linha e depois pela coluna) e atribui a linha i à coluna j sempre que ambas
    estão livres. Como a matriz é completa, o resultado é sempre uma atribuição
    perfeita. É o método guloso ordenado da Seção p:gulosa_ordenada, com custo
    crescente no lugar de peso decrescente.

    Ao contrário do peso máximo em grafos gerais, aqui não há garantia: as
    últimas linhas ficam com as colunas que sobraram, e o custo total pode ficar
    arbitrariamente acima do ótimo (exemplo 3x3 do texto: guloso 13, ótimo 12).

Fonte:
    Método guloso descrito na Seção p:gulosa_ordenada do texto; mesma passada
    da heurística gulosa simples do gargalo
    (`src/bottleneck/heuristics/assignment_bottleneck_greedy.py`), somando os
    custos em vez de tomar o máximo.

Entrada:
    Matriz de custos n x n (lista de listas). Minimização do custo total.
"""


def assignment_greedy_sorted(cost_matrix):
    """
    Heurística gulosa ordenada para a atribuição linear.

    Retorno:
        total_cost : soma dos custos da atribuição encontrada
        assignment : lista onde assignment[i] = j
    """
    n = len(cost_matrix)
    if n == 0:
        return 0, []

    posicoes = sorted((cost_matrix[i][j], i, j) for i in range(n) for j in range(n))
    assignment = [-1] * n
    coluna_livre = [True] * n
    atribuidas = 0
    total = 0
    for custo, i, j in posicoes:
        if assignment[i] == -1 and coluna_livre[j]:
            assignment[i] = j
            coluna_livre[j] = False
            total += custo
            atribuidas += 1
            if atribuidas == n:
                break
    return total, assignment


if __name__ == "__main__":
    # Exemplo 3x3 do texto (eq:exemplo_atribuicao): guloso 2 + 6 + 5 = 13,
    # ótimo 3 + 4 + 5 = 12.
    print(assignment_greedy_sorted([[2, 3, 7], [4, 6, 8], [3, 9, 5]]))
