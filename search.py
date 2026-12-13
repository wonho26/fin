"""First exact match. No substring slicing or built-in search."""
def naive(t, p):
    m = len(p)
    for i in range(len(t)-m+1):
        for j in range(m):
            if t[i+j] != p[j]:
                break
        else:
            return i
    return -1


def prefix(p):
    lps = [0]*len(p)
    i, j = 1, 0
    while i < len(p):
        if p[i] == p[j]:
            j += 1
            lps[i] = j
            i += 1
        elif j:
            j = lps[j-1]
        else:
            i += 1
    return lps


def kmp(t, p):
    if not p:
        return 0
    lps = prefix(p)
    i = j = 0
    while i < len(t):
        if t[i] == p[j]:
            i += 1
            j += 1
            if j == len(p):
                return i-j
        elif j:
            j = lps[j-1]
        else:
            i += 1
    return -1


def rabin_karp(t, p, base=256, mod=1_000_000_007, stats=None):
    n, m = len(t), len(p)
    if not m:
        return 0
    if m > n:
        return -1
    high = pow(base, m-1, mod)
    target = window = 0
    for j in range(m):
        target = (base*target + ord(p[j])) % mod
        window = (base*window + ord(t[j])) % mod
    for i in range(n-m+1):
        if target == window:
            if stats is not None:
                stats['hits'] += 1
            for j in range(m):
                if t[i+j] != p[j]:
                    if stats is not None:
                        stats['collisions'] += 1
                    break
            else:
                return i
        if i < n-m:
            window = ((window-ord(t[i])*high)*base + ord(t[i+m])) % mod
    return -1


METHODS = {'Naive':naive, 'KMP':kmp, 'RK':rabin_karp}
