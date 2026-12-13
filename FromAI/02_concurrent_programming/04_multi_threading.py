from concurrent.futures import ProcessPoolExecutor


def count_squares(n):
    return sum(i * i for i in range(n))


if __name__ == "__main__":
    with ProcessPoolExecutor(max_workers=2) as executor:
        print(list(executor.map(count_squares, [1_000_000, 1_200_000])))
