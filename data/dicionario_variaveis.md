# Dicionário de variáveis

Bases em data/raw, CSV por ciclo da coleção Lemonergy.
Atualizado em 17/12/2026.

## Esqueleto comum, 9 bases

| Variável | Tipo | Unidade | Significado | Papel |
|---|---|---|---|---|
| batch | texto | - | Lote ou programa de teste da fonte | identificação |
| cell | texto | - | Identificador da célula | grupo de validação |
| cycle | inteiro | ciclos | Número do ciclo dentro da célula | entrada |
| label | texto | - | Condição do teste em texto, temperatura e taxa | a extrair |
| charge_ah | real | Ah | Capacidade de carga do ciclo, computada | entrada defasada |
| discharge_ah | real | Ah | Capacidade de descarga do ciclo, computada | entrada defasada e base do alvo |
| charge_ah_reported | real | Ah | Capacidade de carga reportada pela fonte | ignorada |
| discharge_ah_reported | real | Ah | Capacidade de descarga reportada pela fonte | ignorada |
| coulombic_efficiency | real | razão | Eficiência coulômbica do ciclo | entrada defasada |
| v_max | real | V | Tensão máxima do ciclo | entrada defasada |
| v_min | real | V | Tensão mínima do ciclo | entrada defasada |
| duration_s | real | s | Duração do ciclo | entrada defasada |
| start_test_time_s | real | s | Tempo de início do ciclo desde o começo do teste | ignorada |

calce-cs2 tem 9 colunas: sem batch, label, charge_ah_reported e
discharge_ah_reported.

## everlasting-rwth-35e-2021, 38 colunas, check-ups

| Variável | Unidade | Significado |
|---|---|---|
| date | data | Data do check-up |
| days | dias | Dias desde o início |
| drive_cycles | ciclos | Ciclos de direção acumulados |
| drive_cycles_since_previous | ciclos | Ciclos de direção desde o check-up anterior |
| efc | ciclos | Ciclos completos equivalentes |
| rest_before_s | s | Repouso antes do check-up |
| temperature_c | °C | Temperatura do check-up |
| capacity_tests | contagem | Testes de capacidade realizados |
| discharge_ah_test_2 | Ah | Capacidade no segundo teste de descarga |
| qocv_discharge_ah | Ah | Capacidade de descarga quase OCV |
| qocv_charge_ah | Ah | Capacidade de carga quase OCV |
| dcir_dis_05c_10s_80soc_mohm | mΩ | Resistência DC de descarga, 0,5C, 10 s, 80% SOC |
| dcir_cha_05c_10s_80soc_mohm | mΩ | Resistência DC de carga, 0,5C, 10 s, 80% SOC |
| dcir_dis_1c_10s_80soc_mohm | mΩ | Resistência DC de descarga, 1C, 10 s, 80% SOC |
| dcir_cha_1c_10s_80soc_mohm | mΩ | Resistência DC de carga, 1C, 10 s, 80% SOC |
| dcir_dis_2c_10s_80soc_mohm | mΩ | Resistência DC de descarga, 2C, 10 s, 80% SOC |
| dcir_cha_2c_10s_80soc_mohm | mΩ | Resistência DC de carga, 2C, 10 s, 80% SOC |
| dcir_dis_05c_10s_50soc_mohm | mΩ | Resistência DC de descarga, 0,5C, 10 s, 50% SOC |
| dcir_cha_05c_10s_50soc_mohm | mΩ | Resistência DC de carga, 0,5C, 10 s, 50% SOC |
| dcir_dis_1c_10s_50soc_mohm | mΩ | Resistência DC de descarga, 1C, 10 s, 50% SOC |
| dcir_cha_1c_10s_50soc_mohm | mΩ | Resistência DC de carga, 1C, 10 s, 50% SOC |
| dcir_dis_2c_10s_50soc_mohm | mΩ | Resistência DC de descarga, 2C, 10 s, 50% SOC |
| dcir_cha_2c_10s_50soc_mohm | mΩ | Resistência DC de carga, 2C, 10 s, 50% SOC |
| dcir_dis_05c_10s_20soc_mohm | mΩ | Resistência DC de descarga, 0,5C, 10 s, 20% SOC |
| dcir_cha_05c_10s_20soc_mohm | mΩ | Resistência DC de carga, 0,5C, 10 s, 20% SOC |
| dcir_dis_1c_10s_20soc_mohm | mΩ | Resistência DC de descarga, 1C, 10 s, 20% SOC |
| dcir_cha_1c_10s_20soc_mohm | mΩ | Resistência DC de carga, 1C, 10 s, 20% SOC |
| dcir_dis_2c_10s_20soc_mohm | mΩ | Resistência DC de descarga, 2C, 10 s, 20% SOC |
| dcir_cha_2c_10s_20soc_mohm | mΩ | Resistência DC de carga, 2C, 10 s, 20% SOC |

## hydra-mj1-2024, 25 colunas, check-ups

| Variável | Unidade | Significado |
|---|---|---|
| days | dias | Dias desde o início |
| efc | ciclos | Ciclos completos equivalentes |
| shallow_cycles | ciclos | Ciclos rasos acumulados |
| discharge_wh | Wh | Energia de descarga |
| discharge_current_a | A | Corrente de descarga |
| dcir_soc_removed_ah | Ah | Carga removida no ponto do pulso DCIR |
| pulse_currents_a | A | Correntes dos pulsos, em texto |
| dcir_dis_p1_mohm a dcir_dis_p5_mohm | mΩ | Resistência DC de descarga, pulsos 1 a 5 |
| dcir_cha_p1_mohm a dcir_cha_p5_mohm | mΩ | Resistência DC de carga, pulsos 1 a 5 |

## libforsecuse-18650-2022, 16 colunas, check-ups

| Variável | Unidade | Significado |
|---|---|---|
| n_cycle | ciclos | Número de ciclos no check-up |
| soh_reported | razão | SOH reportado pela fonte |
| r_eis_im0_20soc_mohm | mΩ | Resistência EIS, parte imaginária zero, 20% SOC |
| r_eis_im0_25soc_mohm | mΩ | Resistência EIS, 25% SOC |
| r_eis_im0_35soc_mohm | mΩ | Resistência EIS, 35% SOC |
| r_eis_im0_50soc_mohm | mΩ | Resistência EIS, 50% SOC |
| r_eis_im0_65soc_mohm | mΩ | Resistência EIS, 65% SOC |
| r_eis_im0_80soc_mohm | mΩ | Resistência EIS, 80% SOC |
| r_eis_im0_100soc_mohm | mΩ | Resistência EIS, 100% SOC |
| eis_socs | texto | SOCs medidos no EIS |
| nfra_socs | texto | SOCs medidos no NFRA |

## Variáveis derivadas pelo leitor

| Variável | Significado |
|---|---|
| capacidade_inicial | Mediana de discharge_ah dos 5 primeiros ciclos da célula |
| soh | discharge_ah dividido pela capacidade_inicial |
| alvo soh_futuro | soh no ciclo t mais horizonte, padrão 50 |
| alvo rul | Ciclos restantes até soh menor ou igual a 0,80 |
| *_lag1 | Variável do ciclo anterior da mesma célula |
| *_mm5 | Média móvel de 5 ciclos defasados da variável |
