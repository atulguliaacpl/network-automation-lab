
import unittest

from network_validator import (
    validate_ip,
    validate_subnet,
    is_private_ip,
    ip_belongs_to_subnet,
)


class TestNetworkValidator(unittest.TestCase):

    def test_valid_ip(self):
        self.assertEqual(
            validate_ip("192.168.1.10"),
            "192.168.1.10"
        )

    def test_invalid_ip(self):
        self.assertIsNone(validate_ip("999.999.1.1"))

    def test_valid_subnet(self):
        self.assertEqual(
            validate_subnet("192.168.1.10/24"),
            "192.168.1.0/24"
        )

    def test_private_ip(self):
        self.assertTrue(is_private_ip("192.168.1.10"))

    def test_ip_in_subnet(self):
        self.assertTrue(
            ip_belongs_to_subnet(
                "192.168.1.10",
                "192.168.1.0/24"
            )
        )

    def test_ip_outside_subnet(self):
        self.assertFalse(
            ip_belongs_to_subnet(
                "10.10.10.10",
                "192.168.1.0/24"
            )
        )


if __name__ == "__main__":
    unittest.main()
