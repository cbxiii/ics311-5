import heapq

class Canoe:
    def __init__(self, capacity):
        self.capacity = capacity
        self.amount_held = 0

    def add_resources(self, amount):
        can_load = min(amount, self.capacity - self.amount_held)
        self.amount_held = self.amount_held + can_load
        return can_load
        
    def remove_resources(self, amount):
        self.amount_held = self.amount_held - amount

class Island:
    def __init__(self, name):
        self.name = name
        self.amount_held = 0

    def receive_resources(self, amount):
        self.amount_held = self.amount_held + amount

class Islands:
    def __init__(self, graph):
        self.graph = graph
        self.islands = {}
        for island_name in graph:
            self.islands[island_name] = Island(island_name)
    
    def dijkstra(self, source):
        distances = {island: float('inf') for island in self.graph}
        previous = {island: None for island in self.graph}
        visited = []
        distances[source] = 0
        queue = [(0, source)]

        while queue: 
            current_distance, current = heapq.heappop(queue)

            if current in visited:
                continue
            visited.append(current)
            print(f"Visited: {current}")

            for neighbor, weight in self.graph[current].items():
                distance = current_distance + weight
                if distance < distances[neighbor]:
                    distances[neighbor] = distance
                    previous[neighbor] = current
                    heapq.heappush(queue, (distance, neighbor))
                
        # build paths
        paths = {}
        for target in self.graph:
            path = []
            node = target
            while node:
                path.insert(0, node)
                node = previous[node]
            paths[target] = path
    
        return paths

def load_canoes(total_resources, canoe_capacity):
    canoes = []
    remaining = total_resources

    while remaining > 0:
        canoe = Canoe(canoe_capacity)
        loaded = canoe.add_resources(remaining)
        remaining = remaining - loaded
        canoes.append(canoe)
    
    return canoes

def distribute_resources(islands_obj, source, canoes):
    island_names = list(islands_obj.islands.keys())
    total_islands = len(island_names)
    resources_per_island = sum(c.amount_held for c in canoes) / total_islands

    paths = islands_obj.dijkstra(source)
    destinations = [name for name in island_names if name != source]

    source_island = islands_obj.islands[source]
    source_island.receive_resources(resources_per_island)

    for destination in destinations:
        amount_needed = resources_per_island
        while amount_needed > 0 and canoes:
            canoe = canoes[0]
            deliver_amount = min(canoe.amount_held, amount_needed)
            canoe.remove_resources(deliver_amount)
            current_island = islands_obj.islands[destination]
            current_island.receive_resources(deliver_amount)

            amount_needed = amount_needed - deliver_amount

            if canoe.amount_held == 0:
                canoes.pop(0)

    for island_name, island in islands_obj.islands.items():
        print(f"{island_name}: {island.amount_held}")
    


# example
graph = {
    'Niihau': {'Kauai': 4, 'Oahu': 2},
    'Kauai': {'Niihau': 4, 'Maui': 3},
    'Oahu': {'Niihau': 2, 'Maui': 5, 'Molokai': 1},
    'Maui': {'Oahu': 5, 'Kauai': 3, 'Molokai': 6},
    'Molokai': {'Oahu': 1, 'Maui': 6, 'BigIsland': 2},
    'BigIsland': {'Molokai': 2}
}

total_resources = 120
canoe_capacity = 25
canoes = load_canoes(total_resources, canoe_capacity)

islands_obj = Islands(graph)

distribute_resources(islands_obj, 'Niihau', canoes)
