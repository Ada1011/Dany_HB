import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# Configuración
fig, ax = plt.subplots(figsize=(6, 8))
fig.patch.set_facecolor('#6a0d45')  # fondo rosa oscuro
ax.set_facecolor('#6a0d45')
ax.set_xlim(-3, 3)
ax.set_ylim(-2, 5)
ax.axis('off')

# Función para dibujar gerbera
def draw_gerbera(x, y, color, sway):
    for angle in np.linspace(0, 2*np.pi, 20):
        px = x + 0.5 * np.cos(angle + sway)
        py = y + 0.5 * np.sin(angle + sway)
        ax.add_patch(plt.Circle((px, py), 0.08, color=color, alpha=0.9))
    ax.add_patch(plt.Circle((x, y), 0.15, color='brown'))

# Función de animación
def update(frame):
    ax.clear()
    ax.set_xlim(-3, 3)
    ax.set_ylim(-2, 5)
    ax.axis('off')
    ax.set_facecolor('#6a0d45')

    sway = np.sin(frame * 0.2) * 0.3

    # Tallos (movimiento)
    stems = [(-1.5, 4), (-0.8, 3.5), (0, 4), (0.8, 3.5), (1.5, 4)]
    for x, y in stems:
        ax.plot([0, x + sway], [0, y], color='green', linewidth=2)

    # Flores
    draw_gerbera(-1.5 + sway, 4, 'red', sway)
    draw_gerbera(-0.8 - sway, 3.5, 'orange', sway)
    draw_gerbera(0, 4, 'yellow', sway)
    draw_gerbera(0.8 + sway, 3.5, 'pink', sway)
    draw_gerbera(1.5 - sway, 4, 'purple', sway)

    # Texto
    ax.text(0, -1.2, "¡FELÍZ CUMPLEAÑOS DANY!",
            color='white', fontsize=16, ha='center', weight='bold')

# Crear animación
ani = FuncAnimation(fig, update, frames=40, interval=100)

# Guardar como GIF
ani.save("gerberas_dany.gif", writer="pillow")

print("GIF creado: gerberas_dany.gif")
