import numpy as np



def get_step_cost(city, p1, p2):
    return (city.grid[p1[0], p1[1]] + city.grid[p2[0], p2[1]]) / 2.0




def calculate_path_cost(city, path):
    if not path or len(path) < 2:
        return 100000.0 



    total_cost = 0.0
    visited_mandatory = set()
    wall_penalty = 0.0


    
    for i in range(len(path) - 1):
        p1, p2 = path[i], path[i+1]
        
        if not city.is_valid(p2[0], p2[1]):
            wall_penalty += 1000.0
            continue



            
        total_cost += get_step_cost(city, p1, p2)



        
        if p2 in city.mandatory:
            visited_mandatory.add(p2)
            


    
    if len(visited_mandatory) < len(city.mandatory):
        total_cost += 10000.0 * (len(city.mandatory) - len(visited_mandatory))




        
    return total_cost + wall_penalty






def interpolate_line(p1, p2):


    
    x1, y1 = p1
    x2, y2 = p2
    points = []
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)
    x, y = x1, y1
    sx = -1 if x1 > x2 else 1
    sy = -1 if y1 > y2 else 1
    
    
    
    
    if dx > dy:
        err = dx / 2.0
        
        
        
        while x != x2:


            points.append((x, y))
            err -= dy
            if err < 0:
                y += sy
                err += dx
            x += sx
  
  
  
    else:
        err = dy / 2.0
       
       
       
        while y != y2:
            points.append((x, y))
            err -= dx
            
            
            
            if err < 0:
                x += sx
                err += dy
            y += sy
    
    
    
    points.append((x, y))
    
    
    return points