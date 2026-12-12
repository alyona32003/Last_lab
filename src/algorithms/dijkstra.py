import heapq
import numpy as np



def run_dijkstra(city):



    start, goal = city.start, city.goal
    mandatory = city.mandatory
    num_mandatory = len(mandatory)
    mand_dict = {pos: i for i, pos in enumerate(mandatory)}
    
    start_mask = 0




    if start in mand_dict:
        start_mask |= (1 << mand_dict[start])
        




    start_state = (start[0], start[1], start_mask)
    pq = [(0.0, start_state)]
    distances = {start_state: 0.0}
    parents = {start_state: None}


    target_mask = (1 << num_mandatory) - 1
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    final_state = None


    visited_nodes = set()
    history = []



    while pq:
        current_cost, (x, y, mask) = heapq.heappop(pq)



        if current_cost > distances.get((x, y, mask), float('inf')):
            continue
            


        visited_nodes.add((x, y))
        
        if len(visited_nodes) % 150 == 0:
            history.append({"wave": list(visited_nodes), "lines": []})
            
        
        
        
        if (x, y) == goal and mask == target_mask:
            final_state = (x, y, mask)
        
            break
            
        
        
        
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
        
            if not city.is_valid(nx, ny):
        
                continue
                
        
            step_cost = (city.grid[x, y] + city.grid[nx, ny]) / 2.0
        
            new_cost = current_cost + step_cost
            
        
        
            new_mask = mask
        
        
        
            if (nx, ny) in mand_dict:
                new_mask |= (1 << mand_dict[(nx, ny)])
                
        
            new_state = (nx, ny, new_mask)
            
        
        
            if new_cost < distances.get(new_state, float('inf')):
        
                distances[new_state] = new_cost
        
                parents[new_state] = (x, y, mask)
        
                heapq.heappush(pq, (new_cost, new_state))
                
    
    
    
    if final_state is None:
    
        return None, float('inf'), []
        
    
    
    path = []
    
    curr = final_state
    
    
    
    
    while curr is not None:
    
    
        path.append((curr[0], curr[1]))
        curr = parents[curr]
    
    
    path.reverse()
    
    
    step_size = max(1, len(path) // 10)
    
    
    
    for i in range(1, len(path) + 1, step_size):
    
        history.append({"wave": list(visited_nodes), "lines": [{"pts": path[:i], "color": "red", "alpha": 1.0, "lw": 2.5}]})
    
    
    
    
    history.append({"wave": list(visited_nodes), "lines": [{"pts": path, "color": "red", "alpha": 1.0, "lw": 2.5}]})
    
    
    
    for _ in range(15):
        history.append(history[-1])
    
    
    
    
    
    return path, distances[final_state], history