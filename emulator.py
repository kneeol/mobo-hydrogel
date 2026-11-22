"""Synthetic emulator for an injectable thermoresponsive hydrogel.

Two design variables: polymer wt%, crosslinker wt%.
Two objectives (both maximized): release duration (h), injectability (score 0-100).
Parameter values are chosen for physically plausible trends, not fitted to data.
"""
import torch

dtype = torch.double

# ---- paste here: ----
# columns: [polymer wt%, crosslinker wt%]
bounds = torch.tensor([
    [15, 0],    # lower bounds
    [30, 3],    # upper bounds
], dtype=dtype)

print(bounds, bounds.shape)

# --- Release duration parameters (chosen for plausible trends, not fitted) ---
P_MIN, P_MAX = 15.0, 30.0
K_POLY  = 3.5    # polymer saturation rate: ~83% of effect reached by mid-range
FLOOR   = 0.33   # 15 wt% gel releases ~1/3 as long as the densest gel
R0      = 0.09   # crosslinker:polymer ratio at the sweet spot
W       = 0.05   # sweet-spot width in ratio units
BOOST   = 0.6    # sweet spot extends release by up to 60%
T_SCALE = 46.0   # hours; best formulation ≈ 72 h

def release_duration(X):
    p = X[..., 0]                      # polymer wt%
    c = X[..., 1]                      # crosslinker wt%

    # 1. polymer effect: saturating, from FLOOR up to ~1
    p_n = (p - P_MIN) / (P_MAX - P_MIN)
    polymer_term = FLOOR + (1 - FLOOR) * (1 - torch.exp(-K_POLY * p_n))

    # 2. crosslinker effect: sweet spot in the crosslinker:polymer ratio
    r = c / p
    crosslink_term = 1 + BOOST * torch.exp(-((r - R0) / W) ** 2)

    # 3. combine and scale to hours
    return T_SCALE * polymer_term * crosslink_term

# --- Injectability parameters (chosen for plausible trends, not fitted) ---
C_MAX  = 3.0     # max crosslinker wt%, for rescaling
A_POLY = 1.2     # polymer penalty strength
B_CROSS = 0.51    # crosslinker penalty strength

def injectability(X):
    p = X[..., 0]
    c = X[..., 1]

    p_n = (p - P_MIN) / (P_MAX - P_MIN)    # polymer rescaled to [0, 1]
    c_n = c / C_MAX                        # crosslinker rescaled to [0, 1]

    polymer_term = torch.exp(-A_POLY * p_n ** 2)
    crosslink_term = torch.exp(-B_CROSS * c_n)

    return 100 * polymer_term * crosslink_term

# --- Measurement noise (one standard deviation per objective) ---
NOISE_SE = torch.tensor([2, 3], dtype=dtype)   # [release (h), injectability (score)]

def true_objectives(X):
    """Noise-free objectives, shape (n, 2): [release, injectability]."""
    return torch.stack([release_duration(X), injectability(X)], dim=-1)

def observe(X):
    """Simulated lab experiment: true objectives plus Gaussian measurement noise."""
    Y = true_objectives(X)
    return Y + NOISE_SE * torch.randn_like(Y)