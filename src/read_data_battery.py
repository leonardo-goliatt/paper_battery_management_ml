# -*- coding: utf-8 -*-
"""Leitores das bases abertas de degradação de baterias.

Padrão do read_data_biochar_soc.py: uma função por base, devolve
DataFrame tabular por ciclo com features e alvo, pronta para ML.
Alvos: SOH (capacidade relativa) e RUL (ciclos restantes).
"""
import numpy as np
import pandas as pd


def read_tds_battery(dataset="MATR", target="soh", test_size=0.2, seed=42):
    """Lê a tabela harmonizada de uma base.

    dataset: MATR, CALCE, HUST ou RWTH, em data/processed/<dataset>.csv
    target: 'soh' ou 'rul'
    Devolve X, y, grupos (id da célula) para validação agrupada.
    """
    df = pd.read_csv(f"./data/processed/{dataset}.csv")
    df.columns = df.columns.str.strip()
    features = [c for c in df.columns
                if c not in ("cell_id", "soh", "rul", "cycle")]
    X = df[features].apply(pd.to_numeric, errors="coerce")
    y = pd.to_numeric(df[target], errors="coerce")
    grupos = df["cell_id"]
    ok = y.notna()
    return X[ok], y[ok], grupos[ok]
