# ⚡ Guide de démarrage rapide

Suivez ces étapes pour commencer en moins de 5 minutes.

---

## Installation (2 min)

### 1. Vérifier Python

```bash
python --version
# Doit afficher Python 3.8+
```

Si Python n'est pas installé, téléchargez-le : https://python.org

### 2. Installer les dépendances

```bash
pip install -r requirements.txt
```

**✓ C'est tout !**

---

## Lancer les exercices

### Option 1 : Mode interactif (recommandé)

```bash
python run_all.py
```

Puis sélectionnez l'exercice que vous souhaitez exécuter.

### Option 2 : Exercice spécifique

```bash
python exercice1.py
python exercice2.py
python exercice3.py
python exercice4.py
python exercice5.py
python exercice6.py
```

### Option 3 : Batch (plusieurs exercices)

```bash
python run_all.py 1 2 3
python run_all.py 4 5 6
```

---

## Exemple de sortie

```
================================================================================
EXERCICE 1 : Croissance exponentielle
================================================================================

a) Solution analytique : N(t) = N0 * e^(rt)
   Cette est obtenue par séparation des variables :
   ...

b) Paramètres : r = 0.2, N0 = 100, t ∈ [0, 20]

   Évolution de N(t) :
   t(années) | N(t)
   -------------------------
      0.0   |    100.00
      2.0   |    149.18
      4.0   |    222.55
   ...

✓ Graphique affiché avec succès !
```

---

## Checklist de vérification

```bash
# 1. Vérifier Python
python --version

# 2. Vérifier les dépendances
python -c "import numpy, matplotlib, scipy; print('✓ OK')"

# 3. Vérifier les fichiers
ls utils.py exercice1.py exercice2.py exercice3.py exercice4.py exercice5.py exercice6.py

# 4. Lancer un test
python exercice1.py
```

Si tout est ✓, vous êtes prêt !

---

## Problèmes courants

### "ModuleNotFoundError: No module named 'numpy'"

```bash
pip install numpy matplotlib scipy
```

### "FileNotFoundError: [Errno 2] No such file or directory: 'utils.py'"

Vérifiez que vous êtes dans le bon répertoire :
```bash
ls utils.py  # Doit exister
```

### Les graphiques ne s'affichent pas

Ajouter au début du fichier :
```python
import matplotlib
matplotlib.use('TkAgg')
```

### "ImportError: No module named 'scipy.integrate'"

```bash
pip install --upgrade scipy
```

---

## Fichiers du projet

```
.
├── README.md              ← Documentation complète
├── requirements.txt       ← Dépendances
├── run_all.py            ← Lanceur interactif
│
├── utils.py              ← Module partagé  OBLIGATOIRE
├── exercice1.py          ← Croissance exponentielle
├── exercice2.py          ← Refroidissement de Newton
├── exercice3.py          ← Méthode d'Euler
├── exercice4.py          ← Système 2D
├── exercice5.py          ← Modèle SIR
└── exercice6.py          ← Classe POO
```

---

## Prochaines étapes

**Exécutez** : `python run_all.py`
