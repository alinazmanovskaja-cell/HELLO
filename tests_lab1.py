import unittest
from lab1 import tests_lb1


class TestLabFunctions(unittest.TestCase):

    # 1.1 Сортировка
    def test_sort_1(self):
        self.assertEqual(tests_lb1.sort_array([3, 1, 2]), [1, 2, 3])

    def test_sort_2(self):
        self.assertEqual(tests_lb1.sort_array([5, 5, 5]), [5, 5, 5])

    def test_sort_3(self):
        self.assertEqual(tests_lb1.sort_array([]), [])

    def test_sort_4(self):
        self.assertEqual(tests_lb1.sort_array([-1, 0, 1]), [-1, 0, 1])

    def test_sort_5_type_error(self):
        with self.assertRaises(TypeError):
            tests_lb1.sort_array("not a list")

    def test_sort_6_type_error(self):
        with self.assertRaises(TypeError):
            tests_lb1.sort_array([1, 2, "3"])

    # 1.2 Палиндром
    def test_palindrome_1(self):
        self.assertTrue(tests_lb1.is_palindrome("level"))

    def test_palindrome_2(self):
        self.assertTrue(tests_lb1.is_palindrome("А роза упала на лапу Азора"))

    def test_palindrome_3(self):
        self.assertFalse(tests_lb1.is_palindrome("hello"))

    def test_palindrome_4(self):
        self.assertTrue(tests_lb1.is_palindrome("a"))

    def test_palindrome_5_type_error(self):
        with self.assertRaises(TypeError):
            tests_lb1.is_palindrome(123)

    def test_palindrome_6_empty(self):
        self.assertTrue(tests_lb1.is_palindrome(""))

    # 1.3 Факториал
    def test_factorial_1(self):
        self.assertEqual(tests_lb1.factorial(0), 1)

    def test_factorial_2(self):
        self.assertEqual(tests_lb1.factorial(5), 120)

    def test_factorial_3(self):
        with self.assertRaises(ValueError):
            tests_lb1.factorial(-1)

    def test_factorial_4(self):
        self.assertEqual(tests_lb1.factorial(1), 1)

    def test_factorial_5_type_error(self):
        with self.assertRaises(TypeError):
            tests_lb1.factorial(3.5)

    def test_factorial_6_too_large(self):
        with self.assertRaises(ValueError):
            tests_lb1.factorial(21)

    # 1.4 Фибоначчи
    def test_fib_1(self):
        self.assertEqual(tests_lb1.fibonacci(0), 0)

    def test_fib_2(self):
        self.assertEqual(tests_lb1.fibonacci(1), 1)

    def test_fib_3(self):
        self.assertEqual(tests_lb1.fibonacci(10), 55)

    def test_fib_4(self):
        with self.assertRaises(ValueError):
            tests_lb1.fibonacci(-5)

    def test_fib_5_type_error(self):
        with self.assertRaises(TypeError):
            tests_lb1.fibonacci("10")

    def test_fib_6_too_large(self):
        with self.assertRaises(ValueError):
            tests_lb1.fibonacci(91)

    # 1.5 Поиск подстроки
    def test_find_1(self):
        self.assertEqual(tests_lb1.find_substring("hello world", "world"), 6)

    def test_find_2(self):
        self.assertEqual(tests_lb1.find_substring("abc", "xyz"), -1)

    def test_find_3(self):
        self.assertEqual(tests_lb1.find_substring("test", ""), 0)

    def test_find_4(self):
        self.assertEqual(tests_lb1.find_substring("привет мир", "мир"), 7)

    def test_find_5_type_error(self):
        with self.assertRaises(TypeError):
            tests_lb1.find_substring(123, "abc")

    def test_find_6_type_error(self):
        with self.assertRaises(TypeError):
            tests_lb1.find_substring("abc", 123)

    # 1.6 Простое число 
    def test_prime_1(self):
        self.assertTrue(tests_lb1.is_prime(2))
        self.assertTrue(tests_lb1.is_prime(3))

    def test_prime_2(self):
        self.assertTrue(tests_lb1.is_prime(17))
        self.assertTrue(tests_lb1.is_prime(29))

    def test_prime_3(self):
        self.assertFalse(tests_lb1.is_prime(1))
        self.assertFalse(tests_lb1.is_prime(-4))

    def test_prime_4(self):
        self.assertFalse(tests_lb1.is_prime(4))
        self.assertFalse(tests_lb1.is_prime(9))

    def test_prime_5_type_error(self):
        with self.assertRaises(TypeError):
            tests_lb1.is_prime(3.14)

    def test_prime_6_composite(self):
        self.assertFalse(tests_lb1.is_prime(25))
        self.assertFalse(tests_lb1.is_prime(49))

    # 1.7 Разворот числа
    def test_reverse_1(self):
        self.assertEqual(tests_lb1.reverse_integer(123), 321)

    def test_reverse_2(self):
        self.assertEqual(tests_lb1.reverse_integer(-120), -21)

    def test_reverse_3(self):
        self.assertEqual(tests_lb1.reverse_integer(0), 0)

    def test_reverse_4(self):
        self.assertEqual(tests_lb1.reverse_integer(1534236469), 0)

    def test_reverse_5_type_error(self):
        with self.assertRaises(TypeError):
            tests_lb1.reverse_integer("123")

    def test_reverse_6_overflow(self):
        self.assertEqual(tests_lb1.reverse_integer(2**31), 0)
        self.assertEqual(tests_lb1.reverse_integer(-1534236469), 0)

    # 1.8 Римские числа
    def test_roman_1(self):
        self.assertEqual(tests_lb1.to_roman(1), "I")

    def test_roman_2(self):
        self.assertEqual(tests_lb1.to_roman(4), "IV")

    def test_roman_3(self):
        self.assertEqual(tests_lb1.to_roman(1994), "MCMXCIV")

    def test_roman_4(self):
        with self.assertRaises(ValueError):
            tests_lb1.to_roman(0)

    def test_roman_5_type_error(self):
        with self.assertRaises(TypeError):
            tests_lb1.to_roman("10")

    def test_roman_6_bounds(self):
        with self.assertRaises(ValueError):
            tests_lb1.to_roman(4000)
        self.assertEqual(tests_lb1.to_roman(3999), "MMMCMXCIX")


if __name__ == "__main__":
    unittest.main(verbosity=2)
