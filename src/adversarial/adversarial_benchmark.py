"""
Benchmark — Famílias adversárias para os aproximados com garantia de 1/2 (AC-29, D13).

Nas famílias aleatórias das suítes `mcm` e `general`, os aproximados ficam entre
60 e 100% do ótimo, bem acima da garantia de 1/2. Isso não mostra se a garantia
é justa. Aqui cada aproximado é levado ao pior caso por uma família construída
contra ele: cópias disjuntas de um grafo pequeno ruim (ou o *pente*), nos mesmos
tamanhos da suíte de origem.

Famílias (todas verificadas contra o ótimo; ver D13):

  BIPARTIDO (suíte mcm, referência Hopcroft-Karp):
    - pente: caminho com uma folha em cada vértice, arestas do caminho
      primeiro. A gulosa pega as arestas do caminho e perde as folhas: 1/2.
    - gadget KS: 4 + 4 vértices achados por busca aleatória; o Karp-Sipser
      fica em 3/4 (o pior encontrado).

  GERAL, CARDINALIDADE (suíte general-card, referência Blossom):
    - pente: guloso simples e Path Growing em 1/2.
    - gadget KS: aresta entre dois centros e três vértices ligados aos dois.
      Sem vértice de grau 1, a regra 2 escolhe a aresta entre os centros e
      isola os outros três: 1/2.

  GERAL, PESO (suíte general-weight, referência van Rantwijk):
    - caminho pesado: 3 arestas com pesos 100, 101, 100. O guloso ordenado
      pega a do meio: 101/200.
    - gadget PG: caminho 1-0-5-3-4 com pesos 99, 50, 99, 1. O Path Growing
      põe as duas arestas de peso 99 em emparelhamentos diferentes: 1/2.

O Karp-Sipser escolhe a aresta da regra 2 pela ordem de iteração do `set` do
Python, que depende do valor dos rótulos. Cada cópia ocupa um bloco de 8
rótulos, para que todas se comportem como a primeira; no bipartido, os rótulos
da direita são deslocados para que `n_left + v` caia na mesma posição módulo 8
em qualquer n. Os vértices que sobram ficam isolados.

Só a qualidade é usada (determinística), então basta uma repetição por célula.
"""

import io
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from common.harness import executar_suite  # noqa: E402
from common import report  # noqa: E402
from common.algorithms import APROXIMADO  # noqa: E402
from common.loader import carregar  # noqa: E402

if sys.platform == "win32" and hasattr(sys.stdout, "buffer"):
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

_RESULTS = Path(__file__).resolve().parent.parent.parent / "results"

_mcm = carregar("src/mcm/mcm_benchmark.py", "mcm_benchmark_adv")
_gen = carregar("src/general/general_benchmark.py", "general_benchmark_adv")

BLOCO = 8   # rótulos por cópia (ver docstring)


def _replica(n, gadget, deslocamento_direita=0):
    """Cópias disjuntas do gadget, uma por bloco de 8 rótulos."""
    copias = (n - deslocamento_direita) // BLOCO
    arestas = []
    for i in range(copias):
        base = BLOCO * i
        for aresta in gadget:
            u, v = aresta[0] + base, aresta[1] + base + deslocamento_direita
            arestas.append((u, v) + tuple(aresta[2:]))
    return arestas


# --- bipartido: (u à esquerda, v à direita) ---

def build_bip_pente(n, seed=None):
    """Pente com n vértices de cada lado: espinha s_0..s_{n-1}, folha l_i em s_i.

    s_i fica à esquerda se i é par e à direita se ímpar; l_i, no lado oposto.
    Esquerda: s_0, s_2, ... nos índices pares e l_1, l_3, ... nos ímpares
    (índice i); direita, o simétrico. As arestas da espinha vêm primeiro.
    """
    espinha = []
    for i in range(n - 1):
        a, b = (i, i + 1) if i % 2 == 0 else (i + 1, i)   # (esquerda, direita)
        espinha.append((a, b))
    folhas = [(i, i) for i in range(n)]   # s_i e l_i têm o mesmo índice
    return espinha + folhas


_GADGET_KS_BIP = [(0, 0), (0, 2), (0, 3), (1, 0), (1, 1), (2, 2), (2, 3), (3, 0), (3, 1)]


def build_bip_ks(n, seed=None):
    # rótulo global da direita = n + v; alinhado a BLOCO para qualquer n
    return _replica(n, _GADGET_KS_BIP, deslocamento_direita=(-n) % BLOCO)


# --- geral ---

def build_pente(n, seed=None):
    """Espinha 0..k-1 e folha k+i em cada i (k = n // 2); arestas da espinha primeiro."""
    k = n // 2
    return [(i, i + 1) for i in range(k - 1)] + [(i, k + i) for i in range(k)]


_GADGET_KS = [(1, 3), (0, 2), (0, 3), (1, 2), (0, 1), (1, 4), (0, 4)]


