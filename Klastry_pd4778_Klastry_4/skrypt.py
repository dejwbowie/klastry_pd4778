import multiprocessing
import time

# Funkcja do obliczania sumy kwadratów
def sum_of_squares(start, end):
    return sum(x * x for x in range(start, end))

if __name__ == "__main__":
    start_end_pairs = [
        (1, 100000),
        (100001, 200000),
        (200001, 300000),
        (300001, 400000),
    ]

    num_processes = 3  
    start_time = time.time()

    with multiprocessing.Pool(processes=num_processes) as pool:
        results = pool.starmap(sum_of_squares, start_end_pairs)

    total_sum = sum(results)
    end_time = time.time()

    print(f"Total sum of squares: {total_sum}")
    print(f"Czas obliczeń: {end_time - start_time:.2f} s")