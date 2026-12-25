'''https://www.geeksforgeeks.org/dsa/string-hashing-using-polynomial-rolling-hash-function/'''

def sieve_of_eratosthenes(limit: int) -> list[int]:
    """Return a list of all prime numbers up to and including `limit`."""
    if limit < 2:
        return []
    is_prime = [True] * (limit + 1)
    is_prime[0] = is_prime[1] = False # check factors up to sqrt(limit)
    for num in range(2, int(limit**0.5) + 1):
        if is_prime[num]: # Mark all multiples starting from num^2 as False
            is_prime[num * num : limit + 1 : num] = [False] * len(
                range(num * num, limit + 1, num) )
    return [num for num, prime in enumerate(is_prime) if prime]

if __name__ == "__main__":
    n = 35
    primes = sieve_of_eratosthenes(n)
    print(f"Primes up to {n}: {primes}")