def build_ks(n, seed=None):
    return _replica(n, _GADGET_KS)


_CAMINHO_PESADO = [(0, 1, 100), (1, 2, 101), (2, 3, 100)]
_GADGET_PG = [(0, 1, 99), (0, 5, 50), (3, 4, 1), (3, 5, 99)]


def build_caminho_pesado(n, seed=None):
    return _replica(n, _CAMINHO_PESADO)


def build_pg(n, seed=None):
    return _replica(n, _GADGET_PG)


# --- suítes ---

def _so(specs, referencia):
    """A referência exata e os aproximados da suíte de origem."""
    return [s for s in specs if s.key == referencia or s.kind == APROXIMADO]


def _inst(builder):
    return lambda n: (n, builder(n))


SUITES = [
    ("adv-mcm", _so(_mcm.SPECS, "hk"), "hk", _mcm.SIZES, [
        ("Pente (bipartido)", build_bip_pente),
        ("Gadget do Karp-Sipser (bipartido)", build_bip_ks),
    ]),
    ("adv-general-card", _so(_gen.SPECS_CARD, "blossom"), "blossom", _gen.SIZES, [
        ("Pente", build_pente),
        ("Gadget do Karp-Sipser", build_ks),
    ]),
    ("adv-general-weight", _so(_gen.SPECS_WEIGHT, "vanrantwijk"), "vanrantwijk", _gen.SIZES, [
        ("Caminho pesado", build_caminho_pesado),
        ("Gadget do Path Growing", build_pg),
    ]),
]

_PROBLEMA = {
    "adv-mcm": "Cardinalidade (bipartido)",
    "adv-general-card": "Cardinalidade (geral)",
    "adv-general-weight": "Peso máximo (geral)",
}


def _pct(x):
    return f"{round(100 * x):d}"


def gravar_resumo_latex(registros, caminho):
    """Tabela-resumo: por família e aproximado, menor e maior razão entre os tamanhos."""
    linhas = []
    for problema, _specs, referencia, _tam, familias in SUITES:
        primeira_do_problema = True
        for rotulo, _b in familias:
            da_familia = [r for r in registros
                          if r.problem == problema and r.instance == rotulo
                          and r.algorithm_key != referencia]
            algoritmos = list(dict.fromkeys(r.algorithm for r in da_familia))
            for j, alg in enumerate(algoritmos):
                razoes = [r.quality_ratio for r in da_familia
                          if r.algorithm == alg and r.quality_ratio is not None]
                lo, hi = min(razoes), max(razoes)
                faixa = _pct(lo) if _pct(lo) == _pct(hi) else f"{_pct(lo)}--{_pct(hi)}"
                col_prob = _PROBLEMA[problema] if primeira_do_problema else ""
                col_fam = rotulo.replace(" (bipartido)", "").replace("Gadget", "\\textit{Gadget}") if j == 0 else ""
                linhas.append(f"        {col_prob} & {col_fam} & {alg} & {faixa} \\\\")
                primeira_do_problema = False
            linhas.append("        \\addlinespace")
        linhas[-1] = "        \\midrule"
    linhas[-1] = "        \\bottomrule"
    corpo = "\n".join(linhas)
    tex = rf"""\begin{{table}}[H]
    \centering
    \caption{{Qualidade dos aproximados nas famílias adversárias (solução / ótimo, em \%, menor e maior valor entre os tamanhos)}}
    \label{{tab:adversarial-resumo}}
    \renewcommand{{\arraystretch}}{{1.2}}
    \footnotesize
    \begin{{tabular}}{{@{{}} l l l r @{{}}}}
        \toprule
        \textbf{{Problema}} & \textbf{{Família}} & \textbf{{Algoritmo}} & \textbf{{Razão}} \\
        \midrule
{corpo}
    \end{{tabular}}
    \fonte{{Elaborado pelo autor.}}
\end{{table}}
"""
    Path(caminho).parent.mkdir(parents=True, exist_ok=True)
    Path(caminho).write_text(tex, encoding="utf-8")


def run_benchmark():
    registros = []
    for problema, specs, referencia, tamanhos, familias in SUITES:
        registros += executar_suite(
            problema, specs, [(r, _inst(b)) for r, b in familias], tamanhos,
            runs=1, qualidade_fn=lambda r, _i: r[0], chave_referencia=referencia, seed=None)

    report.imprimir_tabelas(registros, "adversarial")
    report.gravar_csv(registros, _RESULTS / "adversarial.csv")
    gravar_resumo_latex(registros, _RESULTS / "tex" / "adversarial-resumo.tex")
    return registros


if __name__ == "__main__":
    print("=" * 82)
    print("  BENCHMARK — FAMÍLIAS ADVERSÁRIAS PARA OS APROXIMADOS")
    print("=" * 82)
    run_benchmark()
