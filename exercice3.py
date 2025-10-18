"""
Exercice 3 : Simulation numérique - Méthode d'Euler
Équation : dy/dt = ry
Méthode : yn+1 = yn + h * f(tn, yn)
"""

import numpy as np
import matplotlib.pyplot as plt
from utils import EulerSolver, plot_comparison


def differential_equation(t: float, y: float) -> float:
    """
    Définit l'équation différentielle dy/dt = 0.2y.
    
    Args:
        t: Temps courant
        y: Valeur courant
    
    Returns:
        Valeur de dy/dt
    """
    r = 0.2
    return r * y


def analytical_solution(t: np.ndarray, y0: float, r: float) -> np.ndarray:
    """
    Solution analytique : y(t) = y0 * e^(rt).
    
    Args:
        t: Array des temps
        y0: Condition initiale
        r: Taux de croissance
    
    Returns:
        Array des valeurs analytiques
    """
    return y0 * np.exp(r * t)


def main():
    """Fonction principale pour l'exercice 3."""
    
    print("=" * 60)
    print("EXERCICE 3 : Simulation numérique - Méthode d'Euler")
    print("=" * 60)
    
    # Paramètres
    h = 0.1           # Pas de temps
    r = 0.2           # Taux de croissance
    y0 = 100          # Condition initiale
    t_max = 10        # Temps maximum
    
    print(f"\na) Implémentation de la méthode d'Euler")
    print(f"   Équation : dy/dt = {r}y")
    print(f"   Formule : yn+1 = yn + h * f(tn, yn)")
    print(f"   Paramètres : h = {h}, y0 = {y0}, t_max = {t_max}")
    
    # b) Résolution numérique avec Euler
    print(f"\nb) Calcul avec la méthode d'Euler :")
    
    solver = EulerSolver(differential_equation, y0, t_max, h)
    t_numerical, y_numerical = solver.solve()
    
    print(f"   Nombre d'itérations : {len(t_numerical)}")
    print("\n   Premiers pas de simulation :")
    print("   n  |  t(n) | y_numerical | y_analytical | erreur")
    print("   " + "-" * 55)
    
    t_analytical = np.array(t_numerical)
    y_analytical = analytical_solution(t_analytical, y0, r)
    
    for i in range(min(11, len(t_numerical))):
        t = t_numerical[i]
        y_num = y_numerical[i]
        y_ana = y_analytical[i]
        error = abs(y_num - y_ana)
        print(f"   {i:2d} | {t:5.1f} | {y_num:11.4f} | {y_ana:12.4f} | {error:8.4f}")
    
    # c) Comparaison analytique vs numérique
    print(f"\nc) Comparaison des solutions :")
    
    # Valeurs finales
    y_num_final = y_numerical[-1]
    y_ana_final = y_analytical[-1]
    erreur_relative = abs(y_num_final - y_ana_final) / y_ana_final * 100
    
    print(f"   À t = {t_max} :")
    print(f"   • Solution numérique   : y = {y_num_final:.4f}")
    print(f"   • Solution analytique  : y = {y_ana_final:.4f}")
    print(f"   • Erreur relative      : {erreur_relative:.2f}%")
    
    # Graphique de comparaison
    plt.figure(figsize=(12, 5))
    
    # Subplot 1 : Comparaison
    plt.subplot(1, 2, 1)
    plt.plot(t_analytical, y_analytical, 'r-', linewidth=2.5, label="Analytique")
    plt.plot(t_numerical, y_numerical, 'b--', linewidth=2, marker='o', 
             markersize=3, alpha=0.7, label="Euler (h=0.1)")
    plt.title("Comparaison : Analytique vs Euler", fontsize=12, fontweight='bold')
    plt.xlabel("Temps", fontsize=11)
    plt.ylabel("y", fontsize=11)
    plt.legend(fontsize=10)
    plt.grid(True, alpha=0.3)
    
    # Subplot 2 : Erreur
    plt.subplot(1, 2, 2)
    erreur = np.abs(y_numerical - y_analytical)
    plt.plot(t_numerical, erreur, 'g-', linewidth=2)
    plt.fill_between(t_numerical, erreur, alpha=0.3, color='green')
    plt.title("Erreur d'approximation", fontsize=12, fontweight='bold')
    plt.xlabel("Temps", fontsize=11)
    plt.ylabel("Erreur absolue", fontsize=11)
    plt.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.show()
    
    print("\n✓ Graphiques affichés avec succès !")


if __name__ == "__main__":
    main()