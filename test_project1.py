import unittest
from project1 import *


class TestProject1(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        print('set up')
        cls.test_value_a = 10
        cls.test_value_b = 5

    @classmethod
    def tearDownClass(cls):
        print('tear down')
        del cls.test_value_a
        del cls.test_value_b

    def test_add(self):
        self.assertEqual(add(self.__class__.test_value_a, self.__class__.test_value_b),
                         (lambda x, y: x+y)(self.__class__.test_value_a, self.__class__.test_value_b))

    def test_subtract(self):
        self.assertEqual(subtract(self.__class__.test_value_a, self.__class__.test_value_b),
                         (lambda x, y: x-y)(self.__class__.test_value_a, self.__class__.test_value_b))
