import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import numpy as np



def save_gif(city, history, filename, title="Search Process"):
    if not history:
        print(f"Нет истории для {title}. Пропуск.")
        return
        
    fig, ax = plt.subplots(figsize=(7, 7))
    
    img = np.zeros((city.size, city.size, 3))
    img[city.grid == np.inf] = [0.1, 0.1, 0.4] 
    img[city.grid == 1.0] = [0.8, 0.8, 0.8]    
    img[city.grid == 3.0] = [0.6, 0.4, 0.2]    
    img[city.houses == 1] = [0.5, 0.5, 0.5]    
    img[city.houses == 2] = [0.05, 0.05, 0.2]  
    
    ax.imshow(img, origin='upper')
    ax.scatter(city.start[1], city.start[0], c='lime', s=150, marker='s', edgecolors='black', zorder=15)
    ax.scatter(city.goal[1], city.goal[0], c='red', s=150, marker='s', edgecolors='black', zorder=15)
    for mx, my in city.mandatory:
        ax.scatter(my, mx, c='gold', s=250, marker='*', edgecolors='black', zorder=15)
        
    ax.set_title(title)
    ax.set_xticks([])
    ax.set_yticks([])
    


    
    max_lines = max((len(f["lines"]) for f in history if "lines" in f), default=15)
    lines = [ax.plot([], [], zorder=10)[0] for _ in range(max_lines)]
    
    wave_scatter = ax.scatter([], [], c='cyan', s=5, alpha=0.5, zorder=8)
    wave_scatter.set_offsets(np.empty((0, 2))) 
    
    
    
    def update(frame_data):
        for line in lines:
            line.set_data([], [])
            
        if "wave" in frame_data and frame_data["wave"]:
            wave_scatter.set_offsets([[p[1], p[0]] for p in frame_data["wave"]])
        else:
            wave_scatter.set_offsets(np.empty((0, 2)))



        if "lines" in frame_data:
            for i, line_data in enumerate(frame_data["lines"]):
                if i < len(lines):
                    pts = line_data["pts"]
                    if pts:
                        lines[i].set_data([p[1] for p in pts], [p[0] for p in pts])
                        lines[i].set_color(line_data["color"])
                        lines[i].set_alpha(line_data["alpha"])
                        lines[i].set_linewidth(line_data["lw"])
        return lines + [wave_scatter]


    
        
    ani = animation.FuncAnimation(fig, update, frames=history, interval=60, blit=True)
    ani.save(filename, writer='pillow', fps=15)
    plt.close(fig)
    print(f"Сохранено: {filename}")