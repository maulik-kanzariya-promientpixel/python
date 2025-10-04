import unittest
import main

class TestMain(unittest.TestCase):
    def test_sum(self):
        a = 5
        b = 10
        result = main.sum(a, b)
        self.assertEqual(result, 15)
    
    def test_sum_with_string_error(self):
        a="value"
        b=1
        self.assertRaises(TypeError,main.sum,"value",1)
    
    
    def test_string_concate(self):
        a="value"
        b="value"
        result = main.sum(a,b)
        self.assertEqual(result,"valuevalue")
