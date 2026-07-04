#!/usr/bin/env python3
"""
Prime Number Checker Module

This module provides functions to check if a number is prime,
generate prime numbers, and perform various prime-related operations.

Author: GitHub Assistant
Created: 2026
"""

import math
from typing import List, Generator


def is_prime(n: int) -> bool:
    """
    Check if a number is prime.
    
    Args:
        n (int): The number to check
        
    Returns:
        bool: True if the number is prime, False otherwise
        
    Examples:
        >>> is_prime(17)
        True
        >>> is_prime(4)
        False
        >>> is_prime(2)
        True
    """
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    
    # Check odd divisors up to sqrt(n)
    for i in range(3, int(math.sqrt(n)) + 1, 2):
        if n % i == 0:
            return False
    
    return True


def is_prime_optimized(n: int) -> bool:
    """
    Optimized prime checking using 6k±1 optimization.
    
    Args:
        n (int): The number to check
        
    Returns:
        bool: True if the number is prime, False otherwise
    """
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    
    return True


def generate_primes(limit: int) -> List[int]:
    """
    Generate all prime numbers up to a given limit using Sieve of Eratosthenes.
    
    Args:
        limit (int): The upper limit (inclusive)
        
    Returns:
        List[int]: List of prime numbers up to the limit
        
    Examples:
        >>> generate_primes(10)
        [2, 3, 5, 7]
    """
    if limit < 2:
        return []
    
    # Initialize sieve
    sieve = [True] * (limit + 1)
    sieve[0] = sieve[1] = False
    
    # Sieve of Eratosthenes
    for i in range(2, int(math.sqrt(limit)) + 1):
        if sieve[i]:
            for j in range(i * i, limit + 1, i):
                sieve[j] = False
    
    return [i for i in range(2, limit + 1) if sieve[i]]


def prime_generator(start: int = 2) -> Generator[int, None, None]:
    """
    Generator that yields prime numbers starting from a given number.
    
    Args:
        start (int): The starting number (default: 2)
        
    Yields:
        int: The next prime number
        
    Examples:
        >>> primes = prime_generator()
        >>> [next(primes) for _ in range(5)]
        [2, 3, 5, 7, 11]
    """
    n = max(2, start)
    while True:
        if is_prime_optimized(n):
            yield n
        n += 1


def get_next_prime(n: int) -> int:
    """
    Get the next prime number after n.
    
    Args:
        n (int): The starting number
        
    Returns:
        int: The next prime number after n
        
    Examples:
        >>> get_next_prime(10)
        11
        >>> get_next_prime(13)
        17
    """
    n += 1
    while not is_prime_optimized(n):
        n += 1
    return n


def get_previous_prime(n: int) -> int:
    """
    Get the previous prime number before n.
    
    Args:
        n (int): The starting number
        
    Returns:
        int: The previous prime number before n
        
    Raises:
        ValueError: If no prime exists before n
        
    Examples:
        >>> get_previous_prime(10)
        7
        >>> get_previous_prime(5)
        3
    """
    if n <= 2:
        raise ValueError("No prime number exists before 2")
    
    n -= 1
    while n >= 2 and not is_prime_optimized(n):
        n -= 1
    
    if n < 2:
        raise ValueError("No prime number found")
    
    return n


def prime_factors(n: int) -> List[int]:
    """
    Get the prime factorization of a number.
    
    Args:
        n (int): The number to factorize
        
    Returns:
        List[int]: List of prime factors
        
    Examples:
        >>> prime_factors(12)
        [2, 2, 3]
        >>> prime_factors(17)
        [17]
    """
    if n <= 1:
        return []
    
    factors = []
    d = 2
    
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    
    if n > 1:
        factors.append(n)
    
    return factors


def is_twin_prime(n: int) -> bool:
    """
    Check if a number is part of a twin prime pair.
    Twin primes are pairs of primes that differ by 2 (e.g., 3,5 or 5,7).
    
    Args:
        n (int): The number to check
        
    Returns:
        bool: True if n is part of a twin prime pair
        
    Examples:
        >>> is_twin_prime(3)
        True
        >>> is_twin_prime(7)
        True
        >>> is_twin_prime(11)
        False
    """
    if not is_prime_optimized(n):
        return False
    
    return is_prime_optimized(n + 2) or is_prime_optimized(n - 2)


def count_primes(limit: int) -> int:
    """
    Count the number of primes up to a given limit.
    
    Args:
        limit (int): The upper limit (inclusive)
        
    Returns:
        int: The count of prime numbers up to the limit
        
    Examples:
        >>> count_primes(10)
        4
        >>> count_primes(100)
        25
    """
    return len(generate_primes(limit))


def main():
    """
    Main function to demonstrate the prime checking functionality.
    """
    print("Prime Number Checker")
    print("=" * 20)
    
    # Test individual numbers
    test_numbers = [2, 3, 4, 17, 25, 29, 97, 100, 101]
    
    print("\nTesting individual numbers:")
    for num in test_numbers:
        result = is_prime_optimized(num)
        print(f"{num:3d} is {'prime' if result else 'not prime'}")
    
    # Generate primes up to 50
    print(f"\nPrimes up to 50:")
    primes_50 = generate_primes(50)
    print(primes_50)
    
    # Prime factorization examples
    print(f"\nPrime factorization examples:")
    factor_examples = [12, 24, 60, 97]
    for num in factor_examples:
        factors = prime_factors(num)
        print(f"{num} = {' × '.join(map(str, factors))}")
    
    # Twin prime examples
    print(f"\nTwin prime examples:")
    twin_candidates = [3, 5, 7, 11, 13, 17, 19]
    for num in twin_candidates:
        is_twin = is_twin_prime(num)
        print(f"{num} is {'a twin prime' if is_twin else 'not a twin prime'}")
    
    # Interactive mode
    print(f"\nInteractive mode:")
    try:
        while True:
            user_input = input("\nEnter a number to check (or 'quit' to exit): ").strip()
            
            if user_input.lower() in ['quit', 'exit', 'q']:
                break
            
            try:
                number = int(user_input)
                if number < 0:
                    print("Please enter a non-negative integer.")
                    continue
                
                is_prime_result = is_prime_optimized(number)
                print(f"{number} is {'prime' if is_prime_result else 'not prime'}")
                
                if not is_prime_result and number > 1:
                    factors = prime_factors(number)
                    print(f"Prime factorization: {' × '.join(map(str, factors))}")
                
                if is_prime_result:
                    is_twin = is_twin_prime(number)
                    print(f"Twin prime: {'Yes' if is_twin else 'No'}")
                    
                    if number > 2:
                        prev_prime = get_previous_prime(number)
                        print(f"Previous prime: {prev_prime}")
                    
                    next_prime = get_next_prime(number)
                    print(f"Next prime: {next_prime}")
                
            except ValueError:
                print("Please enter a valid integer.")
    
    except KeyboardInterrupt:
        print("\nGoodbye!")


if __name__ == "__main__":
    main()