"""
Exercice 6 : Application orientée objet
Classe SystemeDynamique pour résoudre les équations différentielles.
Teste sur : dy/dt = -0.1y + 2
"""

import numpy as np
import matplotlib.pyplot as plt
from typing import Callable, Tuple
from scipy.integrate import solve_ivp


class SystemeDynamique:
    """
    Classe pour résoudre et analyser les systèmes dynamiques.
    
    Attributes:
        f: Fonction différentielle (fonction de t et y)
        y0: Condition initiale
        t_max: Temps maximum de simulation
        h: Pas de temps (pour Euler)
        t_values: Liste des temps simulés
        y_values: Liste des valeurs simulées
    """
    
    def __init__(self, f: Callable, y0: float, t_max: float, h: float = 0.01):
        """
        Initialise le système dynamique.
        
        Args:
            f: Fonction f(t, y) définissant dy/dt = f(t, y)
            y0: Condition initiale y(0)
            t_max: Temps maximum de simulation
            h: Pas de temps pour la méthode d'Euler
        """
        self.f = f
        self.y0 = y0
        self.t_max = t_max
        self.h = h
        self.t_values = []
        self.y_values = []
    
    def euler(self) -> Tuple[np.ndarray, np.ndarray]:
        """
        Résout l'équation différentielle avec la méthode d'Euler.
        
        Formula: yn+1 = yn + h * f(tn, yn)
        
        Returns:
            Tuple (t_values, y_values) contenant les temps et valeurs
        """
        t = 0.0
        y = self.y0
        
        self.t_values = [t]
        self.y_values = [y]
        
        while t < self.t_max:
            dy = self.f(t, y)
            y = y + self.h * dy
            t += self.h
            
            self.t_values.append(t)
            self.y_values.append(y)
        
        return np.array(self.t_values), np.array(self.y_values)
    
    def rk45(self) -> Tuple[np.ndarray, np.ndarray]:
        """
        Résout l'équation différentielle avec la méthode RK45 (plus précis).
        
        Returns:
            Tuple (t_values, y_values) contenant les temps et valeurs
        """
        def system(t, y):
            return [self.f(t, y[0])]
        
        sol = solve_ivp(system, (0, self.t_max), [self.y0], method='RK45',
                       dense_output=True, max_step=self.h)
        
        self.t_values = sol.t.tolist()
        self.y_values = sol.y[0].tolist()
        
        return np.array(self.t_values), np.array(self.y_values)
    
    def plot(self, title: str = "Évolution du système",
            xlabel: str = "Temps", ylabel: str = "y",
            show_euler: bool = False):
        """
        Affiche la courbe d'évolution du système.
        
        Args:
            title: Titre du graphique
            xlabel: Label de l'axe x
            ylabel: Label de l'axe y
            show_euler: Si True, compare avec solution d'Euler
        """
        if not self.t_values or not self.y_values:
            raise ValueError("Aucune simulation à afficher. Appelez euler() ou rk45() d'abord.")
        
        t = np.array(self.t_values)
        y = np.array(self.y_values)
        
        plt.figure(figsize=(10, 6))
        plt.plot(t, y, 'b-', linewidth=2.5, label='Solution')
        plt.scatter([t[0]], [y[0]], color='red', s=100, zorder=5,
                   label=f'CI: y(0) = {self.y0}')
        
        plt.title(title, fontsize=14, fontweight='bold')
        plt.xlabel(xlabel, fontsize=12)
        plt.ylabel(ylabel, fontsize=12)
        plt.grid(True, alpha=0.3)
        plt.legend(fontsize=11)
        plt.tight_layout()
        plt.show()
    
    def get_results(self) -> Tuple[np.ndarray, np.ndarray]:
        """
        Retourne les résultats de la simulation.
        
        Returns:
            Tuple (t_values, y_values)
        """
        return np.array(self.t_values), np.array(self.y_values)
    
    def print_summary(self):
        """Affiche un résumé des résultats."""
        if not self.t_values:
            print("Aucune simulation à afficher.")
            return
        
        t = np.array(self.t_values)
        y = np.array(self.y_values)
        
        print(f"\nRésumé de la simulation :")
        print(f"  Temps initial       : t = {t[0]:.4f}")
        print(f"  Temps final         : t = {t[-1]:.4f}")
        print(f"  Condition initiale  : y(0) = {y[0]:.4f}")
        print(f"  Valeur finale       : y(T) = {y[-1]:.4f}")
        print(f"  Nombre de pas       : {len(t)}")
        print(f"  Variation totale    : Δy = {y[-1] - y[0]:.4f}")


def equation_test(t: float, y: float) -> float:
    """
    Équation test : dy/dt = -0.1y + 2
    Solution analytique : y(t) = 20 + (y0 - 20)*e^(-0.1t)
    
    Args:
        t: Temps courant
        y: Valeur courante
    
    Returns:
        dy/dt
    """
    return -0.1 * y + 2


