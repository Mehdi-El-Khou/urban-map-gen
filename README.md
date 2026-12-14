# Urban Map Gen

Projet EMSI — Fiche 06 : **photo aérienne → carte routière** (Pix2Pix, modèles A / B / C).

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Mehdi-El-Khou/urban-map-gen/blob/main/UrbanMap_Gen_Setup_Drive.ipynb)

## Notebook

Fichier principal, documenté phase par phase (0 → 6), **avec sorties enregistrées** :

- [`UrbanMap_Gen_Setup_Drive.ipynb`](UrbanMap_Gen_Setup_Drive.ipynb)

## Données générées (dans ce dépôt)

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
  masks_hsv/{val,test}/        # masques routiers de référence (vérité terrain)
  baseline_classical/{val,test}/   # routes extraites par la baseline classique
  masks_pred/
    maps_A_pix2pix/{val,test}/ # routes extraites des cartes générées par A
    maps_B_edge/{val,test}/    # … par B (modèle retenu)
    maps_C_cont/{val,test}/    # … par C
figures/                       # figures produites (pipeline, exemples, comparaisons A/B/C)
```

## Données lourdes (Google Drive)

Trop lourds pour GitHub : poids des modèles (`.pth`, ~218 Mo chacun), dataset Maps brut et préparé, masques du split train.

Dossier Drive : `MyDrive/urbanmap_gen/`

```
urbanmap_gen/
  maps/                      # dataset Maps brut
  maps_prepared_256/         # paires 256×256 train/val/test
  masks_hsv/                 # masques routes (train/val/test)
  baseline_classical/
  runs/
    maps_A_pix2pix/checkpoints/
    maps_B_edge/checkpoints/ # modèle retenu
    maps_C_cont/checkpoints/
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
