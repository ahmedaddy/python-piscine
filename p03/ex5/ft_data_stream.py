import time


def game_events_stream(total_events: int):
    """
    Simulate a stream of game events.

    :param total_events: Total number of events to generate
    """
    players = ["alice", "bob", "charlie", "ahmed"]
    actions = ["killed monster", "found treasure", "leveled up"]
    i = 1
    while i <= total_events:
        seed = int(time.time() * 1000)
        player = players[(i * (seed % 5 + 1)) % len(players)]
        level = ((i * (seed % 13 + 3)) % 15) + 1
        action = actions[(i * (seed % 7 + 2)) % len(actions)]
        yield i, player, level, action
        i += 1


def fibonacci_sequence(n: int):
    """
    Generate Fibonacci sequence up to n terms.

    :param n: Number of terms
    """
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b


def prime_numbers(n: int):
    """
    Generate first n prime numbers.

    :param n: Number of prime numbers to generate
    """
    count = 0
    num = 2
    while count < n:
        is_prime = True
        for i in range(2, num):
            if num % i == 0:
                is_prime = False
                break
        if is_prime:
            yield num
            count += 1
        num += 1


if __name__ == "__main__":
    print("=== Game Data Stream Processor ===\n")
    print("Processing 1000 game events...\n")
    stream = game_events_stream(1000)
    total_processed = 0
    high_levels = 0
    treasure = 0
    level_up = 0
    start = time.time()
    for i, player, level, action in stream:
        print(f"Event {i}: Player {player} (level {level}) {action}")
        total_processed += 1
        if level >= 10:
            high_levels += 1
        if action == "found treasure":
            treasure += 1
        if action == "leveled up":
            level_up += 1
    timer = time.time() - start
    print("")
    print("=== Stream Analytics ===")
    print(f"Total events processed: {total_processed}")
    print(f"High-level players (10+): {high_levels}")
    print(f"Treasure events: {treasure}")
    print(f"Level-up events: {level_up}\n")
    print("Memory usage: Constant (streaming)")
    print(f"Processing time: {timer:.3f} seconds\n")
    print("=== Generator Demonstration ===")
    print("Fibonacci sequence (first 10): ", end="")
    fib_gen = fibonacci_sequence(10)
    for i in range(10):
        if i < 9:
            print(next(fib_gen), end=", ")
        else:
            print(next(fib_gen))
    print("Prime numbers (first 5): ", end="")
    prime_gen = prime_numbers(5)
    for i in range(5):
        if i < 4:
            print(next(prime_gen), end=", ")
        else:
            print(next(prime_gen))
