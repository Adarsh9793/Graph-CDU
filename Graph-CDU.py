# Cycle Detection in Undirected Graph using BFS

from queue import Queue


adjMatrix = [[0, 1, 1, 0],[1, 0, 1, 1],[1,1,0,0],[0,1,0,0]]

def cycleDetect(adjMatrix):
    src = 1
    nodes = Queue()
    vis = dict()
    nodes.put(src)
    vis[src] = -1

    parent = dict()
    parent[src] = -1

    while nodes.empty() == False:
        currNode = nodes.get()

        for i in range(len(adjMatrix)):
            if adjMatrix[currNode-1][i] == 1:
                if vis.get(i+1) != 1 and parent.get(currNode) != i+1:
                    return True
                
                if vis.get(i+1) != 1:
                    nodes.put(i+1)
                    vis[i+1] = 1
                    parent[i+1] = currNode

    return False
print(cycleDetect(adjMatrix))