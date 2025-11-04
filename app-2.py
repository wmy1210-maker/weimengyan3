import random, math
import numpy as np
from matplotlib.colors import hsv_to_rgb
import matplotlib.pyplot as plt

def blob(center=(0.5, 0.5), r=0.3, points=360, wobble=0.12, complexity=1):
    angles = np.linspace(0, 2*math.pi, points, endpoint=False)
    radii = r * (1 + wobble*(np.random.rand(points)-0.5) +
                0.03*complexity*np.sin(angles*5 + np.random.rand()*2*math.pi))
    x = center[0] + radii * np.cos(angles)
    y = center[1] + radii * np.sin(angles)
    return x, y

def make_palette(k=6, mode="random", base_h=0.60):
    cols = []
    for _ in range(k):
        if mode == "pastel":
            h = random.random(); s = random.uniform(0.12, 0.30); v = random.uniform(0.92, 1.00)
        elif mode == "vivid":
            h = random.random(); s = random.uniform(0.85, 1.00); v = random.uniform(0.85, 1.00)
        elif mode == "mono":
            h = base_h;         s = random.uniform(0.25, 0.65); v = random.uniform(0.55, 1.00)
        elif mode == "dark":
            h = random.random(); s = random.uniform(0.40, 0.80); v = random.uniform(0.20, 0.50)
        else:
            h = random.random(); s = random.uniform(0.30, 1.00); v = random.uniform(0.55, 1.00)
        cols.append(tuple(hsv_to_rgb([h, s, v])))
    return cols

STYLE_PRESETS = {
    "Minimal":    dict(n_layers=6,  wobble_range=(0.02,0.07), alpha_range=(0.35,0.55),
                      palette_mode="pastel", complexity=0.5),
    "Vivid":      dict(n_layers=13, wobble_range=(0.06,0.22), alpha_range=(0.40,0.75),
                      palette_mode="vivid", complexity=1.2),
    "NoiseTouch": dict(n_layers=16, wobble_range=(0.10,0.28), alpha_range=(0.28,0.52),
                      palette_mode="mono", complexity=1.8),
    "DarkMood":   dict(n_layers=9,  wobble_range=(0.05,0.15), alpha_range=(0.45,0.70),
                      palette_mode="dark", background=(0.1,0.1,0.12))
}

def generate_poster(style=None, seed=None, save_path=None, dpi=320,
                    n_layers=10,
                    radius_range=(0.18, 0.48),
                    wobble_range=(0.04, 0.22),
                    alpha_range=(0.30, 0.65),
                    figsize=(8,11),
                    background=(0.99,0.99,0.985),
                    palette_mode="pastel",
                    complexity=1.0):

    if style in STYLE_PRESETS:
        preset = STYLE_PRESETS[style]
        n_layers     = preset.get("n_layers", n_layers)
        wobble_range = preset.get("wobble_range", wobble_range)
        alpha_range  = preset.get("alpha_range", alpha_range)
        palette_mode = preset.get("palette_mode", palette_mode)
        background   = preset.get("background", background)
        complexity   = preset.get("complexity", complexity)

    if seed is not None:
        random.seed(seed); np.random.seed(seed)

    plt.figure(figsize=figsize)
    ax = plt.gca()
    ax.axis('off')
    ax.set_facecolor(background)

    palette_size = max(6, min(12, n_layers//2))
    palette = make_palette(palette_size, mode=palette_mode)

    for _ in range(n_layers):
        cx = random.uniform(0.1, 0.9)
        cy = random.uniform(0.1, 0.9)
        rr  = random.uniform(*radius_range)
        wob = random.uniform(*wobble_range)
        x, y = blob(center=(cx, cy), r=rr, wobble=wob, complexity=complexity)
        color = random.choice(palette)
        alpha = random.uniform(*alpha_range)
        edge_alpha = 0.05 if palette_mode != "dark" else 0.15
        ax.fill(x, y, color=color, alpha=alpha,
                edgecolor=(0.5,0.5,0.5, edge_alpha), linewidth=0.3)

    text_color = (0.1,0.1,0.1) if background[0] > 0.5 else (0.9,0.9,0.9)
    ax.text(0.05, 0.95, f"Generative Poster • {style or 'Custom'}",
            fontsize=14, weight='bold', color=text_color, transform=ax.transAxes)
    ax.set_xlim(0,1); ax.set_ylim(0,1)

    fig = plt.gcf()
    if save_path:
        fig.savefig(save_path, dpi=dpi, bbox_inches="tight", pad_inches=0.1)
    return fig, ax

if __name__ == "__main__":
    generate_poster(style="Minimal", seed=42)
    plt.show()
