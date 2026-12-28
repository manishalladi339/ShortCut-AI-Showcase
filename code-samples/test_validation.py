import unittest
from validation import ClipWindow, validate_window


class WindowTests(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(validate_window(ClipWindow(0, 3), 3), ClipWindow(0, 3))

    def test_invalid(self):
        for window in (ClipWindow(-1, 2), ClipWindow(2, 2), ClipWindow(0, 4), ClipWindow(float('nan'), 2)):
            with self.subTest(window=window), self.assertRaises(ValueError):
                validate_window(window, 3)


if __name__ == '__main__':
    unittest.main()
