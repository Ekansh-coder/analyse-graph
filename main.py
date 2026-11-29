#inputting the graph
def inputgraph():
    gtype = input("Is the graph directed? (y/n)").strip().lower()
    directed = gtype in ("yes","y")

    n = int(input("Enter the number of nodes: ").strip())
    adj = [[] for _ in range(n)]
    print("\nEnter the graph weights: node1 node2 weight (weights are 1 by default)")
    print("Type 'done' when finished.\n")

    while True:
        line = input().strip()
        if line.lower() == "done":
            break
        if not line:
            continue
        parts = line.split()
        if len(parts) < 2 or len(parts) > 3:
            print("Invalid")
            continue
        u = int(parts[0])
        v = int(parts[1])
        w = int(parts[2]) if len(parts) == 3 else 1

        if not (0 <= u < n and 0 <= v < n):
            print("Nodes have to be bw 0 and n-1!")
            continue
        adj[u].append((v,w))
        if not directed:
            adj[v].append((u,w))
    return directed, n, adj

def checkcycle(directed, n, adj):
    if not directed:
        visited = [False] * n

        def dfsundirected(u, parent):
            visited[u] = True
            for v, _ in adj[u]:
                if not visited[v]:
                    if (dfsundirected(v, u)):
                        return True
                elif v != parent:
                    return True
            return False

        for i in range(n):
            if not visited[i]:
                if dfsundirected(i, -1):
                    return True
        return False
    else:
        #0 = unvisited 1 = visiting 2 = completely visited
        state = [0] * n
        def dfsdirected(u):
            state[u] = 1
            for v, _ in adj[u]:
                if state[v] == 1:
                    return True
                if state[v] == 0:
                    if dfsdirected(v):
                        return True
            state[u] = 2
            return False
        for i in range(n):
            if state[i] == 0:
                if dfsdirected(i):
                    return True
        return False

def countcomponents(directed, n, adj):
    if directed:
        graph = [[] for _ in range(n)]
        for u in range(n):
            for v, _ in adj[u]:
                graph[u].append(v)
                graph[v].append(u)
    else:
        graph = [[v for v, _ in adj[u]] for u in range(n)]

    visited = [False] * n
    components = 0

    def dfs(u):
        visited[u] = True
        for v in graph[u]:
            if not visited[v]:
                dfs(v)

    for i in range(n):
        if not visited[i]:
            components+=1
            dfs(i)

    return components



def main():
    print("GRAPH ANALYSER\n")
    directed, n, adj = inputgraph()

    components = countcomponents(directed, n, adj)
    hascycle = checkcycle(directed, n, adj)

    print("ABOUT THE GRAPH:")
    if directed:
        print("Weakly Connected Components:", components)
    else:
        print("Connected Components:", components)
    print("Cycle:", "Yes" if hascycle else "No")
main()
