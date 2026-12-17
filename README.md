# paper_battery_management_ml

Modelos fundacionais tabulares contra AutoML no gerenciamento de baterias.

TabPFN e TabICL chegam pré-treinados, zero busca de hiperparâmetros.
AutoML gasta orçamento de busca. A comparação honesta inclui custo:
tempo, energia e pontos locais necessários.

Desenho: transferência entre bases abertas de degradação, curva de
adaptação com poucos pontos locais, decisão multiobjetivo e SHAP.

Estrutura:
- data/raw: datasets baixados, com fonte e licença em data/README.md
- data/processed: tabelas harmonizadas por ciclo
- src: leitores no padrão read_data, um por base
- scripts: experimentos numerados
- results: saídas dos experimentos
