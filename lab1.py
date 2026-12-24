class tests_lb1:

    @staticmethod
    def sort_array(arr: list[int]) -> list[int]:
        if not isinstance(arr, list):
            raise TypeError("Аргумент должен быть списком")
        if not all(isinstance(x, int) for x in arr):
            raise TypeError("Все элементы списка должны быть целыми числами")

        result = arr.copy()
        n = len(result)
        for i in range(n):
            for j in range(0, n - i - 1):
                if result[j] > result[j + 1]:
                    result[j], result[j + 1] = result[j + 1], result[j]
        return result

    @staticmethod
    def is_palindrome(s: str) -> bool:
        if not isinstance(s, str):
            raise TypeError("Аргумент должен быть строкой")

        cleaned = ''.join(c.lower() for c in s if c.isalnum())
        return cleaned == cleaned[::-1]

    @staticmethod
    def factorial(n: int) -> int:
        if not isinstance(n, int):
            raise TypeError("Аргумент должен быть целым числом")
        if n < 0:
            raise ValueError("Факториал определён только для неотрицательных чисел")
        if n > 20:
            raise ValueError("Слишком большое число для вычисления факториала")

        result = 1
        for i in range(2, n + 1):
            result *= i
        return result

    @staticmethod
    def fibonacci(n: int) -> int:
        if not isinstance(n, int):
            raise TypeError("Аргумент должен быть целым числом")
        if n < 0:
            raise ValueError("Позиция не может быть отрицательной")
        if n > 90:
            raise ValueError("Слишком большая позиция")

        if n == 0:
            return 0
        if n == 1:
            return 1

        a, b = 0, 1
        for _ in range(2, n + 1):
            a, b = b, a + b
        return b

    @staticmethod
    def find_substring(text: str, pattern: str) -> int:
        if not isinstance(text, str) or not isinstance(pattern, str):
            raise TypeError("Оба аргумента должны быть строками")

        if not pattern:
            return 0

        return text.find(pattern)

    @staticmethod
    def is_prime(n: int) -> bool:
        if not isinstance(n, int):
            raise TypeError("Аргумент должен быть целым числом")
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

    @staticmethod
    def reverse_integer(x: int) -> int:
        if not isinstance(x, int):
            raise TypeError("Аргумент должен быть целым числом")

        INT_MIN = -2**31
        INT_MAX = 2**31 - 1

        if x < INT_MIN or x > INT_MAX:
            return 0

        sign = -1 if x < 0 else 1
        x = abs(x)
        reversed_num = 0

        while x > 0:
            digit = x % 10
            if reversed_num > (INT_MAX - digit) // 10:
                return 0
            reversed_num = reversed_num * 10 + digit
            x //= 10

        return sign * reversed_num

    @staticmethod
    def to_roman(num: int) -> str:
        if not isinstance(num, int):
            raise TypeError("Аргумент должен быть целым числом")
        if num < 1 or num > 3999:
            raise ValueError("Число должно быть в диапазоне от 1 до 3999")

        val = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]
        syms = ["M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"]

        roman = ""
        for i in range(len(val)):
            while num >= val[i]:
                roman += syms[i]
                num -= val[i]
        return roman
