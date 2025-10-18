"""
Exercice 1 : Croissance exponentielle
dN/dt = rN, N(0) = N0
Solution analytique : N(t) = N0 * e^(rt)
"""

import numpy as np
import matplotlib.pyplot as plt


def analytical_solution(t: np.ndarray, r: float, N0: float) -> np.ndarray:
    """
    Calcule la solution analytique de l'équation dN/dt = rN.
    
    Args:
        t: Array des temps
        r: Taux de croissance
        N0: Population initiale
    
    Returns:
        Array des valeurs de N(t)
    """
    return N0 * np.exp(r * t)


def main():
    """Fonction principale pour l'exercice 1."""
    
    # a) Solution analytique : N(t) = N0 * e^(rt)
    print("=" * 60)
    print("EXERCICE 1 : Croissance exponentielle")
    print("=" * 60)
    print("\na) Solution analytique : N(t) = N0 * e^(rt)")
    print("   Cette est obtenue par séparation des variables :")
    print("   dN/N = r*dt")
    print("   ln(N) = rt + C")
    print("   N(t) = N0 * e^(rt)")
    
    # b) Paramètres
    r = 0.2
    N0 = 100
    t_max = 20
    
    # c) Calcul et affichage
    print(f"\nb) Paramètres : r = {r}, N0 = {N0}, t ∈ [0, {t_max}]")
    
    t_values = np.linspace(0, t_max, 100)
    N_values = analytical_solution(t_values, r, N0)
    
    # Affichage de quelques valeurs
    print("\n   Évolution de N(t) :")
    print("   t(années) | N(t)")
    print("   " + "-" * 25)
    for t in np.linspace(0, t_max, 11):
        N = analytical_solution(t, r, N0)
        print(f"   {t:6.1f}   | {N:10.2f}")
    
    # Graphique
    plt.figure(figsize=(10, 6))
    plt.plot(t_values, N_values, 'b-', linewidth=2.5)
    plt.scatter([0], [N0], color='red', s=100, zorder=5, label='N(0) = 100')
    
    plt.title("Croissance exponentielle : dN/dt = 0.2N", 
              fontsize=14, fontweight='bold')
    plt.xlabel("Temps (années)", fontsize=12)
    plt.ylabel("Population N(t)", fontsize=12)
    plt.grid(True, alpha=0.3)
    plt.legend(fontsize=11)
    plt.tight_layout()
    plt.show()
    
    print("\n✓ Graphique affiché avec succès !")


if __name__ == "__main__":
    main()