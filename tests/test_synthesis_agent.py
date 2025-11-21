import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

class TestSynthesisAgent(unittest.TestCase):
    def test_imports(self):
        import synthesis_agent
        self.assertTrue(hasattr(synthesis_agent, 'extract_pdf_text'))
        self.assertTrue(hasattr(synthesis_agent, 'mock_web_scrape'))
        self.assertTrue(hasattr(synthesis_agent, 'synthesize_sources'))

if __name__ == '__main__':
    unittest.main()
