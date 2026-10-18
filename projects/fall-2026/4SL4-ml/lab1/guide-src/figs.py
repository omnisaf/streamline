"""Make the figures for the 4SL4 Lab 1 study guide. Demo seed, not his ID."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import json, os

OUT = os.path.join(os.path.dirname(__file__), "figs")
os.makedirs(OUT, exist_ok=True)

C_TRAIN = "#d9480f"   # orange
C_VALID = "#1c7ed6"   # blue
C_FIT = "#2b8a3e"     # green
C_OPT = "#212529"     # near-black
plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False,
                     "figure.dpi": 160, "savefig.bbox": "tight"})

N = 9
np.random.seed(4321)
X_train = np.linspace(0., 1., N)
X_valid = np.linspace(0., 1., 100)
t_valid = np.sin(2*np.pi*X_valid) + 0.2*np.random.randn(100)
t_train = np.sin(2*np.pi*X_train) + 0.2*np.random.randn(N)
X_test = np.linspace(0., 1., 100)
t_test = np.sin(2*np.pi*X_test) + 0.2*np.random.randn(100)
xx = np.linspace(0, 1, 400)


def features(x, M):
    return np.column_stack([x**k for k in range(1, M+1)])


def design(F):
    return np.column_stack([np.ones(len(F)), F])


def fit(X, t, lam=0.0):
    D = np.eye(X.shape[1]); D[0, 0] = 0
    return np.linalg.solve(X.T @ X + len(t)*lam*D, X.T @ t)


def rmse(y, t):
    return np.sqrt(np.mean((y - t)**2))


def scatter(ax):
    ax.scatter(X_valid, t_valid, s=10, color=C_VALID, alpha=.55, label="validation points", zorder=2)
    ax.scatter(X_train, t_train, s=46, color=C_TRAIN, edgecolor="white", label="training points", zorder=4)
    ax.plot(xx, np.sin(2*np.pi*xx), color=C_OPT, lw=1.6, ls="--", label=r"$f_{opt}(x)=\sin(2\pi x)$", zorder=3)
    ax.set_xlabel("x"); ax.set_ylabel("t")


# 1. the world
fig, ax = plt.subplots(figsize=(7, 3.6))
scatter(ax); ax.legend(frameon=False, loc="upper right", fontsize=9)
ax.set_title("The data: 9 training points, 100 validation points")
fig.savefig(f"{OUT}/world.png"); plt.close(fig)

# 2. line fit with residuals (least squares idea), M=1
w1 = fit(design(features(X_train, 1)), t_train)
fig, ax = plt.subplots(figsize=(7, 3.4))
yhat = design(features(X_train, 1)) @ w1
for x, t, y in zip(X_train, t_train, yhat):
    ax.plot([x, x], [t, y], color="#868e96", lw=1.2)
ax.scatter(X_train, t_train, s=46, color=C_TRAIN, edgecolor="white", zorder=4, label="training points")
ax.plot(xx, w1[0] + w1[1]*xx, color=C_FIT, lw=2, label="best straight line")
ax.set_xlabel("x"); ax.set_ylabel("t"); ax.legend(frameon=False, fontsize=9)
ax.set_title("Grey bars = errors. Training squares each one, then averages.")
fig.savefig(f"{OUT}/residuals.png"); plt.close(fig)

# 3. sweep M
res = {"M": [], "train": [], "valid": [], "w": {}}
fits = {}
for M in range(1, N):
    X = design(features(X_train, M))
    w = fit(X, t_train)
    fits[M] = w
    res["M"].append(M)
    res["train"].append(rmse(X @ w, t_train))
    res["valid"].append(rmse(design(features(X_valid, M)) @ w, t_valid))
opt_valid = rmse(np.sin(2*np.pi*X_valid), t_valid)
res["opt_valid"] = opt_valid

fig, axes = plt.subplots(1, 3, figsize=(11, 3.4), sharey=True)
for ax, M, name in zip(axes, [1, 3, 8], ["M = 1: too simple", "M = 3: about right", "M = 8: too flexible"]):
    scatter(ax)
    ax.plot(xx, design(features(xx, M)) @ fits[M], color=C_FIT, lw=2, label=r"trained $f_M(x)$", zorder=5)
    ax.set_ylim(-1.8, 1.8); ax.set_title(name)
axes[0].legend(frameon=False, fontsize=8, loc="lower left")
fig.savefig(f"{OUT}/fits_M.png"); plt.close(fig)

fig, ax = plt.subplots(figsize=(7, 3.8))
ax.plot(res["M"], res["train"], "o-", color=C_TRAIN, label="training RMSE")
ax.plot(res["M"], res["valid"], "o-", color=C_VALID, label="validation RMSE")
ax.axhline(opt_valid, color=C_OPT, ls="--", lw=1.3, label=r"validation RMSE of $f_{opt}$")
ax.set_xlabel("M (polynomial degree = model capacity)"); ax.set_ylabel("RMSE")
ax.set_yscale("log"); ax.legend(frameon=False, fontsize=9)
ax.set_title("Training error keeps falling. Validation error is a U.")
fig.savefig(f"{OUT}/rmse_M.png"); plt.close(fig)

# 4. regularization sweep at M = 8, standardized features
M = N - 1
Ftr = features(X_train, M); mu = Ftr.mean(0); sd = Ftr.std(0)
Xtr = design((Ftr - mu)/sd)
Xva = design((features(X_valid, M) - mu)/sd)
Xxx = design((features(xx, M) - mu)/sd)
Xte = design((features(X_test, M) - mu)/sd)
logs = list(range(-14, 3))
res["log_lam"] = logs; res["rtrain"] = []; res["rvalid"] = []; wl = {}
for i in logs:
    w = fit(Xtr, t_train, 10.0**i); wl[i] = w
    res["rtrain"].append(rmse(Xtr @ w, t_train))
    res["rvalid"].append(rmse(Xva @ w, t_valid))

fig, ax = plt.subplots(figsize=(7, 3.8))
ax.plot(logs, res["rtrain"], "o-", color=C_TRAIN, label="training RMSE")
ax.plot(logs, res["rvalid"], "o-", color=C_VALID, label="validation RMSE")
ax.axhline(opt_valid, color=C_OPT, ls="--", lw=1.3, label=r"validation RMSE of $f_{opt}$")
ax.set_xlabel(r"$\log_{10}\lambda$   (left = weak penalty, right = strong penalty)"); ax.set_ylabel("RMSE")
ax.set_yscale("log"); ax.legend(frameon=False, fontsize=9)
ax.set_title("Same U, mirrored: capacity goes DOWN as λ goes up")
fig.savefig(f"{OUT}/rmse_lam.png"); plt.close(fig)

best = logs[int(np.argmin(res["rvalid"]))]
picks = [-14, best, 2]
fig, axes = plt.subplots(1, 3, figsize=(11, 3.4), sharey=True)
for ax, i, name in zip(axes, picks, ["overfit", "about right", "underfit"]):
    scatter(ax)
    ax.plot(xx, Xxx @ wl[i], color=C_FIT, lw=2, zorder=5)
    ax.set_ylim(-1.8, 1.8); ax.set_title(rf"$\lambda = 10^{{{i}}}$: {name}")
fig.savefig(f"{OUT}/fits_lam.png"); plt.close(fig)

res["best_log_lam"] = best
res["w_picks"] = {str(i): [round(float(v), 3) for v in wl[i]] for i in picks}
res["w_M"] = {str(m): [round(float(v), 2) for v in fits[m]] for m in (1, 3, 8)}
res["test_best"] = rmse(Xte @ wl[best], t_test)
print(json.dumps(res, indent=1, default=float))
