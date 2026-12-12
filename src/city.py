import numpy as np
import random
from collections import deque

class City:
   
   
   
    def __init__(self, size=40, seed=None, mandatory_count=3, forbidden_count=5):
      
      
      
        self.size = size
       
       
        if seed is not None:
            np.random.seed(seed)
            random.seed(seed)
            
        
        attempts = 0
       
       
       
       
        while True:
           
           
            self.grid = np.full((size, size), np.inf)
            self.houses = np.zeros((size, size), dtype=int)
            self.forbidden_zones = set()
            
            self._generate_road_network()
            self._place_points(mandatory_count, forbidden_count)
            
            
            if self._check_connectivity():
                break
                
            attempts += 1
            
            
            if attempts > 50:
                print("Не удалось -- forbidden_count или ++ размер.")
                break
                
        self._fill_decor()

    def _generate_road_network(self):


        road_cells = set()
        
    
        start_cell = (self.size // 2, self.size // 2)
        road_cells.add(start_cell)
        
        target_area = int(self.size * self.size * 0.45)
        
        
        while len(road_cells) < target_area:


            
            base_x, base_y = random.choice(list(road_cells))
            
            
            dx, dy = random.choice([(0,1), (1,0), (0,-1), (-1,0)])
            length = random.randint(5, 15)
            
            for step in range(length):
                nx, ny = base_x + dx * step, base_y + dy * step
                
                
                w = random.choice([1, 2])
                for wx in range(w):
                    for wy in range(w):
                        if 0 <= nx+wx < self.size and 0 <= ny+wy < self.size:
                            road_cells.add((nx+wx, ny+wy))
                            
                
                if random.random() < 0.2:
                    dx, dy = random.choice([(0,1), (1,0), (0,-1), (-1,0)])
                    
        self.road_cells = list(road_cells)
        


        
        for rx, ry in self.road_cells:
            self.grid[rx, ry] = 1.0
            



        
        for rx, ry in self.road_cells:
            if random.random() < 0.25:
                self.grid[rx, ry] = 3.0



    def _place_points(self, mandatory_count, forbidden_count):


        total_needed = mandatory_count + forbidden_count + 2
        points = random.sample(self.road_cells, total_needed)
        
        self.start = points[0]
        self.goal = points[1]
        self.mandatory = points[2:2+mandatory_count]
        
        self.forbidden_zones = set(points[2+mandatory_count:])
        for fx, fy in self.forbidden_zones:
            self.grid[fx, fy] = np.inf



    def _check_connectivity(self):
        
        targets = set(self.mandatory + [self.goal])
        queue = deque([self.start])
        visited = set([self.start])


        
        while queue:
            x, y = queue.popleft()
            if (x, y) in targets:
                targets.remove((x, y))
                if not targets:
                    return True


                    
            for dx, dy in [(0,1), (1,0), (0,-1), (-1,0)]:
                nx, ny = x + dx, y + dy
                if 0 <= nx < self.size and 0 <= ny < self.size:
                    if self.grid[nx, ny] != np.inf and (nx, ny) not in visited:
                        visited.add((nx, ny))
                        queue.append((nx, ny))
        return False



    def _fill_decor(self):

        
        for i in range(self.size):
            for j in range(self.size):
                if self.grid[i, j] == np.inf:
                    if (i, j) in self.forbidden_zones:
                        self.houses[i, j] = 2 # Запретная зона
                    else:
                        self.houses[i, j] = 1 # Серый дом

   
   
   
   
    def is_valid(self, x, y):
        return 0 <= x < self.size and 0 <= y < self.size and self.grid[x, y] != np.inf