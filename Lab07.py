# TASK 1: Depth Limited Search and Iterative Deepening Search

# Graph class represents a directed tree using adjacency list

class Graph:

    def __init__(self, V):
        self.V = V
        self.adj = {}

    # Add an edge to the graph
    def addEdge(self, v, w):
        if v not in self.adj:
            self.adj[v] = []
        self.adj[v].append(w)

    # Recursive Depth Limited Search helper function
    def DLSUtil(self, node, goal, limit, path):
        print(node, end=" ")
        path.append(node)

        if node == goal:
            return True

        if limit <= 0:
            path.pop()
            return False

        for child in self.adj.get(node, []):
            if self.DLSUtil(child, goal, limit - 1, path):
                return True

        path.pop()
        return False

    # Depth Limited Search
    def DLS(self, start, goal, limit):
        path = []

        print("Depth Limited Search:")
        found = self.DLSUtil(start, goal, limit, path)
        print()

        if found:
            print("Goal found!")
            print("Path:", " -> ".join(path))
        else:
            print("Goal not found within depth limit", limit)

        return found

    # Iterative Deepening Search
    def IDS(self, start, goal):
        print("\nIterative Deepening Search:")

        for depth in range(self.V):
            path = []

            print("Depth Limit", depth, ":")
            found = self.DLSUtil(start, goal, depth, path)
            print()

            if found:
                print("Goal found!")
                print("Path:", " -> ".join(path))
                return True

        print("Goal not found!")
        return False


# Create graph according to Task 1 diagram
g = Graph(13)

g.addEdge('A', 'B')
g.addEdge('A', 'F')
g.addEdge('A', 'D')
g.addEdge('A', 'E')

g.addEdge('B', 'K')
g.addEdge('B', 'J')

g.addEdge('K', 'N')
g.addEdge('K', 'M')

g.addEdge('D', 'G')

g.addEdge('E', 'C')
g.addEdge('E', 'H')
g.addEdge('E', 'I')

g.addEdge('I', 'L')


# Run Depth Limited Search
g.DLS('A', 'G', 2)

# Run Iterative Deepening Search
g.IDS('A', 'G')


#  -------------------Comparison--------------------------

# Depth Limited Search searches the tree only up to a fixed depth.
# In this tree, the goal node G is at depth 2, so a depth limit of
# 2 is enough to find it. DLS follows the left-to-right order and 
# reaches G through A -> D -> G.

# Iterative Deepening Search runs depth-limited search repeatedly, 
# starting at depth 0 and increasing the limit by 1 each time. It 
# checks depth 0, then depth 1, and finally depth 2, where it finds 
# G. It repeats some node visits, but it does not need the goal 
# depth to be known in advance.

# 4. Conclusion

# Both searches find the same path: A -> D -> G. DLS is more efficient
# in this example because the correct depth limit (2) is already known,
# so it finds the goal without repeating earlier levels. IDS is more 
# useful when the goal depth is not known because it gradually increases
# the search depth and is complete for this finite branching tree.