import unittest

from fastapi.testclient import TestClient

from app.main import app


class TestNumbersRoute(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.client = TestClient(app)

    def test_exact_count(self):
        res = self.client.post(
            '/numbers/solve',
            json={'bricks': [25, 50, 7, 8, 3, 1], 'target': 952},
        )
        self.assertEqual(res.status_code, 200)
        body = res.json()
        self.assertEqual(body['result'], 952)
        self.assertEqual(len(body['operations']), 4)

    def test_closest_count(self):
        res = self.client.post(
            '/numbers/solve',
            json={'bricks': [25, 50, 75, 100, 4, 6], 'target': 853},
        )
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.json()['result'], 854)

    def test_wrong_brick_count(self):
        res = self.client.post(
            '/numbers/solve',
            json={'bricks': [25, 50, 7, 8, 3], 'target': 952},
        )
        self.assertEqual(res.status_code, 422)

    def test_null_brick(self):
        res = self.client.post(
            '/numbers/solve',
            json={'bricks': [25, 50, 7, 8, 3, 0], 'target': 952},
        )
        self.assertEqual(res.status_code, 422)


class TestLettersRoute(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.client = TestClient(app)

    def test_best_words(self):
        res = self.client.post('/letters/solve', json={'letters': 'esarintulo'})
        self.assertEqual(res.status_code, 200)
        body = res.json()
        self.assertEqual(body['length'], 9)
        self.assertIn('isolateur', body['words'])

    def test_wrong_letter_count(self):
        res = self.client.post('/letters/solve', json={'letters': 'esarintul'})
        self.assertEqual(res.status_code, 422)

    def test_non_alphabetic_letters(self):
        res = self.client.post('/letters/solve', json={'letters': 'esarintul.'})
        self.assertEqual(res.status_code, 422)


if __name__ == '__main__':
    unittest.main()
