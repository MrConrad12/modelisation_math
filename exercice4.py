"""
Exercice 4 : Système dynamique à deux variables
Système :
    dx/dt = 3x - 4y
    dy/dt = x + y
Forme matricielle : Ẋ = AX
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp


def system_equations(t: float, X: np.ndarray) -> np.ndarray:
    """
    Définit le système d'équations différentielles.
    
    Args:
        t: Temps courant
        X: Vecteur [x, y]
    
    Returns:
        Dérivées [dx/dt, dy/dt]
    """
    x, y = X
    dxdt = 3 * x - 4 * y
    dydt = x + y
    return np.array([dxdt, dydt])


def get_matrix_A() -> np.ndarray:
    """
    Retourne la matrice A du système Ẋ = AX.
    
    Returns:
        Matrice 2x2 du système
    """
    return np.array([[3, -4],
                     [1, 1]])


def analyze_stability(A: np.ndarray) -> tuple:
    """
    Analyse la stabilité du système.
    
    Args:
        A: Matrice du système
    
    Returns:
        Tuple (eigenvalues, eigenvectors, stability_text)
    """
    eigenvalues, eigenvectors = np.linalg.eig(A)
    
    # Déterminer la stabilité
    if np.all(eigenvalues.real < 0):
        stability = "Stable (nœud stable)"
    elif np.all(eigenvalues.real > 0):
        stability = "Instable (nœud instable)"
    else:
        stability = "Point selle (instable)"
    
    return eigenvalues, eigenvectors, stability


def main():
    """Fonction principale pour l'exercice 4."""
    
    print("=" * 60)
    print("EXERCICE 4 : Système dynamique à deux variables")
    print("=" * 60)
    
    # a) Forme matricielle
    print("\na) Système sous forme matricielle Ẋ = AX :")
    print("   dx/dt = 3x - 4y")
    print("   dy/dt = x + y")
    
    A = get_matrix_A()
    print(f"\n   Matrice A :")
    print(f"   ┌       ┐")
    print(f"   │  3  -4│")
    print(f"   │  1   1│")
    print(f"   └       ┘")
    
    # b) Valeurs propres
    print(f"\nb) Valeurs propres de A :")
    eigenvalues, eigenvectors, stability = analyze_stability(A)
    
    for i, (lam, vec) in enumerate(zip(eigenvalues, eigenvectors.T)):
        print(f"\n   λ{i+1} = {lam:.4f}")
        print(f"   Vecteur propre v{i+1} = [{vec[0]:.4f}, {vec[1]:.4f}]")
    
    # c) Stabilité
    print(f"\nc) Analyse de stabilité :")
    print(f"   {stability}")
    
    if eigenvalues[0].real < 0 and eigenvalues[1].real < 0:
        print("   → Le système converge vers le point d'équilibre (0, 0)")
    elif eigenvalues[0].real > 0 and eigenvalues[1].real > 0:
        print("   → Le système diverge depuis le point d'équilibre (0, 0)")
    else:
        print("   → Le système a un comportement de point selle")
    
    # d) Simulation numérique
    print(f"\nd) Simulation numérique du système :")
    
    # Conditions initiales
    initial_conditions = [
        [1, 0],
        [0, 1],
        [1, 1],
        [-1, 0],
        [0, -1]
    ]
    
    t_span = (0, 5)
    t_eval = np.linspace(0, 5, 500)
    
    solutions = []
    for ic in initial_conditions:
        sol = solve_ivp(system_equations, t_span, ic, t_eval=t_eval, 
                       method='RK45', dense_output=True)
        solutions.append(sol)
    
    # Visualisation
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    
    # Subplot 1 : Portrait de phase
    ax1 = axes[0]
    
    # Champ de vecteurs
    x_field = np.linspace(-3, 3, 15)
    y_field = np.linspace(-3, 3, 15)
    X_field, Y_field = np.meshgrid(x_field, y_field)
    
    dX = 3 * X_field - 4 * Y_field
    dY = X_field + Y_field
    
    ax1.quiver(X_field, Y_field, dX, dY, alpha=0.6)
    
    # Trajectoires
    colors = ['r', 'b', 'g', 'm', 'c']
    for i, sol in enumerate(solutions):
        ax1.plot(sol.y[0], sol.y[1], color=colors[i], linewidth=2, 
                label=f"IC: {initial_conditions[i]}")
        ax1.plot(sol.y[0, 0], sol.y[1, 0], 'o', color=colors[i], markersize=8)
    
    ax1.set_xlim(-3, 3)
    ax1.set_ylim(-3, 3)
    ax1.set_xlabel("x", fontsize=12)
    ax1.set_ylabel("y", fontsize=12)
    ax1.set_title("Portrait de phase", fontsize=13, fontweight='bold')
    ax1.grid(True, alpha=0.3)
    ax1.legend(fontsize=9, loc='best')
    ax1.axhline(y=0, color='k', linewidth=0.5)
    ax1.axvline(x=0, color='k', linewidth=0.5)
    
    # Subplot 2 : Évolution temporelle
    ax2 = axes[1]
    
    for i, sol in enumerate(solutions):
        ax2.plot(sol.t, sol.y[0], '--', linewidth=2, label=f"x (IC: {initial_conditions[i]})", 
                color=colors[i])
        ax2.plot(sol.t, sol.y[1], '-', linewidth=2, label=f"y (IC: {initial_conditions[i]})", 
                color=colors[i], alpha=0.7)
    
    ax2.set_xlabel("Temps", fontsize=12)
    ax2.set_ylabel("x, y", fontsize=12)
    ax2.set_title("Évolution temporelle", fontsize=13, fontweight='bold')
    ax2.grid(True, alpha=0.3)
    ax2.legend(fontsize=8, loc='best')
    
    plt.tight_layout()
    plt.show()
    
    print("\n✓ Graphiques affichés avec succès !")


if __name__ == "__main__":
    main()