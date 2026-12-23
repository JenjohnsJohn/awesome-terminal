import unittest,app
class Tests(unittest.TestCase):
    def test_wrap(self):
        self.assertEqual(app.wrap("one two three four",7),["one two","three","four"])
        self.assertEqual(app.wrap("",5),[])
        with self.assertRaises(ValueError):app.wrap("longword",4)
if __name__=="__main__":unittest.main()
