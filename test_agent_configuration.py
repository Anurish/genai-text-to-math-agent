import os
import unittest
from unittest.mock import patch

from task2_math_agent import build_agent


class AgentConfigurationTests(unittest.TestCase):
    def test_missing_groq_key_has_actionable_error(self):
        with patch.dict(os.environ, {'GROQ_API_KEY': ''}, clear=True):
            with self.assertRaisesRegex(ValueError, 'GROQ_API_KEY'):
                build_agent()


if __name__ == '__main__':
    unittest.main()
