# Comparative Snake IA Agents

Projeto em Python/Jupyter para comparar agentes inteligentes no jogo Snake.

O foco do repositório é avaliar abordagens de decisão com diferentes trade-offs entre eficácia e custo computacional, mantendo o notebook como material de demonstração e análise.

## Objetivo

Comparar algoritmos para Snake em cenários controlados, destacando:

- desempenho médio em pontuação
- custo computacional aproximado por jogada
- diferenças de comportamento entre estratégias locais e estratégias de busca

## Algoritmos Comparados

- Guloso
- BFS
- A*
- FloodFill

## Estrutura

```text
.
├── .github/workflows/ci.yml
├── notebooks/
│   └── TheLifeSnake_VF.ipynb
├── scripts/
│   └── run_benchmark.py
├── src/
│   └── comparative_snake_ia_agents/
│       ├── __init__.py
│       ├── agents.py
│       ├── analysis.py
│       ├── benchmark.py
│       └── game.py
├── tests/
│   ├── conftest.py
│   ├── test_agents.py
│   └── test_game.py
└── requirements.txt
```

## Instalação

```bash
python -m venv .venv
```

No Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Como Executar

Notebook:

```powershell
jupyter notebook notebooks/TheLifeSnake_VF.ipynb
```

Benchmark em script:

```powershell
python scripts/run_benchmark.py
```

## Como Rodar Testes

```powershell
pytest
```

## Notas Sobre o Notebook

- O notebook foi mantido como material de apresentação e experimento.
- A lógica reutilizável do ambiente, agentes e benchmark foi extraída para `src/`.
- Partes visuais mais acopladas ao fluxo do notebook, como animações e heatmaps forenses, continuam nele para reduzir risco de regressão.
- O notebook ainda contém outputs salvos; antes do primeiro push, vale limpar outputs se quiser um histórico Git mais enxuto.

## Dependências

As dependências foram mantidas enxutas, refletindo o que o projeto usa hoje:

- `numpy`
- `matplotlib`
- `pandas`
- `seaborn`
- `tqdm`
- `notebook`
- `pytest`
