import argparse
from concurrent.futures import ThreadPoolExecutor
from itertools import chain
from operator import mul
from random import Random
from time import perf_counter


def generate_matrix(n, rng):
    return [[rng.randint(-10, 10) for _ in range(n)] for _ in range(n)]


def multiply_rows(a, b_columns, start, end):
    """Вычисляет строки C с индексами от start включительно до end."""
    rows = []
    for i in range(start, end):
        # C[i][j] = сумма A[i][k] * B[k][j] для k = 0 ... N-1.
        # b_columns[j] — j-й столбец матрицы B.
        row = [sum(map(mul, a[i], col)) for col in b_columns]
        rows.append(row)
    return rows


def sequential_multiply(a, b):
    b_columns = list(zip(*b))
    return multiply_rows(a, b_columns, 0, len(a))


def parallel_multiply(a, b, workers):
    if workers < 1:
        raise ValueError("Количество потоков должно быть положительным")
    n = len(a)
    b_columns = list(zip(*b))

    # np = min(workers, n) непустых диапазонов, суммарно покрывающих [0, n).
    parts = min(workers, n)
    with ThreadPoolExecutor(max_workers=workers) as executor:
        futures = []
        for t in range(parts):
            start = t * n // parts
            end = (t + 1) * n // parts
            futures.append(executor.submit(multiply_rows, a, b_columns, start, end))

        # Собираем результаты в порядке диапазонов, независимо от порядка их завершения.
        return list(chain.from_iterable(f.result() for f in futures))


def measure(function, *args):
    start = perf_counter()
    result = function(*args)
    return result, perf_counter() - start


def run_benchmark(sizes, workers_list, seed):
    rng = Random(seed)
    print("Умножение квадратных матриц (время в секундах)")
    print(f"{'Размер':>8} {'Последоват.':>13}", end="")
    for workers in workers_list:
        print(f"{str(workers) + ' пот.':>12}", end="")
    print(f"{'Проверка':>12}")

    for n in sizes:
        a = generate_matrix(n, rng)
        b = generate_matrix(n, rng)

        # Генерация данных и проверка результатов не входят в замеры.
        expected, t_seq = measure(sequential_multiply, a, b)
        print(f"{n:>8} {t_seq:>13.6f}", end="", flush=True)

        for workers in workers_list:
            result, elapsed = measure(parallel_multiply, a, b, workers)
            if result != expected:
                raise RuntimeError(f"Ошибка: матрицы не совпадают (N={n}, потоки={workers})")
            print(f"{elapsed:>12.6f}", end="", flush=True)
        print(f"{'OK':>12}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sizes", nargs="+", type=int, default=[100, 300, 500])
    parser.add_argument("--workers", nargs="+", type=int, default=[1, 2, 4, 8])
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()
    if any(n <= 0 for n in args.sizes) or any(t <= 0 for t in args.workers):
        parser.error("Размеры матриц и количество потоков должны быть положительными")
    run_benchmark(args.sizes, args.workers, args.seed)


if __name__ == "__main__":
    main()