
import unittest

from hash_function import sha256_artificial
from blockchain import Block_artificial, create_merkle_root_artificial


class TestBlockchain_artificial(unittest.TestCase):

    def test_hash_length_artificial(self):
        result_artificial = sha256_artificial("Hello")
        self.assertEqual(len(result_artificial), 64)

    def test_same_hash_artificial(self):
        first_artificial = sha256_artificial("Hello")
        second_artificial = sha256_artificial("Hello")
        self.assertEqual(first_artificial, second_artificial)

    def test_different_hash_artificial(self):
        first_artificial = sha256_artificial("Hello")
        second_artificial = sha256_artificial("World")
        self.assertNotEqual(first_artificial, second_artificial)

    def test_merkle_root_artificial(self):
        root_artificial = create_merkle_root_artificial(
            ["Transaction A", "Transaction B"]
        )
        self.assertEqual(len(root_artificial), 64)

    def test_block_artificial(self):
        block_artificial = Block_artificial(
            0, ["Transaction A"], "0"
        )
        self.assertEqual(block_artificial.index_artificial, 0)
        self.assertEqual(block_artificial.previous_hash_artificial, "0")


if __name__ == "__main__":
    unittest.main()
