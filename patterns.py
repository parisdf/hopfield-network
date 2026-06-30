import numpy as np
import matplotlib.pyplot as plt


def pattern_from_string(lines):
    """
    Convierte un dibujo hecho con caracteres en un vector de ± 1.
    
    '#' -> +1
    '.' -> -1
    """

    data = []

    for row in lines:
        for c in row:
            if c == '#':
                data.append(1)
            else:
                data.append(-1)

    return np.array(data, dtype=int)
HBAR = pattern_from_string([
    ".......##...........",
    ".......##...........",
    "....########........",
    ".......##...........",
    ".......##...........",
    ".......##...........",
    ".......##...........",
    ".......##....##.....",
    ".......##....##.....",
    ".......########.....",
    ".......##....##.....",
    ".......##....##.....",
    ".......##....##.....",
    ".......##....##.....",
    ".......##....##.....",
    ".......##....##.....",
    ".......##....##.....",
    ".......##....##.....",
    "....................",
    "....................",
])
H = pattern_from_string([
    ".#................#.",
    ".#................#.",
    ".#................#.",
    ".#................#.",
    ".#................#.",
    ".#................#.",
    ".#................#.",
    ".#................#.",
    ".#................#.",
    ".##################.",
    ".##################.",
    ".#................#.",
    ".#................#.",
    ".#................#.",
    ".#................#.",
    ".#................#.",
    ".#................#.",
    ".#................#.",
    ".#................#.",
    ".#................#."
])


def add_noise(pattern, noise=0.20):
    """
    Agrega ruido a un patrón dado.
    
    noise_level: fracción de bits a invertir (0.0 a 1.0)
    """
    noisy = pattern.copy()
    
    n_flip = int(noise * len(pattern))
    
    idx = np.random.choice(len(pattern), size=n_flip, replace=False)
    
    noisy[idx] *= -1
    
    return noisy

import matplotlib.pyplot as plt

def show(pattern, title=""):
   
    plt.imshow(pattern.reshape(20, 20), cmap='binary')
    plt.title(title)
    plt.axis("off")
    plt.show()
    
    
    

   