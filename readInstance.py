def ReadInstance(dir, n_max=None):
    with open(dir) as f:
        tokens = f.read().split()   # separa por espaços, tabs e quebras de linha

    n = int(tokens[0])
    values = list(map(float, tokens[1:]))

    # primeiros n*n valores = w, próximos n*n = d
    w = [[values[i*n + j] for j in range(n)] for i in range(n)]
    d = [[values[n*n + i*n + j] for j in range(n)] for i in range(n)]

    if n_max is not None and n_max < n:
        n = n_max
        w = [linha[:n] for linha in w[:n]]
        d = [linha[:n] for linha in d[:n]]

    return n, w, d