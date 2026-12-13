# Urban Map Gen

Projet EMSI — Fiche 06 : **photo aérienne → carte routière** (Pix2Pix, modèles A / B / C).

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Mehdi-El-Khou/urban-map-gen/blob/main/UrbanMap_Gen_Setup_Drive.ipynb)

## Notebook (GitHub)

Fichier principal, commenté phase par phase, **avec sorties enregistrées** :

- [`UrbanMap_Gen_Setup_Drive.ipynb`](UrbanMap_Gen_Setup_Drive.ipynb)

Les poids (`.pth` ~218 Mo chacun) et le dataset ne sont **pas** sur GitHub.

## Données lourdes (Google Drive)

Dossier Colab : `MyDrive/urbanmap_gen/`

```
urbanmap_gen/
  maps/                      # dataset Maps brut
  maps_prepared_256/         # paires 256×256 train/val/test
  masks_hsv/                 # masques routes
  baseline_classical/
  runs/
    maps_A_pix2pix/
    maps_B_edge/             # modèle retenu
    maps_C_cont/
```

## Résultats test (n = 1098)

| Modèle | Accuracy | IoU | F1 | Durée Colab |
|--------|----------|-----|-----|-------------|
| A Pix2Pix | 90.38 % | 0.4132 | 0.5680 | 2 h 04 |
| **B + contours** | **91.38 %** | **0.4329** | **0.5858** | **2 h 10** |
| C + continuité | 90.68 % | 0.4267 | 0.5802 | 2 h 22 |

**Classement :** B ≻ C ≻ A

## Groupe

Mehdi El Khou · Younes Mach · Marwa Harbal · Abdessamad Ait El Assri
