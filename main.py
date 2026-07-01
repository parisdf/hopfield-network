import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

from hopfield import HopfieldNetwork
from patterns import random_pattern, add_noise, H, HBAR



N = len(random_pattern())

P = 100

patterns = [H, HBAR] + [random_pattern(N) for _ in range(P)]
T = 0.0
T = [0, 0.5, 1.0, 2.0, 5.0]
noise = 0.25
epochs = 30

net = HopfieldNetwork(N)
net.train(patterns)
target = HBAR # Selecciona el primer patrón como objetivo

"target = patterns[0]"  # Selecciona el primer patrón como objetivo
noisy = add_noise(target, noise)

history, energies, overlaps = net.run_animation(
    noisy,
    target_pattern = target,
    max_epochs=epochs,
    T=T
)


fig = plt.figure(figsize=(12,8))

gs = fig.add_gridspec(2,3)

# Original
ax_original = fig.add_subplot(gs[0,0])
ax_original.imshow(target.reshape(20,20), cmap="binary")
ax_original.set_title("Patrón original")
ax_original.axis("off")

# Ruido
ax_noise = fig.add_subplot(gs[0,1])
ax_noise.imshow(noisy.reshape(20,20), cmap="binary")
ax_noise.set_title("Patrón con ruido")
ax_noise.axis("off")

# Estado actual
ax_state = fig.add_subplot(gs[0,2])

img = ax_state.imshow(history[0].reshape(20,20),
                      cmap="binary",
                      vmin=-1,
                      vmax=1)

ax_state.axis("off")

title = ax_state.set_title("Época 0")

# Energía
ax_E = fig.add_subplot(gs[1,0])

line_E, = ax_E.plot([], [], lw=2)

ax_E.set_xlim(0, len(energies)-1)
ax_E.set_ylim(min(energies)-5,
              max(energies)+5)

ax_E.set_title("Energía")

# Overlap
ax_M = fig.add_subplot(gs[1,1])

line_M, = ax_M.plot([], [], lw=2)

ax_M.set_xlim(0, len(overlaps))

ax_M.set_ylim(-1,1)

ax_M.set_title("Overlap")

def animate(frame):

    img.set_data(
        history[frame].reshape(20,20)
    )

    title.set_text(f"Estado actual\nÉpoca {frame}")

    line_E.set_data(
        range(frame+1),
        energies[:frame+1]
    )

    if frame > 0:

        line_M.set_data(
            range(frame),
            overlaps[:frame]
        )

    return img, line_E, line_M

ani = FuncAnimation(
    fig,
    animate,
    frames=len(history),
    interval=20,
    repeat=False
)

plt.tight_layout()
plt.show()