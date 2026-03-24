import numpy as np
# --------- Graph okuma fonksiyonu ----------
def read_graph(filename):
    with open(filename, 'r') as f:
        L = f.readlines()

    N = len(L)
    G = np.zeros((N, N), dtype=int)

    for i in range(N):
        s = L[i].strip().split(',')
        for j in range(len(s)):
            G[i][j] = int(s[j])

    return G, N


# --------- DFS fonksiyonu ----------
def dfs(node, G, N, V, Fin):
    global T

    T += 1
    V[node] = T

    for j in range(N):
        if G[node][j] == 1 and V[j] == 0:
            dfs(j, G, N, V, Fin)

    T += 1
    Fin[node] = T


# --------- Program başlangıcı ----------
G, N = read_graph("G.txt")

T = 0
V = [0] * N
Fin = [0] * N

# F düğümünden başla (index 5)
dfs(5, G, N, V, Fin)

Label = [chr(65+i) for i in range(N)]

print(f"{'Düğüm':<6} | {'Visit':<6} | {'Finish':<6}")
print("-" * 25)

for i in range(N):
    print(f"{Label[i]:<6} | {V[i]:<6} | {Fin[i]:<6}")
def dfs(node,V,F,G,n,T):
    if V[node]==0:
        T=T+1
        V[node]=T
        for j in range (n):
            if G[node,j]==1:
                T=dfs(j,V,F,G,n,T)
        T=T+1
        F[node]=T
    return T

def read_graph(FN):
    F=open(FN,'r')
    L=F.readlines()
    F.close()
    G=np.zeros([len(L),len(L)])
    for i in range (len(L)):
        s=L[i].replace('\n','').split(',')
        for j in range (len(s)):
            G[i,j]=int(s[j])
    return G