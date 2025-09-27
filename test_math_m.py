import pytest
from math_m import fibonacci, bubble_sort, sieve_of_eratosthenes


class TestFibonacci:
    """Тесты для функции fibonacci"""
    
    def test_fibonacci_positive_cases(self):
        """Тестирование корректных входных данных"""
        # Граничные значения
        assert fibonacci(0) == []
        assert fibonacci(1) == [0]
        assert fibonacci(2) == [0, 1]
        
        # Обычные случаи
        assert fibonacci(5) == [0, 1, 1, 2, 3]
        assert fibonacci(10) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
        assert fibonacci(15) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377]
    
    def test_fibonacci_negative_cases(self):
        """Тестирование некорректных входных данных"""
        # Отрицательные числа
        with pytest.raises(ValueError, match="n не может быть отрицательным числом"):
            fibonacci(-1)
        
        with pytest.raises(ValueError, match="n не может быть отрицательным числом"):
            fibonacci(-10)
    
    def test_fibonacci_type_errors(self):
        """Тестирование неправильных типов данных"""
        # Нечисловые типы
        with pytest.raises(TypeError, match="n должно быть целым числом"):
            fibonacci("5")
        
        with pytest.raises(TypeError, match="n должно быть целым числом"):
            fibonacci(5.5)
        
        with pytest.raises(TypeError, match="n должно быть целым числом"):
            fibonacci([5])
        
        with pytest.raises(TypeError, match="n должно быть целым числом"):
            fibonacci(None)
    
    def test_fibonacci_large_numbers(self):
        """Тестирование больших чисел"""
        result = fibonacci(20)
        assert len(result) == 20
        assert result == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610, 987, 1597, 2584, 4181]


class TestBubbleSort:
    """Тесты для функции bubble_sort"""
    
    def test_bubble_sort_positive_cases(self):
        """Тестирование корректных входных данных"""
        # Пустой список
        assert bubble_sort([]) == []
        
        # Список с одним элементом
        assert bubble_sort([5]) == [5]
        assert bubble_sort([0]) == [0]
        assert bubble_sort([-5]) == [-5]
        
        # Список с двумя элементами
        assert bubble_sort([3, 1]) == [1, 3]
        assert bubble_sort([1, 3]) == [1, 3]
        
        # Обычные случаи
        assert bubble_sort([3, 1, 4, 1, 5, 9, 2, 6]) == [1, 1, 2, 3, 4, 5, 6, 9]
        assert bubble_sort([5, 2, 8, 1, 9]) == [1, 2, 5, 8, 9]
        assert bubble_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]  # Уже отсортирован
        assert bubble_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]  # Обратный порядок
    
    def test_bubble_sort_negative_numbers(self):
        """Тестирование с отрицательными числами"""
        assert bubble_sort([-3, -1, -4, -1, -5]) == [-5, -4, -3, -1, -1]
        assert bubble_sort([-1, 2, -3, 4, -5]) == [-5, -3, -1, 2, 4]
    
    def test_bubble_sort_float_numbers(self):
        """Тестирование с числами с плавающей точкой"""
        assert bubble_sort([3.5, 1.2, 4.8, 1.1]) == [1.1, 1.2, 3.5, 4.8]
        assert bubble_sort([1.0, 2.0, 3.0]) == [1.0, 2.0, 3.0]
    
    def test_bubble_sort_duplicates(self):
        """Тестирование с дублирующимися элементами"""
        assert bubble_sort([3, 3, 3, 3]) == [3, 3, 3, 3]
        assert bubble_sort([1, 2, 2, 3, 3, 3]) == [1, 2, 2, 3, 3, 3]
    
    def test_bubble_sort_immutability(self):
        """Тестирование неизменности исходного списка"""
        original = [3, 1, 4, 1, 5]
        sorted_list = bubble_sort(original)
        assert original == [3, 1, 4, 1, 5]  # Исходный список не изменился
        assert sorted_list == [1, 1, 3, 4, 5]  # Возвращается отсортированная копия
    
    def test_bubble_sort_type_errors(self):
        """Тестирование неправильных типов данных"""
        # Не список
        with pytest.raises(TypeError, match="Входные данные должны быть списком"):
            bubble_sort("hello")
        
        with pytest.raises(TypeError, match="Входные данные должны быть списком"):
            bubble_sort(123)
        
        with pytest.raises(TypeError, match="Входные данные должны быть списком"):
            bubble_sort(None)
    
    def test_bubble_sort_invalid_elements(self):
        """Тестирование списков с нечисловыми элементами"""
        with pytest.raises(ValueError, match="Элемент с индексом 0 не является числом"):
            bubble_sort(["a", 1, 2])
        
        with pytest.raises(ValueError, match="Элемент с индексом 1 не является числом"):
            bubble_sort([1, "b", 2])
        
        with pytest.raises(ValueError, match="Элемент с индексом 0 не является числом"):
            bubble_sort([None, 1, 2])


