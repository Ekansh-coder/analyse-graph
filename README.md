# analyse-graph

## About It

A python program to analyse graphs! it tells you about the number of components, if there are cycles present, and the shortest path from one node to another! You need to provide it with the number of nodes, whether its directed or not and the edges.

It is made in python and does not use any external libraries.

## How It Works

1. It inputs the graph.
2. Checks for cycle using DFS, it uses two different logic for directed and undirected.
3. Counts the number of components using DFS and a visited array.
4. Computes all pairs shortest paths and detects negative cycles using the Floyd-Warshall algorithm.
5. Answers queries.

## How To Use

### Run from source(Requires python):

1. Have python
2. Clone the repository
```
git clone https://github.com/Ekansh-coder/analyse-graph.git
cd analyse-graph
```
3. Run the program!
```
python main.py
```

### Run the .exe file(Windows):

1. [Download the graph analyser](https://github.com/Ekansh-coder/analyse-graph/releases/tag/v1.0.0)

2. Run the .exe!