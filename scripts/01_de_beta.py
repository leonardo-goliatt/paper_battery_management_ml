# -*- coding: utf-8 -*-
"""Evolução diferencial com penalização beta, adaptado do de_en.py
do paper de secas (ecoinf-d-25-00103) para degradação de baterias.

Diferenças declaradas:
- Leitor read_battery com protocolo corrigido: alvo SOH futuro,
  features defasadas, split agrupado por célula.
- Validação interna agrupada por célula, GroupKFold, no lugar do
  TimeSeriesSplit das secas.
- Features padronizadas por pipeline, Lasso exige escala comum.
- Custo medido em segundos por rodada de beta.
- Saída em JSON por base e beta, no espírito do repo de AutoML.

Uso: python scripts/01_de_beta.py NASA_PCoE
"""
import json
import os
import sys
import time

import numpy as np
from scipy.optimize import differential_evolution as de
from sklearn.linear_model import Lasso
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import GroupKFold, cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

sys.path.insert(0, "src")
from read_data_battery import read_battery


def lhsu(xmin, xmax, nsample, seed=42):
    """Latin hypercube simples, como no de_en.py original."""
    rng = np.random.default_rng(seed)
    dim = len(xmin)
    cortes = (np.arange(nsample)[:, None] + rng.random((nsample, dim))) / nsample
    for j in range(dim):
        rng.shuffle(cortes[:, j])
    return np.array(xmin) + cortes * (np.array(xmax) - np.array(xmin))


def rodar(dataset, betas=(0.0, 0.1, 0.5, 1.0, 1.5, 2.0), seed=42):
    dados = read_battery(dataset, seed=seed)
    X_train, y_train = dados["X_train"], dados["y_train"].ravel()
    X_test, y_test = dados["X_test"], dados["y_test"].ravel()
    grupos = dados["grupos_treino"]
    feature_names = dados["feature_names"]
    n_features = X_train.shape[1]
    cv = GroupKFold(n_splits=5)

    resultados = []
    for beta in betas:
        inicio = time.time()

        def objetivo(x):
            ft = [i > 0.5 for i in x[:n_features]]
            if sum(ft) == 0:
                return 1e12
            modelo = make_pipeline(
                StandardScaler(),
                Lasso(alpha=x[-2], random_state=seed, max_iter=5000))
            escores = cross_val_score(
                modelo, X_train[:, ft], y_train, cv=cv, groups=grupos,
                scoring="neg_root_mean_squared_error")
            rmse_cv = -np.mean(escores)
            return rmse_cv * (1 + beta * sum(ft) / n_features)

        lb = [0.0] * n_features + [1e-6, 0.0]
        ub = [1.0] * n_features + [2.0, 1.0]
        res = de(objetivo, tuple(zip(lb, ub)), strategy="best1bin",
                 init=lhsu(lb, ub, 25, seed=seed), maxiter=200, tol=1e-5,
                 mutation=0.8, recombination=0.9, polish=False, seed=seed)
        z = res["x"]
        ft = [i > 0.5 for i in z[:n_features]]
        modelo = make_pipeline(
            StandardScaler(),
            Lasso(alpha=z[-2], random_state=seed, max_iter=5000))
        modelo.fit(X_train[:, ft], y_train)
        y_pred = modelo.predict(X_test[:, ft])
        segundos = time.time() - inicio
        linha = {
            "dataset": dataset,
            "beta": beta,
            "n_variaveis_ativas": int(sum(ft)),
            "variaveis_ativas": feature_names[ft].tolist(),
            "alpha": float(z[-2]),
            "mae_teste": float(mean_absolute_error(y_test, y_pred)),
            "rmse_teste": float(mean_squared_error(y_test, y_pred) ** 0.5),
            "r2_teste": float(r2_score(y_test, y_pred)),
            "segundos": round(segundos, 2),
            "celulas_teste": dados["celulas_teste"],
            "fracao_censurada": dados["fracao_censurada"],
        }
        resultados.append(linha)
        print(f"{dataset} beta={beta}: {linha['n_variaveis_ativas']} variáveis, "
              f"MAE={linha['mae_teste']:.4f}, RMSE={linha['rmse_teste']:.4f}, "
              f"R2={linha['r2_teste']:.3f}, {segundos:.1f}s")

    os.makedirs("results", exist_ok=True)
    caminho = os.path.join("results", f"de_beta_{dataset}.json")
    with open(caminho, "w") as f:
        json.dump(resultados, f, indent=2, ensure_ascii=False)
    print("salvo em", caminho)
    return resultados


if __name__ == "__main__":
    rodar(sys.argv[1] if len(sys.argv) > 1 else "NASA_PCoE")
