import sys


class UnionFind:

    def __init__(self, size):
        self.parent = list(range(size))
        self.rank = [0] * size

    def find(self, x):
    # Find the root of the component containing x
    # Path compression makes future find operations faster
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])

        return self.parent[x]


    def union(self, x, y):
        # Find the roots of the components containing x and y
        root_x = self.find(x)
        root_y = self.find(y)

        # If both sites have the same root, they are already connected
        # Adding this trail would create a cycle
        if root_x == root_y:
            return False

        # Union by rank: attach the shorter tree under the taller tree
        if self.rank[root_x] < self.rank[root_y]:
            self.parent[root_x] = root_y

        elif self.rank[root_x] > self.rank[root_y]:
            self.parent[root_y] = root_x

        else:
            # If ranks are equal, choose one root and increase its rank
            self.parent[root_y] = root_x
            self.rank[root_x] += 1

        return True


def main():
    # Read the whole input at once and split it into lines
    lines = sys.stdin.read().splitlines()

    # The first line lists the site names
    sites = lines[0].split()

    # Assign each site a unique integer index
    site_index = {}
    for i in range(len(sites)):
        site_index[sites[i]] = i

    # Initialize the Union-Find data structure
    uf = UnionFind(len(sites))

    # Read all trails and store them as tuples:
    # (first site, second site, cost)
    trails = []

    for line in lines[1:]:
        parts = line.split()

        # Skip blank lines
        if not parts:
            continue

        site1, site2, cost = parts
        trails.append((site1, site2, int(cost)))


    trails.sort(key=lambda trail: trail[2])

    # Store accepted trails and calculate their total cost
    accepted_trails = []
    total_cost = 0

    # A tree connecting n sites has exactly n - 1 trails
    target = len(sites) - 1

    # Kruskal's algorithm: examine trails from lowest to highest cost
    for site1, site2, cost in trails:

        # Convert site names into their integer indices
        x = site_index[site1]
        y = site_index[site2]

        # Accept the trail only if it connects different components
        if uf.union(x, y):
            accepted_trails.append((site1, site2, cost))
            total_cost += cost

        # Stop when all sites are connected
        if len(accepted_trails) == target:
            break

    if len(accepted_trails) != target:
        print("Cannot connect all sites")

    else:
        print("Trails to pave:")

        for site1, site2, cost in accepted_trails:
            print(site1, site2, cost)

        print("Total cost:", total_cost)

if __name__ == "__main__":
    main()



