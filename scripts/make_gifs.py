import sys
import os
import matplotlib.cm as cm
import numpy as np



sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))



from src.city import City
from src.algorithms.dijkstra import run_dijkstra
from src.algorithms.gradient import run_gradient
from src.algorithms.genetic import run_genetic
from src.visualizer import save_gif

def build_ga_history(paths_list):




    history = []
    final_path = paths_list[-1]
    swarm_paths = paths_list[:-1] 
    

    colors = cm.rainbow(np.linspace(0, 1, len(swarm_paths))) if swarm_paths else []
    


    max_swarm_len = max((len(p) for p in swarm_paths), default=0)
    steps = max(1, max_swarm_len // 40) # Рисуем за ~40 кадров


    
    for i in range(1, max_swarm_len + 1, steps):


        lines = []


        for idx, path in enumerate(swarm_paths):


    
            pts = path[:i] if i <= len(path) else path
            lines.append({"pts": pts, "color": colors[idx], "alpha": 0.68, "lw": 1.5})



        history.append({"lines": lines})
        



    for _ in range(15):
        history.append(history[-1])
        



    for i in range(1, len(final_path) + 1):


        lines = []



        for idx, path in enumerate(swarm_paths):
            lines.append({"pts": path, "color": colors[idx], "alpha": 0.4, "lw": 1.0})



        
        lines.append({"pts": final_path[:i], "color": "#FF0000", "alpha": 1.0, "lw": 3.5})
        history.append({"lines": lines})
        

  
    for _ in range(20):
        history.append(history[-1])

    return history



if __name__ == "__main__":

    city = City(size=70, seed=42, mandatory_count=30) 



    
    if not os.path.exists("output_gifs"):
        os.makedirs("output_gifs")


        
    
    p_dij, c_dij, h_dij = run_dijkstra(city)
    save_gif(city, h_dij, "output_gifs/dijkstra.gif", "Dijkstra (Wave + Path)")

    
   
    p_grad, c_grad, h_grad = run_gradient(city)
    grad_history = [{"lines": [{"pts": path, "color": "cyan", "alpha": 1.0, "lw": 2.5}]} for path in h_grad]
    save_gif(city, grad_history, "output_gifs/gradient.gif", "Gradient Descent (BFS Field)")
    
 
    p_ga, c_ga, h_ga_list = run_genetic(city, pop_size=50, generations=70)
    ga_history = build_ga_history(h_ga_list)
    save_gif(city, ga_history, "output_gifs/genetic.gif", "Genetic Algorithm")