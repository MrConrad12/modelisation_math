"""
Module utilitaires pour les exercices de systèmes dynamiques.
Contient les fonctions et classes partagées.
"""

import numpy as np
import matplotlib.pyplot as plt
from typing import Callable, Tuple, List
from abc import ABC, abstractmethod


class SolverBase(ABC):
    """Classe abstraite pour les solveurs d'équations différentielles."""
    
    def __init__(self, f: Callable, y0: float | np.ndarray, 
                 t_max: float, h: float = 0.01):
        """
        Initialise le solveur.
        
        Args:
            f: Fonction différentielle dy/dt = f(t, y)
            y0: Condition initiale
            t_max: Temps maximum de simulation
            h: Pas de temps
        """
        self.f = f
        self.y0 = np.array(y0) if isinstance(y0, (list, tuple)) else y0
        self.t_max = t_max
        self.h = h
        self.t_values = []
        self.y_values = []
    
    @abstractmethod
    def solve(self) -> Tuple[np.ndarray, np.ndarray]:
        """Résout l'équation différentielle."""
        pass
    
    def get_results(self) -> Tuple[np.ndarray, np.ndarray]:
        """Retourne les résultats de la simulation."""
        return np.array(self.t_values), np.array(self.y_values)
    
    def plot(self, title: str = "Évolution du système", 
             xlabel: str = "Temps", ylabel: str = "y",
             labels: List[str] = None):
        """
        Affiche le graphique de l'évolution.
        
        Args:
            title: Titre du graphique
            xlabel: Label de l'axe x
            ylabel: Label de l'axe y
            labels: Labels pour les courbes (si système multidimensionnel)
        """
        t, y = self.get_results()
        
        plt.figure(figsize=(10, 6))
        
        if y.ndim == 1:
            plt.plot(t, y, 'b-', linewidth=2)
        else:
            for i in range(y.shape[1]):
                label = labels[i] if labels else f"y{i+1}"
                plt.plot(t, y[:, i], linewidth=2, label=label)
            plt.legend()
        
        plt.title(title, fontsize=14, fontweight='bold')
        plt.xlabel(xlabel, fontsize=12)
        plt.ylabel(ylabel, fontsize=12)
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.show()


class EulerSolver(SolverBase):
    """Implémente la méthode d'Euler pour les équations différentielles."""
    
    def solve(self) -> Tuple[np.ndarray, np.ndarray]:
        """
        Résout l'équation différentielle avec la méthode d'Euler.
        
        Returns:
            Tuple contenant les temps et les valeurs de y
        """
        t = 0
        # Convertir y0 en numpy array si ce n'est pas le cas
        if isinstance(self.y0, np.ndarray):
            y = self.y0.copy()
        else:
            y = float(self.y0)
        
        self.t_values = [t]
        self.y_values = [y.copy() if isinstance(y, np.ndarray) else y]
        
        while t < self.t_max:
            dy = self.f(t, y)
            y = y + self.h * dy
            t += self.h
            
            self.t_values.append(t)
            self.y_values.append(y.copy() if isinstance(y, np.ndarray) else y)
        
        return self.get_results()


def plot_comparison(t_analytical: np.ndarray, y_analytical: np.ndarray,
                   t_numerical: np.ndarray, y_numerical: np.ndarray,
                   title: str = "Comparaison analytique vs numérique",
                   xlabel: str = "Temps", ylabel: str = "y"):
    """
    Compare une solution analytique et une solution numérique.
    
    Args:
        t_analytical: Temps de la solution analytique
        y_analytical: Valeurs de la solution analytique
        t_numerical: Temps de la solution numérique
        y_numerical: Valeurs de la solution numérique
        title: Titre du graphique
        xlabel: Label de l'axe x
        ylabel: Label de l'axe y
    """
    plt.figure(figsize=(10, 6))
    plt.plot(t_analytical, y_analytical, 'r-', linewidth=2, label="Analytique")
    plt.plot(t_numerical, y_numerical, 'b--', linewidth=2, label="Numérique (Euler)")
    
    plt.title(title, fontsize=14, fontweight='bold')
    plt.xlabel(xlabel, fontsize=12)
    plt.ylabel(ylabel, fontsize=12)
    plt.legend(fontsize=11)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()