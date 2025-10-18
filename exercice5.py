"""
Exercice 5 : Modèle épidémiologique SIR simplifié
Système :
    dS/dt = -β*S*I
    dI/dt = β*S*I - γ*I
    dR/dt = γ*I
    S + I + R = N
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp


def sir_model(t: float, y: np.ndarray, N: float, beta: float, 
              gamma: float) -> np.ndarray:
    """
    Définit le système d'équations du modèle SIR.
    
    Args:
        t: Temps courant
        y: Vecteur [S, I, R]
        N: Population totale
        beta: Taux de transmission
        gamma: Taux de récupération
    
    Returns:
        Dérivées [dS/dt, dI/dt, dR/dt]
    """
    S, I, R = y
    
    dSdt = -beta * S * I / N
    dIdt = beta * S * I / N - gamma * I
    dRdt = gamma * I
    
    return np.array([dSdt, dIdt, dRdt])


def find_peak_infection(t: np.ndarray, I: np.ndarray) -> tuple:
    """
    Trouve le pic d'infection.
    
    Args:
        t: Array des temps
        I: Array des infectés
    
    Returns:
        Tuple (temps_pic, valeur_pic, index_pic)
    """
    idx_peak = np.argmax(I)
    return t[idx_peak], I[idx_peak], idx_peak


def main():
    """Fonction principale pour l'exercice 5."""
    
    print("=" * 60)
    print("EXERCICE 5 : Modèle épidémiologique SIR simplifié")
    print("=" * 60)
    
    # Paramètres
    N = 1000        # Population totale
    I0 = 10         # Infectés initiaux
    S0 = N - I0     # Susceptibles initiaux
    R0 = 0          # Rétablis initiaux
    beta = 0.002    # Taux de transmission
    gamma = 0.5     # Taux de récupération
    
    print(f"\na) Paramètres du modèle :")
    print(f"   N (population)      = {N}")
    print(f"   I(0) (infectés)     = {I0}")
    print(f"   S(0) (susceptibles) = {S0}")
    print(f"   R(0) (rétablis)     = {R0}")
    print(f"   β (transmission)    = {beta}")
    print(f"   γ (récupération)    = {gamma}")
    
    # Calcul du nombre de reproduction de base R0
    R_0 = beta * S0 / (N * gamma)
    print(f"\n   Nombre de reproduction de base R₀ = {R_0:.3f}")
    if R_0 > 1:
        print(f"   → Épidémie se propage (R₀ > 1)")
    else:
        print(f"   → Épidémie ne se propage pas (R₀ ≤ 1)")
    
    # b) Simulation numérique
    print(f"\nb) Simulation du modèle SIR :")
    
    y0 = [S0, I0, R0]
    t_span = (0, 100)
    t_eval = np.linspace(0, 100, 2000)
    
    # Résolution numérique
    sol = solve_ivp(sir_model, t_span, y0, args=(N, beta, gamma),
                   t_eval=t_eval, method='RK45', dense_output=True)
    
    S, I, R = sol.y
    t = sol.t
    
    # c) Identifier le pic d'infection
    t_peak, I_peak, idx_peak = find_peak_infection(t, I)
    
    print(f"\nc) Résultats de la simulation :")
    print(f"\n   Pic d'infection :")
    print(f"   • Temps du pic        : t = {t_peak:.2f} jours")
    print(f"   • Nombre d'infectés   : I = {I_peak:.0f} personnes")
    print(f"   • Pourcentage         : {I_peak/N*100:.1f}% de la population")
    
    print(f"\n   État final (t = {t[-1]:.1f}) :")
    print(f"   • Susceptibles  : S = {S[-1]:.0f}  ({S[-1]/N*100:.1f}%)")
    print(f"   • Infectés      : I = {I[-1]:.0f}  ({I[-1]/N*100:.1f}%)")
    print(f"   • Rétablis      : R = {R[-1]:.0f}  ({R[-1]/N*100:.1f}%)")
    print(f"   • Total         : S+I+R = {S[-1]+I[-1]+R[-1]:.0f}")
    
    # Graphique
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    
    # Subplot 1 : Évolution de S, I, R
    ax1 = axes[0]
    ax1.plot(t, S, 'b-', linewidth=2.5, label='Susceptibles (S)')
    ax1.plot(t, I, 'r-', linewidth=2.5, label='Infectés (I)')
    ax1.plot(t, R, 'g-', linewidth=2.5, label='Rétablis (R)')
    
    # Marquer le pic
    ax1.plot(t_peak, I_peak, 'ro', markersize=10, label=f'Pic: {I_peak:.0f} à t={t_peak:.1f}')
    ax1.axvline(x=t_peak, color='r', linestyle='--', alpha=0.5)
    
    ax1.set_xlabel("Temps (jours)", fontsize=12)
    ax1.set_ylabel("Nombre de personnes", fontsize=12)
    ax1.set_title("Modèle SIR : Évolution des compartiments", fontsize=13, fontweight='bold')
    ax1.legend(fontsize=11, loc='right')
    ax1.grid(True, alpha=0.3)
    
    # Subplot 2 : Pourcentages
    ax2 = axes[1]
    ax2.stackplot(t, S/N*100, I/N*100, R/N*100, 
                 labels=['Susceptibles', 'Infectés', 'Rétablis'],
                 colors=['blue', 'red', 'green'], alpha=0.7)
    
    ax2.set_xlabel("Temps (jours)", fontsize=12)
    ax2.set_ylabel("Pourcentage de la population (%)", fontsize=12)
    ax2.set_title("Distribution relative (S, I, R)", fontsize=13, fontweight='bold')
    ax2.legend(fontsize=11, loc='center left')
    ax2.grid(True, alpha=0.3)
    ax2.set_ylim([0, 100])
    
    plt.tight_layout()
    plt.show()
    
    print("\n✓ Graphiques affichés avec succès !")


if __name__ == "__main__":
    main()