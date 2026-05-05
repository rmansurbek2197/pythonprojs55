def prime_number_finder(n):
    primes = []
    for possiblePrime in range(2, n + 1):
        isPrime = True
        for num in range(2, int(possiblePrime ** 0.5) + 1):
            if possiblePrime % num == 0:
                isPrime = False
                break
        if isPrime:
            primes.append(possiblePrime)
    return primes

def print_primes(primes):
    for prime in primes:
        print(prime)

def check_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

n = 100
primes = prime_number_finder(n)
print("Prime numbers up to", n, "are:")
print_primes(primes)

m = 23
if check_prime(m):
    print(m, "is a prime number")
else:
    print(m, "is not a prime number")

def is_prime(num):
    if num < 2:
        return False
    for i in range(2, num):
        if num % i == 0:
            return False
    return True

def prime_numbers_in_range(start, end):
    primes = []
    for num in range(start, end + 1):
        if is_prime(num):
            primes.append(num)
    return primes

start_range = 10
end_range = 50
primes_in_range = prime_numbers_in_range(start_range, end_range)
print("Prime numbers between", start_range, "and", end_range, "are:")
print(primes_in_range)

def find_nth_prime(n):
    primes = []
    num = 2
    while len(primes) < n:
        if is_prime(num):
            primes.append(num)
        num += 1
    return primes[-1]

n = 10
nth_prime = find_nth_prime(n)
print("The", n, "th prime number is:", nth_prime)

def all_primes_up_to_n(n):
    primes = []
    for possiblePrime in range(2, n + 1):
        isPrime = True
        for num in range(2, int(possiblePrime ** 0.5) + 1):
            if possiblePrime % num == 0:
                isPrime = False
                break
        if isPrime:
            primes.append(possiblePrime)
    return primes

all_primes = all_primes_up_to_n(100)
print("All primes up to 100:", all_primes)