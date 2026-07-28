"""Reference solutions — machine learning primitives (pure numpy).

These are the from-scratch building blocks assessments love to probe:
metrics, losses, splits, scaling. Peek only after trying the starter.
"""

import numpy as np


def confusion_counts(y_true, y_pred):
    yt = np.asarray(y_true)
    yp = np.asarray(y_pred)
    return {
        "tp": int(np.sum((yt == 1) & (yp == 1))),
        "tn": int(np.sum((yt == 0) & (yp == 0))),
        "fp": int(np.sum((yt == 0) & (yp == 1))),
        "fn": int(np.sum((yt == 1) & (yp == 0))),
    }


def classification_metrics(y_true, y_pred):
    c = confusion_counts(y_true, y_pred)
    tp, tn, fp, fn = c["tp"], c["tn"], c["fp"], c["fn"]
    total = tp + tn + fp + fn
    acc = (tp + tn) / total if total else 0.0
    prec = tp / (tp + fp) if (tp + fp) else 0.0
    rec = tp / (tp + fn) if (tp + fn) else 0.0
    f1 = (2 * prec * rec / (prec + rec)) if (prec + rec) else 0.0
    return {"accuracy": acc, "precision": prec, "recall": rec, "f1": f1}


def regression_metrics(y_true, y_pred):
    yt = np.asarray(y_true, dtype=float)
    yp = np.asarray(y_pred, dtype=float)
    err = yt - yp
    mae = float(np.mean(np.abs(err)))
    mse = float(np.mean(err ** 2))
    rmse = float(np.sqrt(mse))
    ss_res = float(np.sum(err ** 2))
    ss_tot = float(np.sum((yt - yt.mean()) ** 2))
    r2 = 1 - ss_res / ss_tot if ss_tot != 0 else 0.0
    return {"mae": mae, "mse": mse, "rmse": rmse, "r2": r2}


def sigmoid(z):
    z = np.asarray(z, dtype=float)
    out = np.empty_like(z)
    pos = z >= 0
    out[pos] = 1.0 / (1.0 + np.exp(-z[pos]))
    ez = np.exp(z[~pos])
    out[~pos] = ez / (1.0 + ez)
    return out


def binary_cross_entropy(y_true, p):
    yt = np.asarray(y_true, dtype=float)
    p = np.asarray(p, dtype=float)
    eps = 1e-12
    p = np.clip(p, eps, 1 - eps)
    return float(-np.mean(yt * np.log(p) + (1 - yt) * np.log(1 - p)))


def standardize_train_test(train, test):
    train = np.asarray(train, dtype=float)
    test = np.asarray(test, dtype=float)
    mu = train.mean()
    sd = train.std()
    if sd == 0:
        return (np.zeros_like(train), np.zeros_like(test))
    return ((train - mu) / sd, (test - mu) / sd)


def train_test_split_idx(n, test_frac, seed):
    rng = np.random.default_rng(seed)
    idx = rng.permutation(n)
    n_test = int(round(n * test_frac))
    test_idx = np.sort(idx[:n_test])
    train_idx = np.sort(idx[n_test:])
    return (train_idx, test_idx)


def kfold_indices(n, k):
    all_idx = np.arange(n)
    sizes = [n // k + (1 if i < n % k else 0) for i in range(k)]
    folds = []
    start = 0
    for s in sizes:
        test = all_idx[start:start + s]
        train = np.concatenate([all_idx[:start], all_idx[start + s:]])
        folds.append((train, test))
        start += s
    return folds


def cosine_similarity(a, b):
    a = np.asarray(a, dtype=float)
    b = np.asarray(b, dtype=float)
    na = np.linalg.norm(a)
    nb = np.linalg.norm(b)
    if na == 0 or nb == 0:
        return 0.0
    return float(np.dot(a, b) / (na * nb))


def one_hot(labels, n_classes):
    labels = np.asarray(labels)
    out = np.zeros((len(labels), n_classes), dtype=int)
    out[np.arange(len(labels)), labels] = 1
    return out


def gini_impurity(labels):
    y = np.asarray(labels)
    if len(y) == 0:
        return 0.0
    _, counts = np.unique(y, return_counts=True)
    p = counts / len(y)
    return float(1 - np.sum(p ** 2))


def entropy(labels):
    y = np.asarray(labels)
    if len(y) == 0:
        return 0.0
    _, counts = np.unique(y, return_counts=True)
    p = counts / len(y)
    return float(-np.sum(p * np.log2(p)))


def linreg_fit(X, y):
    X = np.asarray(X, dtype=float)
    y = np.asarray(y, dtype=float)
    A = np.column_stack([np.ones(len(X)), X])
    w, *_ = np.linalg.lstsq(A, y, rcond=None)
    return w


def logistic_predict_proba(X, w, b):
    X = np.asarray(X, dtype=float)
    w = np.asarray(w, dtype=float)
    return sigmoid(X @ w + b)


def knn_predict(X_train, y_train, x, k):
    X = np.asarray(X_train, dtype=float)
    y = np.asarray(y_train)
    d = np.sqrt(((X - np.asarray(x, dtype=float)) ** 2).sum(axis=1))
    nearest = np.argsort(d, kind="stable")[:k]   # distance ties -> lower index
    votes, counts = np.unique(y[nearest], return_counts=True)
    return int(votes[counts == counts.max()].min())   # vote ties -> smaller label


def mape(y_true, y_pred):
    yt = np.asarray(y_true, dtype=float)
    yp = np.asarray(y_pred, dtype=float)
    mask = yt != 0
    if not mask.any():
        return 0.0
    return float(np.mean(np.abs((yt[mask] - yp[mask]) / yt[mask])) * 100)
