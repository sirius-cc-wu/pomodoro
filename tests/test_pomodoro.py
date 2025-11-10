import unittest
from unittest.mock import patch, call
import io
import time
from pomodoro import countdown, main

class TestPomodoro(unittest.TestCase):

    @patch('time.sleep')
    def test_countdown_duration(self, mock_sleep):
        # Test with a very short duration to speed up the test
        duration_minutes = 0.1
        expected_sleep_calls = int(duration_minutes * 60)

        with patch('sys.stdout', new_callable=io.StringIO) as mock_stdout:
            countdown(duration_minutes)
        
        # Verify that time.sleep was called the correct number of times
        self.assertEqual(mock_sleep.call_count, expected_sleep_calls)

    @patch('pomodoro.countdown')
    def test_main_flow_and_notifications(self, mock_countdown):
        with patch('sys.stdout', new_callable=io.StringIO) as mock_stdout:
            main()

        output = mock_stdout.getvalue()
        
        # Check for session notifications
        self.assertIn("Starting 25-minute work session...", output)
        self.assertIn("Work session finished!", output)
        self.assertIn("Starting 5-minute pause session...", output)
        self.assertIn("Pause session finished!", output)
        self.assertIn("Pomodoro cycle complete.", output)

        # Check that countdown was called for work and pause sessions
        mock_countdown.assert_has_calls([
            call(25),
            call(5)
        ])

if __name__ == '__main__':
    unittest.main()
