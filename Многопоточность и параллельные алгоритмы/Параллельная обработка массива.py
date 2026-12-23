import argparse
import random
from concurrent.futures import ThreadPoolExecutor
from time import perf_counter


def process_part(data, start, end, left, right):
    """Вычисляет четыре характеристики участка [start, end)."""
    total = 0
    minimum = maximum = data[start]
    count = 0
    for i in range(start, end):
        value = data[i]
        total += value
        if value < minimum:
            minimum = value
        if value > maximum:
            maximum = value
        if left <= value <= right:
            count += 1
    return total, minimum, maximum, count


def sequential_stats(data, left, right):
    return process_part(data, 0, len(data), left, right)


def parallel_stats(data, left, right, workers):
    n = len(data)
    workers = min(workers, n)
    # Границы целочисленного деления покрывают весь массив без пересечений.
    with ThreadPoolExecutor(max_workers=workers) as pool:
        futures = [
            pool.submit(process_part, data, i * n // workers,
                        (i + 1) * n // workers, left, right)
            for i in range(workers)
        ]
        parts = [future.result() for future in futures]
    # Объединение частичных результатов выполняется в главном потоке.
    return (
        sum(part[0] for part in parts),
        min(part[1] for part in parts),
        max(part[2] for part in parts),
        sum(part[3] for part in parts),
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--size", type=int, default=5_000_000)
    parser.add_argument("--workers", type=int, nargs="+", default=[1, 2, 4, 8])
    parser.add_argument("--left", type=int, default=-100)
    parser.add_argument("--right", type=int, default=100)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()
    if args.size <= 0 or any(w <= 0 or w > args.size for w in args.workers):
        parser.error("Размер и число потоков должны быть положительными; "
                     "число потоков не должно превышать размер массива")
    if args.left > args.right:
        parser.error("Левая граница диапазона не должна превышать правую")
    # Генерация массива исключена из замеров. Исходные данные общие.
    rng = random.Random(args.seed)
    data = [rng.randint(-1000, 1000) for _ in range(args.size)]
    print(f"Размер массива: {len(data):,}")
    print(f"Диапазон: [{args.left}, {args.right}]")
    start = perf_counter()
    expected = sequential_stats(data, args.left, args.right)
    elapsed = perf_counter() - start
    print(f"Сумма: {expected[0]}")
    print(f"Минимум: {expected[1]}")
    print(f"Максимум: {expected[2]}")
    print(f"Количество в диапазоне: {expected[3]}")
    print(f"{'Вариант':<20} {'Время, с':>12} {'Ускорение':>12}")
    print(f"{'Последовательный':<20} {elapsed:>12.6f} {1.0:>12.3f}")
    for workers in args.workers:
        start = perf_counter()
        actual = parallel_stats(data, args.left, args.right, workers)
        duration = perf_counter() - start
        if actual != expected:
            raise RuntimeError(f"Результаты для {workers} потоков не совпадают!")
        print(f'{str(workers) + " поток(ов)":<20} {duration:>12.6f} '
              f'{elapsed / duration:>12.3f}')
    print("Все результаты совпадают.")


if __name__ == "__main__":
    main()