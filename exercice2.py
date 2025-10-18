"""
Exercice 2 : Loi de refroidissement de Newton
dT/dt = -k(T - Text)
Solution générale : T(t) = Text + (T0 - Text) * e^(-kt)
"""

import numpy as np
import matplotlib.pyplot as plt


def analytical_solution(t: np.ndarray, k: float, T0: float, 
                       Text: float) -> np.ndarray:
    """
    Calcule la solution analytique de dT/dt = -k(T - Text).
    
    Args:
        t: Array des temps
        k: Coefficient de refroidissement
        T0: Température initiale
        Text: Température extérieure
    
    Returns:
        Array des valeurs de T(t)
    """
    return Text + (T0 - Text) * np.exp(-k * t)


def main():
    """Fonction principale pour l'exercice 2."""
    
    print("=" * 60)
    print("EXERCICE 2 : Loi de refroidissement de Newton")
    print("=" * 60)
    
    # a) Solution générale
    print("\na) Solution générale :")
    print("   Équation différentielle : dT/dt = -k(T - Text)")
    print("   Solution générale : T(t) = Text + (T0 - Text) * e^(-kt)")
    
    # Paramètres
    T0 = 80      # Température initiale (°C)
    Text = 20    # Température extérieure (°C)
    k = 0.1      # Coefficient de refroidissement
    t_max = 60   # Temps maximum (minutes)
    
    # b) Calcul de T(10)
    t10 = 10
    T10 = analytical_solution(t10, k, T0, Text)
    print(f"\nb) Calcul de T(10) :")
    print(f"   Paramètres : T0 = {T0}°C, Text = {Text}°C, k = {k}")
    print(f"   T(10) = {Text} + ({T0} - {Text}) * e^(-{k}*10)")
    print(f"   T(10) = {T10:.2f}°C")
    
    # c) Évolution sur [0, 60]
    print(f"\nc) Évolution de T(t) sur [0, {t_max}] minutes :")
    
    t_values = np.linspace(0, t_max, 200)
    T_values = analytical_solution(t_values, k, T0, Text)
    
    # Affichage de quelques points
    print("   t(min) | T(°C)")
    print("   " + "-" * 20)
    for t in np.linspace(0, t_max, 7):
        T = analytical_solution(t, k, T0, Text)
        print(f"   {t:6.1f} | {T:7.2f}")
    
    # Graphique
    plt.figure(figsize=(10, 6))
    plt.plot(t_values, T_values, 'r-', linewidth=2.5, label='T(t)')
    plt.axhline(y=Text, color='b', linestyle='--', linewidth=2, label=f'Température ext. = {Text}°C')
    plt.scatter([0], [T0], color='darkred', s=100, zorder=5, label=f'T(0) = {T0}°C')
    
    plt.title("Loi de refroidissement de Newton : dT/dt = -0.1(T - 20)", 
              fontsize=14, fontweight='bold')
    plt.xlabel("Temps (minutes)", fontsize=12)
    plt.ylabel("Température (°C)", fontsize=12)
    plt.grid(True, alpha=0.3)
    plt.legend(fontsize=11, loc='upper right')
    plt.ylim(15, 85)
    plt.tight_layout()
    plt.show()
    
    print("\n✓ Graphique affiché avec succès !")


if __name__ == "__main__":
    main()