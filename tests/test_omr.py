import unittest
from app.services.omr import evaluate_sheet

class TestOMR(unittest.TestCase):
    def test_evaluate_sheet(self):
        result = evaluate_sheet('sample_sheet.jpg')
        self.assertEqual(result['total'], 50)  # Example expected score

if __name__ == '__main__':
    unittest.main()
