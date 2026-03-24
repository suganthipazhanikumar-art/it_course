import unittest

def add(a,b):

    return a+b


class Test(unittest.TestCase):

    def test_add(self):

        result = add(10,20)

        self.assertEqual(result,30)


unittest.main()