class TestSieveOfEratosthenes:
    """Тесты для функции sieve_of_eratosthenes"""
    
    def test_sieve_positive_cases(self):
        """Тестирование корректных входных данных"""
        # Граничные значения
        assert sieve_of_eratosthenes(2) == [2]
        assert sieve_of_eratosthenes(3) == [2, 3]
        assert sieve_of_eratosthenes(5) == [2, 3, 5]
        
        # Обычные случаи
        assert sieve_of_eratosthenes(10) == [2, 3, 5, 7]
        assert sieve_of_eratosthenes(20) == [2, 3, 5, 7, 11, 13, 17, 19]
        assert sieve_of_eratosthenes(30) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    
    def test_sieve_negative_cases(self):
        """Тестирование некорректных входных данных"""
        # Числа меньше 2
        with pytest.raises(ValueError, match="n должно быть больше или равно 2"):
            sieve_of_eratosthenes(1)
        
        with pytest.raises(ValueError, match="n должно быть больше или равно 2"):
            sieve_of_eratosthenes(0)
        
        with pytest.raises(ValueError, match="n должно быть больше или равно 2"):
            sieve_of_eratosthenes(-1)
        
        with pytest.raises(ValueError, match="n должно быть больше или равно 2"):
            sieve_of_eratosthenes(-10)
    
    def test_sieve_type_errors(self):
        """Тестирование неправильных типов данных"""
        # Нечисловые типы
        with pytest.raises(TypeError, match="n должно быть целым числом"):
            sieve_of_eratosthenes("10")
        
        with pytest.raises(TypeError, match="n должно быть целым числом"):
            sieve_of_eratosthenes(10.5)
        
        with pytest.raises(TypeError, match="n должно быть целым числом"):
            sieve_of_eratosthenes([10])
        
        with pytest.raises(TypeError, match="n должно быть целым числом"):
            sieve_of_eratosthenes(None)
    
    def test_sieve_large_numbers(self):
        """Тестирование больших чисел"""
        # Тест с большим числом
        result = sieve_of_eratosthenes(100)
        assert len(result) == 25  # Количество простых чисел до 100
        assert result[0] == 2
        assert result[-1] == 97
        assert 2 in result
        assert 3 in result
        assert 5 in result
        assert 7 in result
        assert 11 in result
        assert 13 in result
        assert 17 in result
        assert 19 in result
        assert 23 in result
        assert 29 in result
        assert 31 in result
        assert 37 in result


# Дополнительные тесты для проверки классов эквивалентности и граничных значений

class TestEquivalenceClasses:
    """Тесты для проверки классов эквивалентности и граничных значений"""
    
    def test_fibonacci_equivalence_classes(self):
        """Классы эквивалентности для fibonacci:
        1. n = 0 (пустой результат)
        2. n = 1 (один элемент)
        3. n = 2 (два элемента)
        4. n > 2 (обычный случай)
        5. n < 0 (ошибка)
        6. n не int (ошибка)
        """
        # Класс 1: n = 0
        assert fibonacci(0) == []
        
        # Класс 2: n = 1
        assert fibonacci(1) == [0]
        
        # Класс 3: n = 2
        assert fibonacci(2) == [0, 1]
        
        # Класс 4: n > 2
        assert fibonacci(3) == [0, 1, 1]
        assert fibonacci(4) == [0, 1, 1, 2]
        
        # Класс 5: n < 0
        with pytest.raises(ValueError):
            fibonacci(-1)
        
        # Класс 6: n не int
        with pytest.raises(TypeError):
            fibonacci("1")
    
    def test_bubble_sort_equivalence_classes(self):
        """Классы эквивалентности для bubble_sort:
        1. Пустой список
        2. Список с одним элементом
        3. Список с двумя элементами
        4. Список с более чем двумя элементами
        5. Не список (ошибка)
        6. Список с нечисловыми элементами (ошибка)
        """
        # Класс 1: Пустой список
        assert bubble_sort([]) == []
        
        # Класс 2: Один элемент
        assert bubble_sort([5]) == [5]
        
        # Класс 3: Два элемента
        assert bubble_sort([3, 1]) == [1, 3]
        
        # Класс 4: Более двух элементов
        assert bubble_sort([3, 1, 2]) == [1, 2, 3]
        
        # Класс 5: Не список
        with pytest.raises(TypeError):
            bubble_sort("hello")
        
        # Класс 6: Нечисловые элементы
        with pytest.raises(ValueError):
            bubble_sort([1, "a", 2])
    
    def test_sieve_equivalence_classes(self):
        """Классы эквивалентности для sieve_of_eratosthenes:
        1. n = 2 (минимальное значение)
        2. n = 3 (следующее значение)
        3. n > 3 (обычный случай)
        4. n < 2 (ошибка)
        5. n не int (ошибка)
        """
        # Класс 1: n = 2
        assert sieve_of_eratosthenes(2) == [2]
        
        # Класс 2: n = 3
        assert sieve_of_eratosthenes(3) == [2, 3]
        
        # Класс 3: n > 3
        assert sieve_of_eratosthenes(4) == [2, 3]
        assert sieve_of_eratosthenes(5) == [2, 3, 5]
        
        # Класс 4: n < 2
        with pytest.raises(ValueError):
            sieve_of_eratosthenes(1)
        
        # Класс 5: n не int
        with pytest.raises(TypeError):
            sieve_of_eratosthenes("2")


if __name__ == "__main__":
    # Запуск тестов
    pytest.main([__file__, "-v"])
