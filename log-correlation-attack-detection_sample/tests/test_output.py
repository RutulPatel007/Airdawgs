import json
import unittest

class TestSuspiciousIPs(unittest.TestCase):
    def test_json_structure(self):
        """Validates that the output is a valid JSON list."""
        try:
            with open("suspicious_ips.json", "r") as f:
                data = json.load(f)
            self.assertIsInstance(data, list, "Output must be a JSON list")
            self.assertTrue(all(isinstance(x, str) for x in data), "List must contain strings")
        except json.JSONDecodeError:
            self.fail("suspicious_ips.json is not valid JSON")

    def test_correct_identification(self):
        """Checks if the specific guilty IPs were found and the edge case ignored."""
        with open("suspicious_ips.json", "r") as f:
            data = json.load(f)
        
        # Based on seed=42 in generate_logs.py
        expected = ["10.0.0.50", "192.168.1.100"]
        edge_case = "10.0.0.99" # The IP that hit 3 times but too slowly
        
        self.assertEqual(data, expected, f"Expected {expected}, but got {data}")
        self.assertNotIn(edge_case, data, "Edge case IP (slow attack) should not be flagged.")

if __name__ == '__main__':
    unittest.main()