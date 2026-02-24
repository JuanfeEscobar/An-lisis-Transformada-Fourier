import numpy as np
import matplotlib.pyplot as plt

# Frecuencia de muestreo
fs = 1000
t = np.linspace(-1, 1, fs)

# =========================
# Señales en dominio tiempo
# =========================

# Pulso rectangular
pulso = np.where(np.abs(t) < 0.2, 1, 0)

# Función escalón
escalon = np.where(t >= 0, 1, 0)

# Señal senoidal
f = 5  # frecuencia 5 Hz
senoidal = np.sin(2 * np.pi * f * t)

# =========================
# Función para analizar FFT
# =========================

def analizar_senal(senal, nombre):
    fft_vals = np.fft.fft(senal)
    freq = np.fft.fftfreq(len(senal), d=1/fs)

    magnitud = np.abs(fft_vals)
    fase = np.angle(fft_vals)

    plt.figure(figsize=(12,8))

    plt.subplot(3,1,1)
    plt.plot(t, senal)
    plt.title(f"{nombre} - Dominio del Tiempo")

    plt.subplot(3,1,2)
    plt.plot(freq, magnitud)
    plt.title("Magnitud del Espectro")

    plt.subplot(3,1,3)
    plt.plot(freq, fase)
    plt.title("Fase del Espectro")

    plt.tight_layout()
    plt.show()

# =========================
# Ejecutar análisis
# =========================

analizar_senal(pulso, "Pulso Rectangular")
analizar_senal(escalon, "Función Escalón")
analizar_senal(senoidal, "Señal Senoidal")
