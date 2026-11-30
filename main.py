from pulpSolver import *


if __name__ == "__main__":
    dir = "Instances/AP40.txt"

    # Base: p=3, r=2, alpha=0.5, gamma=2
    CrApHMPSolver(dir, 3, 2, gamma=2.0, alpha=0.5)

    # Efeito de r (alocação simples e múltipla)
    CrApHMPSolver(dir, 3, 1, gamma=2.0, alpha=0.5)
    CrApHMPSolver(dir, 3, 3, gamma=2.0, alpha=0.5)

    # Capacidade (frouxa e apertada)
    CrApHMPSolver(dir, 3, 2, gamma=3.0, alpha=0.5)
    CrApHMPSolver(dir, 3, 2, gamma=1.5, alpha=0.5)

    # Desconto entre hubs (forte e sem desconto)
    CrApHMPSolver(dir, 3, 2, gamma=2.0, alpha=0.2)
    CrApHMPSolver(dir, 3, 2, gamma=2.0, alpha=1.0)