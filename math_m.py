# math.py

def fibonacci(n):
    """Возвращает список из n чисел Фибоначчи"""
    if not isinstance(n, int):
        raise TypeError("n должно быть целым числом")
    if n < 0:
        raise ValueError("n не может быть отрицательным числом")
    if n == 0:
        return []
    if n == 1:
        return [0]
    
    fib_list = [0, 1]
    for i in range(2, n):
        fib_list.append(fib_list[i-1] + fib_list[i-2])
    return fib_list[:n]

def bubble_sort(arr):
    """Возвращает отсортированную копию списка чисел"""
    if not isinstance(arr, list):
        raise TypeError("Входные данные должны быть списком")
    
    # Проверяем, что все элементы - числа
    for i, element in enumerate(arr):
        if not isinstance(element, (int, float)):
            raise ValueError(f"Элемент с индексом {i} не является числом")
    
    # Создаем копию для сортировки
    sorted_arr = arr.copy()
    n = len(sorted_arr)
    
    for i in range(n):
        for j in range(0, n-i-1):
            if sorted_arr[j] > sorted_arr[j+1]:
                sorted_arr[j], sorted_arr[j+1] = sorted_arr[j+1], sorted_arr[j]
    
    return sorted_arr

def sieve_of_eratosthenes(n):
    """Возвращает список простых чисел до n включительно"""
    if not isinstance(n, int):
        raise TypeError("n должно быть целым числом")
    if n < 2:
        raise ValueError("n должно быть больше или равно 2")
    
    is_prime = [True] * (n + 1)
    is_prime[0] = is_prime[1] = False
    
    for i in range(2, int(n**0.5) + 1):
        if is_prime[i]:
            for j in range(i*i, n+1, i):
                is_prime[j] = False
    
    primes = [i for i in range(2, n+1) if is_prime[i]]
    return primes