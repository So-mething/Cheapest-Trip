import heapq

def cheapest_trip(graph, start, end):
  distances = {start: 0}
  previous = {}

  priorityq = [(0, start)]

  while priorityq:
    current = heapq.heappop(priorityq)

    cost = current[0]
    node = current[1]

    if node == end:
      break

    if cost > distances.get(node, float('inf')): #uses float('inf') because algorithm wants cheapest, if there is no node then returns highest possible value
      continue

    for connection in graph.get(node, []):
      neighbor = connection[0]
      weight = connection[1]

      new_cost = cost + weight

      if new_cost < distances.get(neighbor, float('inf')):
        distances[neighbor] = new_cost
        previous[neighbor] = node

        heapq.heappush(priorityq, (new_cost, neighbor))

  if end not in distances:
    return None, float('inf')

  path = []
  current_node = end

  while current_node != start:
    path.append(current_node)
    current_node = previous[current_node]

  path.append(start)
  path.reverse()

  return path, distances[end]
    
graph = {
    'JFK': [('DFW', 150), ('DAL', 200), ('DEN', 350)],
    'DFW': [('LAX', 250), ('DAL', 80)],
    'MIA': [('JFK', 300), ('LAX', 400)],
    'DEN': [('MIA', 200), ('JFK', 350)],
    'DAL': [('LAX', 100)],
    'LAX': [('MIA', 400)],
}

start = input("Enter what airport you want to start from: (Examples: JFK, DFW, MIA, DEN, DAL, LAX): ")
end = input("Enter what airport you want to end at: (Examples: JFK, DFW, MIA, DEN, DAL, LAX): ")

path, price = cheapest_trip(graph, start, end)
print("Flight route:", path)
print("Total price: $", price)
