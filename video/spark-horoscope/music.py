"""Musique éthérée (nappe + carillons) pour L'Horoscope de Spark. Usage : python3 music.py sortie.wav"""
import sys, wave
import numpy as np

SR, DUR = 44100, 90.0
t = np.arange(int(SR * DUR)) / SR
rng = np.random.default_rng(3)
out = np.zeros((len(t), 2))

def env(a, b, fade=3.0):
    return np.clip((t - a) / fade, 0, 1) * np.clip((b - t) / fade, 0, 1)

# nappe : accords lents (la mineur add9 → fa maj7 → do → mi mineur)
chords = [[110, 164.8, 220, 246.9, 329.6], [87.3, 130.8, 174.6, 220, 329.6],
          [130.8, 196, 261.6, 293.7, 392], [82.4, 123.5, 164.8, 246.9, 293.7]]
for i, a in enumerate(np.arange(0, 90, 11.25)):
    for f in chords[i % 4]:
        for side, det in ((0, 0.998), (1, 1.002)):
            lfo = 0.6 + 0.4 * np.sin(2 * np.pi * 0.13 * t + f)
            out[:, side] += 0.018 * env(a - 1.5, a + 12.75, 3.0) * lfo * np.sin(2 * np.pi * f * det * t)

def chime(at, f, amp=0.12, pan=0.5, decay=2.2):
    i0 = int(at * SR); n = int(SR * 5)
    tt = np.arange(min(n, len(t) - i0)) / SR
    sig = sum(w * np.sin(2 * np.pi * f * r * tt) * np.exp(-tt * decay * r ** .5)
              for r, w in ((1, 1), (2.76, .45), (5.4, .25), (8.9, .12)))
    sig *= amp * np.minimum(1, tt / 0.004)
    out[i0:i0 + len(tt), 0] += sig * (1 - pan); out[i0:i0 + len(tt), 1] += sig * pan

pent = [880, 987.8, 1174.7, 1318.5, 1568, 1760]
for a in [0, 10, 25, 35, 45, 55, 68, 78]:           # débuts de scène
    for k, f in enumerate([1318.5, 1760, 2093]):
        chime(a + 0.1 + k * 0.12, f, 0.07, 0.3 + 0.2 * k)
for a in np.arange(0.5, 89, 0.9):                     # poussière d'étoiles
    if rng.random() < 0.55:
        chime(a + rng.random() * 0.5, rng.choice(pent) * rng.choice([1, 2]), 0.025, rng.random())
for a in [11.2, 14.2, 17.2, 20.2]:                    # étoiles qui s'ajoutent
    chime(a, 1568, 0.06, 0.5)
for a in [39.8, 68.9, 73.0]:                          # éclipses / actions
    chime(a, 220, 0.22, 0.5, 0.8); chime(a, 440, 0.12, 0.5, 1.0)
for k, f in enumerate(pent):                          # liste finale
    chime(79 + k * 0.8, f, 0.08, 0.5)
chime(85.2, 110, 0.25, 0.5, 0.5); chime(85.2, 1760, 0.08, 0.5, 0.9)

# tempête du shuffle : bruit filtré qui gonfle
noise = rng.standard_normal(len(t))
k = np.ones(200) / 200
storm = np.convolve(noise, k, mode='same') * 0.9 * env(57.5, 66.5, 2.0) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.7 * t))
out[:, 0] += storm; out[:, 1] += np.roll(storm, 900)

# simple réverbération (échos décroissants)
for d, g in ((0.11, .35), (0.23, .25), (0.37, .18), (0.53, .12), (0.79, .08)):
    s = int(d * SR); out[s:] += g * out[:-s][:, ::-1]
out *= np.clip(t / 1.5, 0, 1)[:, None] * np.clip((DUR - t) / 2.0, 0, 1)[:, None]
out /= np.abs(out).max() / 0.8
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((out * 32767).astype('<i2').tobytes())
