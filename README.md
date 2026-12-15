# Inventário de RPG (Python)

Simulador de inventário e histórico de jogadas em linha de comando, desenvolvido em Python como adaptação e refatoração de um trabalho final originalmente estruturado em C.

## Funcionalidades

O menu interativo oferece 7 opções:

1. **Registrar um item (`1`):** cadastra um novo item com nome padronizado em caixa alta, validação contra nomes vazios, apenas números ou duplicados, e definição de capacidade máxima (`> 0`).
2. **Listar itens registrados (`2`):** exibe uma tabela com os itens cadastrados e suas respectivas capacidades máximas.
3. **Consultar um item (`3`):** busca um item pelo nome e mostra sua capacidade máxima.
4. **Remover um item (`4`):** remove um item da lista de itens cadastrados, bloqueando a remoção caso o item já tenha sido obtido em alguma jogada registrada no histórico.
5. **Adicionar item ao inventário (`5`):** registra uma jogada de obtenção de item respeitando a capacidade máxima restante de cada item e avançando o contador de jogadas apenas quando o registro é concluído.
6. **Mostrar jogadas/inventário (`6`):** exibe o histórico de jogadas com capacidade do item, quantidade obtida na jogada e total acumulado do item até aquela jogada.
7. **Encerrar o programa (`7`):** solicita confirmação (`S/N`) antes de finalizar a execução.

## Estrutura dos dados

* `listaItens`: lista de tuplas `(nomeItem, capacidadeItem)` com os itens disponíveis e seus limites.
* `inventario`: lista de tuplas `(jogada, nomeItem, quantidadeObtida)` com o registro cronológico das obtenções.

## Como executar

Certifique-se de ter o **Python 3** instalado e execute:

```bash
python main.py
```

## Diferenças em relação à versão em C

* Uso de listas de tuplas em vez de vetores/matrizes paralelas de tamanho fixo e vetor de controle de ativos (`ativo`).
* Remoção real de itens da lista (`pop`) com bloqueio para itens já presentes no histórico de jogadas.
* Validação de entradas mais centralizada com `try/except ValueError`.