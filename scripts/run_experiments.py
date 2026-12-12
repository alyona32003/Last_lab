import itertools
import time



def run_bruteforce(city):



    points = [city.start] + city.mandatory + [city.goal]
    n = len(points)
    

    
    dist_matrix = np.zeros((n, n))


    for i in range(n):


        for j in range(n):
            if i != j:


                path = get_shortest_path_local(city, points[i], points[j])
                dist_matrix[i][j] = sum(city.grid[x, y] for x, y in path) if path else 1e9



    best_cost = float('inf')


    
    for perm in itertools.permutations(range(1, n-1)):


        cost = dist_matrix[0][perm[0]]


        for i in range(len(perm)-1):

            cost += dist_matrix[perm[i]][perm[i+1]]
        
        
        cost += dist_matrix[perm[-1]][n-1]
        best_cost = min(best_cost, cost)


        
    return best_cost