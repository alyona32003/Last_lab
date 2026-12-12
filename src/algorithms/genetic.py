import numpy as np
import random
import heapq
from src.utils import calculate_path_cost



def get_shortest_path_local(city, start, end):
  
  
  
    pq = [(0.0, start, [start])]
  
  
    visited = set()
   
   
   
   
    while pq:
      
      
      
        cost, (x, y), path = heapq.heappop(pq)
      
        if (x, y) == end: return path
        
        if (x, y) in visited: continue
        visited.add((x, y))
       
       
        for dx, dy in [(0,1), (1,0), (0,-1), (-1,0)]:
            nx, ny = x + dx, y + dy
           
           
            if city.is_valid(nx, ny) and (nx, ny) not in visited:
                step_cost = (city.grid[x, y] + city.grid[nx, ny]) / 2.0
                heapq.heappush(pq, (cost + step_cost, (nx, ny), path + [(nx, ny)]))
  
  
    return None




def run_genetic(city, pop_size=50, generations=70):
   
   
   
    points_to_visit = city.mandatory
    num_points = len(points_to_visit)
    
   
   
    def create_individual():
        ind = list(range(num_points))
        random.shuffle(ind)
        return ind
        
  
  
    def get_path(ind):
      
      
        full_path = [city.start]
        current = city.start
       
       
       
        for idx in ind:
          
          
            target = points_to_visit[idx]
            segment = get_shortest_path_local(city, current, target)
           
           
            if segment is None: return None
            full_path.extend(segment[1:])
            current = target
       
       
        segment = get_shortest_path_local(city, current, city.goal)
       
       
       
        if segment is None: return None
        full_path.extend(segment[1:])
        
        
        return full_path

  
  
  
    def fitness(ind):
        path = get_path(ind)
       
       
       
        if path is None: return float('inf')
        
        return calculate_path_cost(city, path)
        
   
   
    population = [create_individual() for _ in range(pop_size)]
    
    
    num_saved = max(1, int(generations * 0.25))
    save_indices = set(random.sample(range(generations), num_saved))
    saved_paths = []
    
    
    
    for gen in range(generations):
        scored = [(fitness(ind), ind) for ind in population]
        scored.sort(key=lambda x: x[0])
        
        best_ind = scored[0][1]
        best_path = get_path(best_ind)
        
        if gen in save_indices and best_path:
            saved_paths.append(best_path)
            
        new_pop = [scored[0][1], scored[1][1]]
        while len(new_pop) < pop_size:
            p1 = random.choice(scored[:10])[1]
            p2 = random.choice(scored[:10])[1]
            cut1, cut2 = sorted(random.sample(range(num_points), 2)) if num_points > 1 else (0, 1)
            child = [-1] * num_points
            if num_points > 1:
                child[cut1:cut2] = p1[cut1:cut2]
            else:
                child = p1.copy()
            ptr = 0
            for gene in p2:
                if gene not in child:
                    while ptr < num_points and child[ptr] != -1:
                        ptr += 1
                    if ptr < num_points: child[ptr] = gene
            if num_points > 1 and random.random() < 0.2:
                m1, m2 = random.sample(range(num_points), 2)
                child[m1], child[m2] = child[m2], child[m1]
            new_pop.append(child)
        population = new_pop

    
    scored = [(fitness(ind), ind) for ind in population]
    scored.sort(key=lambda x: x[0])
    final_path = get_path(scored[0][1])
    saved_paths.append(final_path)
    
    return final_path, scored[0][0], saved_paths    