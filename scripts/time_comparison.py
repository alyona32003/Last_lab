import sys
import os
import time
import multiprocessing as mp



sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))



from src.city import City
from src.algorithms.dijkstra import run_dijkstra
from src.algorithms.gradient import run_gradient
from src.algorithms.genetic import run_genetic




def run_algo(algo_name, size, seed, mandatory_count, q, timeout_sec=10):


    
    try:



        city = City(size=size, seed=seed, mandatory_count=mandatory_count)
        start_t = time.perf_counter()


        
        if algo_name == "Dijkstra":
            _, cost, _ = run_dijkstra(city)
        elif algo_name == "Gradient":
            _, cost, _ = run_gradient(city)
        elif algo_name == "GA":
            _, cost, _ = run_genetic(city, pop_size=50, generations=70)


            
        end_t = time.perf_counter()
        q.put((end_t - start_t, cost))


    except Exception as e:
        q.put((timeout_sec, f"ERROR: {e}"))




def measure(algo_name, stars, size=35, timeout_sec=10):


    q = mp.Queue()
    p = mp.Process(target=run_algo, args=(algo_name, size, 42, stars, q, timeout_sec))


    
    print(f"  Запуск {algo_name:<10} (звезд: {stars:>2})...", end=" ", flush=True)
    p.start()
    p.join(timeout_sec)


    
    if p.is_alive():



        p.terminate()
        p.join()
        print(f"TIMEOUT (>{timeout_sec} сек)")


        return timeout_sec, "TIMEOUT"



        
    if not q.empty():


        elapsed, cost = q.get()
        cost_str = f"{cost:.2f}" if isinstance(cost, (int, float)) and cost < 1e8 else "Fail"


        print(f"Время: {elapsed:.4f} сек | Путь: {cost_str}")



        return elapsed, cost


    
    else:


        print("ERROR")


        return 0, "ERROR"

if __name__ == "__main__":


    print("_" * 67)
    print(" СРАВНЕНИЕ ВРЕМЕНИ РАБОТЫ ТРЕХ АЛГОРИТМОВ")
    print("_" * 67)


    for stars in [5, 30]:


        print(f"\n--- ТЕСТ НА КАРТЕ С {stars} ЗВЕЗДАМИ")
        

        
        measure("Dijkstra", stars, timeout_sec=10)




        
        measure("Gradient", stars, timeout_sec=30)



        measure("GA", stars, timeout_sec=30)


        
    print("\n" + "_" * 60)
    