#!/usr/bin/env python3
"""
Script pour lancer tous les exercices de manière interactive.
Permet de choisir les exercices à exécuter.

Usage:
    python run_all.py
"""

import sys
import importlib.util
from pathlib import Path
from typing import List


class ExerciceRunner:
    """Gestionnaire pour exécuter les exercices."""
    
    EXERCICES = {
        1: ("exercice1.py", "Croissance exponentielle"),
        2: ("exercice2.py", "Loi de refroidissement de Newton"),
        3: ("exercice3.py", "Simulation numérique (Méthode d'Euler)"),
        4: ("exercice4.py", "Système dynamique à deux variables"),
        5: ("exercice5.py", "Modèle épidémiologique SIR"),
        6: ("exercice6.py", "Application OOP - Classe SystemeDynamique"),
    }
    
    def __init__(self):
        """Initialise le runner."""
        self.project_dir = Path(__file__).parent
    
    def check_dependencies(self) -> bool:
        """Vérifie que toutes les dépendances sont installées."""
        print("🔍 Vérification des dépendances...")
        
        required_modules = ['numpy', 'matplotlib', 'scipy']
        missing = []
        
        for module in required_modules:
            try:
                __import__(module)
                print(f"  ✓ {module}")
            except ImportError:
                print(f"  ✗ {module} (manquant)")
                missing.append(module)
        
        if missing:
            print(f"\nModules manquants : {', '.join(missing)}")
            print("Installation : pip install -r requirements.txt")
            return False
        
        print("✓ Toutes les dépendances sont installées\n")
        return True
    
    def check_files(self) -> bool:
        """Vérifie que tous les fichiers sont présents."""
        print("Vérification des fichiers...")
        
        required_files = ['utils.py'] + [f for f, _ in self.EXERCICES.values()]
        missing = []
        
        for file in required_files:
            file_path = self.project_dir / file
            if file_path.exists():
                print(f"  ✓ {file}")
            else:
                print(f"  ✗ {file} (manquant)")
                missing.append(file)
        
        if missing:
            print(f"\nFichiers manquants : {', '.join(missing)}")
            return False
        
        print("✓ Tous les fichiers sont présents\n")
        return True
    
    def display_menu(self):
        """Affiche le menu des exercices."""
        print("=" * 70)
        print("SYSTÈMES DYNAMIQUES ET ÉQUATIONS DIFFÉRENTIELLES")
        print("=" * 70)
        print("\nSélectionnez les exercices à exécuter :\n")
        
        for num, (_, title) in self.EXERCICES.items():
            print(f"  {num}. {title}")
        
        print(f"  {len(self.EXERCICES) + 1}. Tous les exercices")
        print(f"  {len(self.EXERCICES) + 2}. Quitter")
        print("\n" + "-" * 70)
    
    def run_exercice(self, num: int) -> bool:
        """
        Exécute un exercice spécifique.
        
        Args:
            num: Numéro de l'exercice (1-6)
        
        Returns:
            True si succès, False sinon
        """
        if num not in self.EXERCICES:
            print(f"Exercice {num} inexistant\n")
            return False
        
        filename, title = self.EXERCICES[num]
        file_path = self.project_dir / filename
        
        print(f"\n{'=' * 70}")
        print(f"▶ Lancement : Exercice {num} - {title}")
        print(f"{'=' * 70}\n")
        
        try:
            # Charger le module
            spec = importlib.util.spec_from_file_location(f"exercice{num}", file_path)
            module = importlib.util.module_from_spec(spec)
            sys.modules[f"exercice{num}"] = module
            
            # Exécuter le module
            spec.loader.exec_module(module)
            
            # Appeler main()
            if hasattr(module, 'main'):
                module.main()
                print(f"\nExercice {num} complété avec succès\n")
                return True
            else:
                print(f"  Pas de fonction main() dans {filename}\n")
                return False
        
        except KeyboardInterrupt:
            print("\n Arrêt de l'exercice par l'utilisateur\n")
            return False
        
        except Exception as e:
            print(f"\n Erreur lors de l'exécution : {e}\n")
            import traceback
            traceback.print_exc()
            return False
    
    def get_user_choice(self) -> int:
        """
        Demande à l'utilisateur de choisir.
        
        Returns:
            Choix de l'utilisateur
        """
        while True:
            try:
                choice = input("Votre choix : ").strip()
                return int(choice)
            except ValueError:
                print(" Entrée invalide. Veuillez entrer un nombre.\n")
    
    def run_interactive(self):
        """Boucle interactive pour sélectionner et exécuter les exercices."""
        # Vérifications initiales
        if not self.check_dependencies():
            sys.exit(1)
        
        if not self.check_files():
            sys.exit(1)
        
        # Boucle principale
        while True:
            self.display_menu()
            choice = self.get_user_choice()
            
            num_exercices = len(self.EXERCICES)
            
            if choice == num_exercices + 1:
                # Tous les exercices
                print("\n Exécution de tous les exercices...\n")
                successes = 0
                
                for num in range(1, num_exercices + 1):
                    if self.run_exercice(num):
                        successes += 1
                    
                    input("\nAppuyez sur Entrée pour continuer...")
                
                print(f"\n Résumé : {successes}/{num_exercices} exercices réussis\n")
            
            elif choice == num_exercices + 2:
                # Quitter
                print("\n Au revoir !\n")
                break
            
            elif 1 <= choice <= num_exercices:
                # Exercice spécifique
                self.run_exercice(choice)
                input("\nAppuyez sur Entrée pour revenir au menu...")
            
            else:
                print(" Choix invalide. Veuillez réessayer.\n")
    
    def run_batch(self, exercices: List[int] = None):
        """
        Exécute les exercices en mode batch (sans interactivité).
        
        Args:
            exercices: Liste des numéros d'exercices à exécuter
                      Si None, exécute tous les exercices
        """
        if not self.check_dependencies():
            sys.exit(1)
        
        if not self.check_files():
            sys.exit(1)
        
        if exercices is None:
            exercices = list(self.EXERCICES.keys())
        
        successes = 0
        
        for num in exercices:
            if 1 <= num <= len(self.EXERCICES):
                if self.run_exercice(num):
                    successes += 1
            else:
                print(f"⚠️  Exercice {num} invalide (ignoré)\n")
        
        print(f"\n{'=' * 70}")
        print(f"Résumé : {successes}/{len(exercices)} exercices réussis")
        print(f"{'=' * 70}\n")


def main():
    """Fonction principale."""
    runner = ExerciceRunner()
    
    # Mode interactif par défaut
    if len(sys.argv) == 1:
        runner.run_interactive()
    
    # Mode batch : python run_all.py 1 2 3
    else:
        try:
            exercices = [int(arg) for arg in sys.argv[1:]]
            runner.run_batch(exercices)
        except ValueError:
            print("Usage : python run_all.py [numéro_exercice ...]")
            print("        python run_all.py          (mode interactif)")
            print("        python run_all.py 1 2 3    (exécute exercices 1, 2, 3)")
            sys.exit(1)


if __name__ == "__main__":
    main()