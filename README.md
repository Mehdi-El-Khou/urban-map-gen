# Urban Map Gen

Projet EMSI — Fiche 06 : **photo aérienne → carte routière** (Pix2Pix, modèles A / B / C).

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Mehdi-El-Khou/urban-map-gen/blob/main/UrbanMap_Gen_Setup_Drive.ipynb)

## Notebook

Fichier principal, documenté phase par phase (0 → 6), **avec sorties enregistrées** :

- [`UrbanMap_Gen_Setup_Drive.ipynb`](UrbanMap_Gen_Setup_Drive.ipynb)

## Données générées pendant l'entraînement

```
donnees_generees/
  maps_A_pix2pix/   # epochXXX_fake_B.png : cartes générées par A au fil des epochs
  maps_B_edge/      # … par B (modèle retenu)
  maps_C_cont/      # … par C
```

## Résultats générés (évaluation)

```
results/
  metrics/
    manifest.json              # Phase 1 : partition train/val/test, seed, sens A→B
    hsv_protocol.json          # Phase 2 : seuils HSV du masque routier
    manual_validation.json     # Phase 2 : validation manuelle sur 30 tuiles
    baseline_metrics.json      # Phase 3 : baseline classique (val / test)
    A_pix2pix_metrics.json     # Phase 4 : modèle A
    B_edge_metrics.json        # Phase 5 : modèle B (λ_edge = 15)
    C_cont_metrics.json        # Phase 6 : modèle C (λ_edge = 15, λ_cont = 8)
  masks_hsv/{train,val,test}/  # Phase 2 : masques routiers de référence (vérité terrain)
  baseline_classical/{val,test}/   # Phase 3 : routes extraites par la baseline classique
  masks_pred/
    maps_A_pix2pix/{val,test}/ # routes extraites des cartes générées par A
    maps_B_edge/{val,test}/    # … par B
    maps_C_cont/{val,test}/    # … par C
```

## Fichiers lourds (Google Drive)

Seuls les poids des modèles (`.pth`, ~218 Mo chacun, au-delà de la limite GitHub de 100 Mo) restent sur Drive :
`MyDrive/urbanmap_gen/runs/maps_{A_pix2pix,B_edge,C_cont}/checkpoints/`.
Le dataset Maps est public et téléchargé par la Phase 0 du notebook.

## Résultats test (n = 1098)

| Modèle | Accuracy | IoU | F1 | Durée Colab |
|--------|----------|-----|-----|-------------|
| A Pix2Pix | 90.38 % | 0.4132 | 0.5680 | 2 h 04 |
| **B + contours** | **91.38 %** | **0.4329** | **0.5858** | **2 h 10** |
| C + continuité | 90.68 % | 0.4267 | 0.5802 | 2 h 22 |

**Classement :** B ≻ C ≻ A

## Groupe

Mehdi El Khou · Younes Mach · Marwa Harbal · Abdessamad Ait El Assri
