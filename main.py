import matplotlib.pyplot as plt
import numpy as np
from src.city import City



def draw_city(city):



    fig, ax = plt.subplots(figsize=(7, 7))
    img = np.zeros((city.size, city.size, 3))


    
    img[city.grid == np.inf] = [0.1, 0.1, 0.4] 
    img[city.grid == 1.0] = [0.8, 0.8, 0.8]    
    img[city.grid == 3.0] = [0.6, 0.4, 0.2]    


    
    img[city.houses == 1] = [0.5, 0.5, 0.5]   
    img[city.houses == 2] = [0.05, 0.05, 0.2]  


    
    ax.imshow(img, origin='upper')

    
    ax.scatter(city.start[1], city.start[0], c='lime', s=150, marker='s', edgecolors='black', zorder=5)
    ax.scatter(city.goal[1], city.goal[0], c='red', s=150, marker='s', edgecolors='black', zorder=5)
    for mx, my in city.mandatory:
        ax.scatter(my, mx, c='gold', s=250, marker='*', edgecolors='black', zorder=6)


        
    plt.title("Город")
    plt.show()


if __name__ == "__main__":
    city = City(size=150, seed=512, mandatory_count=3, forbidden_count=5)
    draw_city(city)