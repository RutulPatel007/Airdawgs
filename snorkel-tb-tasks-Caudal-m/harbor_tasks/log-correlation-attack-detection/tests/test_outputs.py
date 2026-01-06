# from pathlib import Path


# def test_hello_file_exists():
#     """Test that hello.txt file exists in the current directory."""
#     hello_path = Path("/app/hello.txt")

#     assert hello_path.exists(), f"File {hello_path} does not exist"


# def test_hello_file_content():
#     """Test that hello.txt contains exactly 'Hello, world!'. Spaces and newlines are allowed."""
#     hello_path = Path("/app/hello.txt")

#     assert hello_path.read_text().strip() == "Hello, world!", (
#         f"Expected 'Hello, world!' but got '{hello_path.read_text().strip()}'"
#     )


import json
import unittest
import os

class TestSuspiciousIPs(unittest.TestCase):
    def test_json_structure(self):
        """Validates that the output is a valid JSON list."""
        if not os.path.exists("suspicious_ips.json"):
            self.fail("suspicious_ips.json was not found.")
            
        try:
            with open("suspicious_ips.json", "r") as f:
                data = json.load(f)
            self.assertIsInstance(data, list, "Output must be a JSON list")
        except json.JSONDecodeError:
            self.fail("suspicious_ips.json is not valid JSON")

    def test_correct_identification(self):
        """Checks if the specific guilty IPs were found and the edge case ignored."""
        with open("suspicious_ips.json", "r") as f:
            data = json.load(f)
        
        # Ground Truth based on seed=42
        expected = ["10.0.0.50", "192.168.1.100"]
        edge_case = "10.0.0.99" 
        
        self.assertEqual(data, expected, f"Expected {expected}, but got {data}")
        self.assertNotIn(edge_case, data, "Agent failed logic check: Flagged an IP that was too slow.")

if __name__ == '__main__':
    unittest.main()