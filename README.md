# Urban Map Gen

Projet EMSI — Fiche 06 : traduction **image aérienne → carte routière** avec Pix2Pix (A / B / C).

## Notebook principal

Ouvrir dans Google Colab :

- [`UrbanMap_Gen_Setup_Drive.ipynb`](UrbanMap_Gen_Setup_Drive.ipynb)

Checkpoints / metrics Drive : `MyDrive/urbanmap_gen/runs/maps_{A_pix2pix|B_edge|C_cont}/`

## Résultats test (n=1098)

| Modèle | Accuracy | IoU | F1 |
|--------|----------|-----|-----|
| A Pix2Pix | 90.38% | 0.4132 | 0.5680 |
| **B + contours** | **91.38%** | **0.4329** | **0.5858** |
| C + continuité | 90.68% | 0.4267 | 0.5802 |

**Classement :** B ≻ C ≻ A

## Groupe

Mehdi El Khou · Younes Mach · Marwa Harbal · Abdessamad Ait El Assri
