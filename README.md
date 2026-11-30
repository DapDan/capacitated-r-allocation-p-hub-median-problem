# Problema p-Hub Median com Alocação r Capacitada

Implementação em Python do problema de localização de hubs com capacidade e alocação múltipla, modelado como um problema de otimização inteira.

## Conteúdo

- `main.py`: executa cenários com diferentes parâmetros.
- `pulpSolver.py`: formula e resolve o modelo usando PuLP e HiGHS.
- `readInstance.py`: leitura das instâncias.
- `AP40.txt`, `AP80.txt`, `CAB25.txt`: instâncias de dados.
- `dummy_instances/dummy/`: instâncias pequenas para testes manuais.
- `trabalho2.pdf`: enunciado do trabalho.

## Requisitos

- Python 3
- PuLP
- Solver HiGHS disponível para o PuLP

Instale o PuLP com `pip install pulp` e verifique a instalação do HiGHS conforme o ambiente usado.

## Execução

Execute `python main.py`. O caminho da instância usado pelo script está definido na variável `dir` dentro de `main.py`; ajuste-o para o local do arquivo de instância no seu ambiente.
