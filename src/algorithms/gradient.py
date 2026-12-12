import numpy as np
from collections import deque
from src.utils import calculate_path_cost



def run_gradient(city, max_steps=1000):
    current = city.start
    targets = city.mandatory + [city.goal]
    
    full_path = [current]
    history = [list(full_path)]

    
    for target in targets:
        
        dist_field = {target: 0}
        queue = deque([target])
        
        while queue:
            cx, cy = queue.popleft()
            for dx, dy in [(0,1), (1,0), (0,-1), (-1,0)]:
                nx, ny = cx + dx, cy + dy
                if city.is_valid(nx, ny) and (nx, ny) not in dist_field:
                    dist_field[(nx, ny)] = dist_field[(cx, cy)] + 1
                    queue.append((nx, ny))
                    
        if current not in dist_field:
            break 
            
        
        while current != target:
            cx, cy = current
            best_next = current
            min_dist = dist_field.get((cx, cy), float('inf'))
            
            
            for dx, dy in [(0,1), (1,0), (0,-1), (-1,0)]:
                nx, ny = cx + dx, cy + dy
                if city.is_valid(nx, ny):
                    d = dist_field.get((nx, ny), float('inf'))
                    if d < min_dist:
                        min_dist = d
                        best_next = (nx, ny)
                        
            if best_next == current:
                break 
                
            current = best_next
            full_path.append(current)
            history.append(list(full_path))
            
    return full_path, calculate_path_cost(city, full_path), history