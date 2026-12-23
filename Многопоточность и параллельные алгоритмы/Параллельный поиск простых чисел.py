import argparse
from concurrent.futures import ThreadPoolExecutor
from math import isqrt
from time import perf_counter


# Обычное решето Эратосфена: флаг 1 означает простое число.
def sieve(n):
    flags = bytearray(b'\x01') * (n + 1)
    if n >= 0:
        flags[0] = 0
    if n >= 1:
        flags[1] = 0

    for p in range(2, isqrt(n) + 1):
        if flags[p]:
            start = p * p
            count = (n - start) // p + 1
            flags[start:n + 1:p] = b'\x00' * count

    return flags


def count_primes_sequential(n):
    if n < 2:
        return 0
    return sieve(n).count(1)


# Каждый поток создаёт собственное решето для диапазона [left, right].
def count_segment(left, right, base_primes):
    flags = bytearray(b'\x01') * (right - left + 1)

    for p in base_primes:
        if p * p > right:
            break

        # Первое кратное p внутри сегмента, но не раньше p².
        start = max(p * p, ((left + p - 1) // p) * p)

        if start <= right:
            count = (right - start) // p + 1
            flags[start - left:right - left + 1:p] = b'\x00' * count

    return flags.count(1)


def count_primes_parallel(n, workers):
    if workers < 1:
        raise ValueError('Количество потоков должно быть положительным.')
    if n < 2:
        return 0

    # Базовые простые вычисляем до sqrt(n).
    base_flags = sieve(isqrt(n))
    base_primes = [p for p, flag in enumerate(base_flags) if flag]

    # Делим [2, n] на непересекающиеся сегменты примерно равного размера.
    workers = min(workers, n - 1)
    size, extra = divmod(n - 1, workers)
    segments = []
    left = 2

    for i in range(workers):
        length = size + (i < extra)
        right = left + length - 1
        segments.append((left, right))
        left = right + 1

    # Общий список base_primes только читается; решета сегментов независимы.
    with ThreadPoolExecutor(max_workers=workers) as executor:
        futures = [
            executor.submit(count_segment, left, right, base_primes)
            for left, right in segments
        ]
        return sum(future.result() for future in futures)


def main():
    parser = argparse.ArgumentParser(description='Поиск простых чисел')
    parser.add_argument('--sizes', type=int, nargs='+',
                        default=[1_000_000, 5_000_000, 10_000_000])
    parser.add_argument('--workers', type=int, nargs='+', default=[1, 2, 4, 8])
    args = parser.parse_args()
    if any(n < 1 for n in args.sizes) or any(w < 1 for w in args.workers):
        parser.error('Размеры и количество потоков должны быть положительными.')

    for n in args.sizes:
        print(f'\nN = {n:,}'.replace(',', ' '))

        start = perf_counter()
        expected = count_primes_sequential(n)
        elapsed = perf_counter() - start
        print(f'Последовательно:  {elapsed:.6f} с, простых: {expected}')

        for workers in args.workers:
            # В замер включены базовое решето и запуск пула потоков.
            start = perf_counter()
            result = count_primes_parallel(n, workers)
            elapsed = perf_counter() - start

            if result != expected:
                raise RuntimeError(f'Ошибка: {result} вместо {expected}')

            print(f'Потоки: {workers:2}  {elapsed:.6f} с, '
                  f'простых: {result}, совпадает: да')


if __name__ == '__main__':
    main()