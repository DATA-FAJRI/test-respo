# L'Horoscope de Spark

Vidéo verticale 9:16 de 90 s (1080×1920, 30 i/s) qui explique Spark (lazy evaluation, DAG, actions, Catalyst, shuffle, cache) en 8 scènes au style astrologique.

- `scene.html` : l'animation (canvas, `render(t)` déterministe). Ouvrir `scene.html?t=42` pour voir un instant.
- `music.py` : nappe et carillons générés avec numpy.
- `render.cjs` : exporte le MP4 avec Playwright et ffmpeg.
- `preview.cjs` : captures PNG d'instants donnés.

```bash
python3 music.py music.wav
node render.cjs music.wav horoscope-de-spark.mp4 30
```

Pas de voix off : la narration est affichée en sous-titres. Pour ajouter une voix, la mixer avec ffmpeg sur le MP4 final.