def analytical_solution_test(t: np.ndarray, y0: float) -> np.ndarray:
    """
    Solution analytique de dy/dt = -0.1y + 2.
    
    Args:
        t: Array des temps
        y0: Condition initiale
    
    Returns:
        Array des valeurs analytiques
    """
    return 20 + (y0 - 20) * np.exp(-0.1 * t)


def main():
    """Fonction principale pour l'exercice 6."""
    
    print("=" * 70)
    print("EXERCICE 6 : Classe SystemeDynamique - Application POO")
    print("=" * 70)
    
    # Paramètres
    y0 = 10
    t_max = 50
    h = 0.1
    
    print(f"\nÉquation test : dy/dt = -0.1y + 2")
    print(f"Condition initiale : y(0) = {y0}")
    print(f"Temps maximum : t = {t_max}")
    print(f"Pas de temps (Euler) : h = {h}")
    
    # a) Création du système
    print(f"\n--- Méthode d'Euler ---")
    systeme_euler = SystemeDynamique(equation_test, y0, t_max, h)
    t_euler, y_euler = systeme_euler.euler()
    systeme_euler.print_summary()
    
    # b) Résolution avec RK45 (plus précis)
    print(f"\n--- Méthode RK45 ---")
    systeme_rk45 = SystemeDynamique(equation_test, y0, t_max, h)
    t_rk45, y_rk45 = systeme_rk45.rk45()
    systeme_rk45.print_summary()
    
    # c) Solution analytique
    print(f"\n--- Solution analytique ---")
    t_ana = np.linspace(0, t_max, 500)
    y_ana = analytical_solution_test(t_ana, y0)
    
    print(f"Résumé analytique :")
    print(f"  Condition initiale  : y(0) = {y_ana[0]:.4f}")
    print(f"  Valeur finale       : y({t_max}) = {y_ana[-1]:.4f}")
    print(f"  Point d'équilibre   : y(∞) = 20")
    
    # Analyse des erreurs
    print(f"\n--- Comparaison des erreurs ---")
    y_ana_euler = analytical_solution_test(t_euler, y0)
    y_ana_rk45 = analytical_solution_test(t_rk45, y0)
    
    erreur_euler = np.abs(y_euler - y_ana_euler)
    erreur_rk45 = np.abs(y_rk45 - y_ana_rk45)
    
    print(f"Erreur Euler (finale)  : {erreur_euler[-1]:.6f}")
    print(f"Erreur RK45 (finale)   : {erreur_rk45[-1]:.6f}")
    print(f"Erreur Euler (moy)     : {np.mean(erreur_euler):.6f}")
    print(f"Erreur RK45 (moy)      : {np.mean(erreur_rk45):.6f}")
    
    # Graphique de comparaison
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    
    # Subplot 1 : Comparaison des solutions
    ax1 = axes[0]
    ax1.plot(t_ana, y_ana, 'k-', linewidth=3, label='Analytique')
    ax1.plot(t_euler, y_euler, 'r--', linewidth=2, alpha=0.7, label='Euler')
    ax1.plot(t_rk45, y_rk45, 'b:', linewidth=2.5, alpha=0.7, label='RK45')
    ax1.scatter([0], [y0], color='green', s=100, zorder=5, label=f'CI: y(0)={y0}')
    ax1.axhline(y=20, color='gray', linestyle=':', alpha=0.5, label='Équilibre (y=20)')
    
    ax1.set_xlabel("Temps", fontsize=12)
    ax1.set_ylabel("y", fontsize=12)
    ax1.set_title("Comparaison des trois méthodes", fontsize=13, fontweight='bold')
    ax1.legend(fontsize=10)
    ax1.grid(True, alpha=0.3)
    
    # Subplot 2 : Erreurs d'approximation
    ax2 = axes[1]
    ax2.semilogy(t_euler, erreur_euler, 'r-', linewidth=2, label='Erreur Euler')
    ax2.semilogy(t_rk45, erreur_rk45, 'b-', linewidth=2, label='Erreur RK45')
    
    ax2.set_xlabel("Temps", fontsize=12)
    ax2.set_ylabel("Erreur absolue (log)", fontsize=12)
    ax2.set_title("Erreurs d'approximation", fontsize=13, fontweight='bold')
    ax2.legend(fontsize=10)
    ax2.grid(True, alpha=0.3, which='both')
    
    plt.tight_layout()
    plt.show()
    
    # Graphique seul pour chaque méthode
    print(f"\n--- Affichage des graphiques ---")
    systeme_euler.plot(title="Méthode d'Euler : dy/dt = -0.1y + 2")
    systeme_rk45.plot(title="Méthode RK45 : dy/dt = -0.1y + 2")
    
    print("\n✓ Tous les graphiques ont été affichés avec succès !")


if __name__ == "__main__":
    main()