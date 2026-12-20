import math

def predict_hypersphere_lattice(k, d=2):
    """
    Calculate the location of hit number k (the squared radius r^2) and
    estimate the number of lattice points on the surface of the hypersphere
    in any dimension d >= 2 in a single O(1) step.
    """
    if k < 1 or d < 2:
        raise ValueError("The hit index k must be >= 1 and the dimension d >= 2")
    if k == 1:
        return {"dimension": d, "k": 1, "n_est": 0.0, "mean_points": 1.0,
                "predicted_points": 1}

    # Two dimensions: the circle (improved version v2.0)
    if d == 2:
        if k < 10:
            exact_2d = {2: (1, 4), 3: (2, 4), 4: (4, 4), 5: (5, 8),
                        6: (8, 4), 7: (9, 4), 8: (10, 8), 9: (13, 8)}
            nv, pv = exact_2d[k]
            return {"dimension": 2, "k": k, "n_est": float(nv),
                    "mean_points": float(pv), "predicted_points": pv}

        K_LR = 0.7642236535892206
        c1 = 0.581948659
        ln_k = math.log(k)
        corr = 1.0 + (0.348054 / ln_k) - (3.434168 / (ln_k ** 2))
        n_est = (k / K_LR) * math.sqrt(ln_k) * corr
        ln_n = math.log(n_est)
        mu_raw = (math.pi / K_LR) * math.sqrt(ln_n) / (1.0 + (c1 - 0.5) / ln_n)
        mu_cal = 0.925 * mu_raw - 2.70
        n_pred = max(4, 4 * round(mu_cal / 4.0))
        return {"dimension": 2, "k": k, "n_est": round(n_est, 2),
                "mean_points": round(mu_cal, 2), "predicted_points": n_pred}

    # Three dimensions: the sphere
    if d == 3:
        if k < 10:
            exact_3d = {2: (1, 6), 3: (2, 12), 4: (3, 8), 5: (4, 6),
                        6: (5, 24), 7: (6, 24), 8: (8, 12), 9: (9, 30)}
            nv, pv = exact_3d[k]
            return {"dimension": 3, "k": k, "n_est": float(nv),
                    "mean_points": float(pv), "predicted_points": pv}

        n_est = 1.2 * k - 4.5
        mu_3d = (12.0 * math.pi / 5.0) * math.sqrt(n_est)
        n_pred = max(6, 6 * round(mu_3d / 6.0))
        return {"dimension": 3, "k": k, "n_est": round(n_est, 2),
                "mean_points": round(mu_3d, 2), "predicted_points": n_pred}

    # Higher dimensions (d >= 4)
    n_est = float(k - 1)
    mu_hd = (math.pi ** (d / 2.0)) / math.gamma(d / 2.0) \
        * (n_est ** (d / 2.0 - 1.0))
    step = 2 * d
    n_pred = max(step, step * round(mu_hd / step))
    return {"dimension": d, "k": k, "n_est": n_est,
            "mean_points": round(mu_hd, 2), "predicted_points": n_pred}

if __name__ == "__main__":
    for dim in [2, 3, 4, 5]:
        print(predict_hypersphere_lattice(1000, d=dim))
