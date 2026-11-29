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