import unittest
import sys
import os

# Add the project root to the Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

class TestApp(unittest.TestCase):

    def test_import_main_app(self):
        """
        Tests if the main application file can be imported without errors.
        """
        try:
            from app import main
        except ImportError as e:
            self.fail(f"Failed to import app.main: {e}")

if __name__ == '__main__':
    unittest.main()
