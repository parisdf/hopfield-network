import numpy as np
import matplotlib.pyplot as plt

def random_pattern(size=400):
    """
    Genera un patrón aleatorio de ± 1.
    """
    return np.random.choice([-1, 1], size=size)

def pattern_from_string(lines):
    
    """  Convierte un dibujo hecho con caracteres en un vector de ± 1.
    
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
    noisy = np.array(pattern, copy=True) 
       
    n_flip = int(noise * len(noisy))
    
    idx = np.random.choice(len(noisy), size=n_flip, replace=False)
    
    noisy[idx] *= -1
    
    return noisy

def show(pattern, title=""):
    plt.imshow(pattern.reshape(20, 20), cmap='binary')
    plt.title(title)
    plt.axis("off")
    plt.show()
    
    
    

   