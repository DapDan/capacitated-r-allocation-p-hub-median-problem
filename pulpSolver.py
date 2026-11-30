import pulp
from readInstance import *
import time

lam = 1
delta = 1

def CrApHMPSolver(dir, p, r, gamma=2.0, alpha=0.5, n_max=None):
    # p Quantidade de hubs
    # r Quantidade de hubs que terá o caminho
    # gamma Define a capacidade de fluxo
    # alpha Desconto do caminho
    # n_max Quantidade maxima de vertice
    
    # Calculo do custo
    def C(i, j, k, l):
        return lam * d[i][k] + alpha * d[k][l] + delta * d[l][j]
    
    t_inicio = time.perf_counter()

    # p Quantidade de hubs
    # r Quantidade de hubs que terá o caminho

    n, w, d = ReadInstance(dir, n_max=n_max)

    N = range(n)

    W = sum(w[i][j] for i in range(n) for j in range(n))
    B = [gamma * W / p] * n # Capacidade de fluxo que pode entrar no hub

    # Só pares com fluxo positivo
    pairs = [(i, j) for i in N for j in N if w[i][j] > 0]

    prob = pulp.LpProblem("CrApHMP", pulp.LpMinimize)

    # z[i][k] variavel binaria: diz se o i esta alocado para o hub k
    z = pulp.LpVariable.dicts("z", (N, N), cat=pulp.LpBinary)

    # x[i][j][k][l] variavel continua: fração do fluxo i→j que passa pelos hubs k e l
    x = {i: {} for i in N}
    for (i, j) in pairs:
        x[i][j] = pulp.LpVariable.dicts(f"x_{i}_{j}", (N, N), lowBound=0, upBound=1,
                                        cat=pulp.LpContinuous)


    # === FUNCAO OBJETIVO ===
    prob += pulp.lpSum(
        w[i][j] * C(i, j, k, l) * x[i][j][k][l]
        for (i, j) in pairs
            for k in range(n)
                for l in range(n)
    )
                    
                    
    # === RESTRICAO 1 ===
    # Quantidade total de nos hubs igual a p
    prob += pulp.lpSum(z[k][k] for k in range (n)) == p

    # === RESTRICAO 2 ===
    # O no i so pode ser alocado a um no que é hub
    for i in range (n):
        for k in range(n):
            prob += z[i][k] <= z[k][k]
            
    # === RESTRICAO 3 ===
    # Cada no so pode ser alocado a no maximo r hubs
    for i in range (n):
        prob += pulp.lpSum(z[i][k] for k in range (n)) <= r
        
    # === RESTRICAO 4 ===
    # Todo fluxo que vai de i pra j deve passar por nos hubs
    for (i, j) in pairs:
        prob += pulp.lpSum(x[i][j][k][l] for k in range(n) for l in range(n)) == 1
            
    # === RESTRICAO 5 ===
    # So pode ter fluxo que sai de i para um hub k que i esteja alocado
    for (i, j) in pairs:
        for k in range(n):
            prob += pulp.lpSum(x[i][j][k][l] for l in range(n)) <= z[i][k]
                
    # === RESTRICAO 6 ===
    # So pode ter fluxo que entra em j de um hub l que j esteja alocado
    for (i, j) in pairs:
        for l in range(n):
            prob += pulp.lpSum(x[i][j][k][l] for k in range(n)) <= z[j][l]
                
    # === RESTRICAO 7 ===
    # O fluxo que entra no hub k precisa ser menor ou igual a B[k]
    cap = [[] for _ in range(n)]
    for (i, j) in pairs:
        for k in range(n):
            for l in range(n):
                v = w[i][j] * x[i][j][k][l]
                cap[k].append(v)
                if l != k:
                    cap[l].append(v)
    for k in range(n):
        prob += pulp.lpSum(cap[k]) <= B[k] * z[k][k]
        
    # Resolvendo o problema
    t_modelo = time.perf_counter()
    solver = pulp.HiGHS(msg=False, threads=12, gapRel=0.02)
    prob.solve(solver)
    t_fim = time.perf_counter()

    if z[0][0].value() is not None:

        print("\n=== PARAMETROS ===")
        print(f"Instancia: {dir} (n={n}, pares com fluxo={len(pairs)})")
        print(f"p={p} | r={r} | alpha={alpha} | gamma={gamma} | lam={lam} | delta={delta}")
        print(f"Capacidade por hub B={B[0]:.2f}")
        print("Solver: HiGHS | threads=12")

        print("\n=== TEMPO ===")
        print(f"Leitura + montagem do modelo: {t_modelo - t_inicio:.2f}s")
        print(f"Solver:                       {t_fim - t_modelo:.2f}s")
        print(f"Total:                        {t_fim - t_inicio:.2f}s")

        print("\n=== RESULTADO ===")
        print("Status:", pulp.LpStatus[prob.status])
        custo = pulp.value(prob.objective)
        try:
            lb = prob.solverModel.getInfo().mip_dual_bound
            gap = 100 * (custo - lb) / abs(custo) if custo else 0.0
            print(f"Custo total: {custo:.4f} | Limite inferior: {lb:.4f} | Gap: {gap:.4f}%")
        except Exception:
            print(f"Custo total: {custo:.4f}")

        hubs = [k for k in N if z[k][k].value() > 0.5]
        print("Hubs:", hubs)
    else:
        print("Sem solucao encontrada.")