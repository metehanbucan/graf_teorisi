from graph import dfs
from graph import read_graph
Label=['A','B','C','D','E','F','G','H','I','J']
G=read_graph('G.txt')
n = len(G)
print(G)
V=[]
F=[]
for i in range(n):
    V.append(0)
    F.append(0)
T=0
dfs(0,V,F,G,n,T)
for i in range (n):
    print(Label[i],V[i],F[i])