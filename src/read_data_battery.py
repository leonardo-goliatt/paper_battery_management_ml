# -*- coding: utf-8 -*-
"""Leitores das bases abertas de degradação de baterias.

Padrão do read_data_rca.py e do read_data_ankara.py: função que lê,
define variáveis e alvo, separa treino e teste e devolve dicionário.

Protocolo corrigido em 17/12/2026, após crítica de banca:
- Alvo principal: SOH futuro, horizonte ciclos à frente. SOH futuro =
  capacidade de descarga no ciclo t+horizonte dividida pela capacidade
  inicial da célula, mediana dos 5 primeiros ciclos válidos.
- Features somente de ciclos anteriores: lag 1 e média móvel de 5
  ciclos defasados das variáveis por ciclo, mais o número do ciclo.
  Capacidade do mesmo ciclo fora das features, sem vazamento de alvo.
- Split agrupado por célula, semente fixa declarada.
- RUL só nas células que cruzaram 80% do SOH, fração censurada
  reportada no dicionário de retorno.
"""
import glob
import os

import numpy as np
import pandas as pd
from sklearn.model_selection import GroupShuffleSplit

VARIAVEIS_CICLO = [
    "charge_ah",
    "discharge_ah",
    "coulombic_efficiency",
    "v_max",
    "v_min",
    "duration_s",
]


def _ler_base(dataset):
    """Lê os CSV por ciclo de uma base, inteiro ou em partes."""
    pasta = os.path.join("data", "raw", dataset)
    inteiro = os.path.join(pasta, "cycles.csv")
    if os.path.exists(inteiro):
        return pd.read_csv(inteiro)
    partes = sorted(glob.glob(os.path.join(pasta, "cycles_part*.csv")))
    if not partes:
        raise FileNotFoundError(f"sem CSV em {pasta}")
    return pd.concat([pd.read_csv(p) for p in partes], ignore_index=True)


def read_battery(dataset="NASA_PCoE", target="soh_futuro", horizonte=50,
                 test_size=0.25, seed=42):
    """Lê uma base e devolve o dicionário no padrão read_data.

    dataset: pasta em data/raw, por exemplo NASA_PCoE, calce-cs2,
             xjtu-2024, tongji-2022-nca.
    target: 'soh_futuro' ou 'rul'.
    horizonte: ciclos à frente do alvo SOH futuro.
    """
    df = _ler_base(dataset)
    df.columns = df.columns.str.strip()
    df = df[df["discharge_ah"] > 0.2].copy()
    df = df.sort_values(["cell", "cycle"]).reset_index(drop=True)

    # Capacidade inicial por célula: mediana dos 5 primeiros ciclos.
    inicial = (df.groupby("cell")["discharge_ah"]
                 .apply(lambda s: s.head(5).median()))
    df["capacidade_inicial"] = df["cell"].map(inicial)
    df["soh"] = df["discharge_ah"] / df["capacidade_inicial"]

    # Fração censurada: células que nunca cruzaram 80% do SOH.
    cruzou = df.groupby("cell")["soh"].min() <= 0.80
    fracao_censurada = float(1.0 - cruzou.mean())

    # Features defasadas por célula: lag 1 e média móvel de 5 ciclos.
    variaveis = [v for v in VARIAVEIS_CICLO if v in df.columns]
    for v in variaveis:
        g = df.groupby("cell")[v]
        df[v + "_lag1"] = g.shift(1)
        df[v + "_mm5"] = g.transform(
            lambda s: s.shift(1).rolling(5, min_periods=1).mean())
    feature_names = ["cycle"] + [v + s for v in variaveis
                                 for s in ("_lag1", "_mm5")]

    if target == "soh_futuro":
        df["alvo"] = df.groupby("cell")["soh"].shift(-horizonte)
    elif target == "rul":
        # Ciclos restantes até cruzar 80% do SOH, só células completas.
        df = df[df["cell"].isin(cruzou[cruzou].index)].copy()
        fim = (df[df["soh"] <= 0.80].groupby("cell")["cycle"].min())
        df["alvo"] = df["cell"].map(fim) - df["cycle"]
        df = df[df["alvo"] >= 0]
    else:
        raise ValueError(f"alvo desconhecido: {target}")

    df = df.dropna(subset=feature_names + ["alvo"]).reset_index(drop=True)

    # Split agrupado por célula.
    divisor = GroupShuffleSplit(n_splits=1, test_size=test_size,
                                random_state=seed)
    idx_treino, idx_teste = next(
        divisor.split(df, groups=df["cell"]))
    treino, teste = df.iloc[idx_treino], df.iloc[idx_teste]

    return {
        "task": "regression",
        "name": dataset,
        "feature_names": np.array(feature_names),
        "target_names": [target],
        "horizonte": horizonte if target == "soh_futuro" else None,
        "n_samples": len(treino),
        "n_features": len(feature_names),
        "n_celulas": int(df["cell"].nunique()),
        "celulas_teste": sorted(teste["cell"].unique().tolist()),
        "fracao_censurada": fracao_censurada,
        "X_train": treino[feature_names].values,
        "y_train": treino["alvo"].values.reshape(1, -1),
        "X_test": teste[feature_names].values,
        "y_test": teste["alvo"].values.reshape(1, -1),
        "grupos_treino": treino["cell"].values,
        "grupos_teste": teste["cell"].values,
        "reference": "data/README.md",
    }
