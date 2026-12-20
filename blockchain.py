
import json
import os
from datetime import datetime

from hash_function import sha256_artificial


BLOCKCHAIN_FILE_artificial = "blockchain.json"


def create_merkle_root_artificial(transactions_artificial):
    if not transactions_artificial:
        return sha256_artificial("")

    hashes_artificial = []

    for transaction_artificial in transactions_artificial:
        hashes_artificial.append(
            sha256_artificial(transaction_artificial)
        )

    while len(hashes_artificial) > 1:
        if len(hashes_artificial) % 2 != 0:
            hashes_artificial.append(hashes_artificial[-1])

        new_level_artificial = []

        for index_artificial in range(0, len(hashes_artificial), 2):
            combined_artificial = (
                hashes_artificial[index_artificial]
                + hashes_artificial[index_artificial + 1]
            )

            new_level_artificial.append(
                sha256_artificial(combined_artificial)
            )

        hashes_artificial = new_level_artificial

    return hashes_artificial[0]


class Block_artificial:

    def __init__(
        self,
        index_artificial,
        transactions_artificial,
        previous_hash_artificial,
        miner_artificial="Miner1",
        timestamp_artificial=None,
        nonce_artificial=0,
        difficulty_artificial=2
    ):
        self.index_artificial = index_artificial
        self.timestamp_artificial = (
            timestamp_artificial
            if timestamp_artificial is not None
            else datetime.now().isoformat(timespec="seconds")
        )
        self.transactions_artificial = transactions_artificial
        self.previous_hash_artificial = previous_hash_artificial
        self.merkle_root_artificial = create_merkle_root_artificial(
            transactions_artificial
        )
        self.miner_artificial = miner_artificial
        self.nonce_artificial = nonce_artificial
        self.difficulty_artificial = difficulty_artificial
        self.block_hash_artificial = self.calculate_hash_artificial()

    def get_header_data_artificial(self):
        return (
            str(self.index_artificial)
            + self.timestamp_artificial
            + self.previous_hash_artificial
            + self.merkle_root_artificial
            + self.miner_artificial
            + str(self.nonce_artificial)
        )

    def calculate_hash_artificial(self):
        header_data_artificial = self.get_header_data_artificial()
        return sha256_artificial(header_data_artificial)

    def to_dict_artificial(self):
        return {
            "index": self.index_artificial,
            "timestamp": self.timestamp_artificial,
            "transactions": self.transactions_artificial,
            "previous_hash": self.previous_hash_artificial,
            "merkle_root": self.merkle_root_artificial,
            "miner": self.miner_artificial,
            "nonce": self.nonce_artificial,
            "difficulty": self.difficulty_artificial,
            "block_hash": self.block_hash_artificial
        }


def save_blockchain_artificial(blocks_artificial):
    blockchain_data_artificial = []

    for block_artificial in blocks_artificial:
        if isinstance(block_artificial, Block_artificial):
            blockchain_data_artificial.append(
                block_artificial.to_dict_artificial()
            )
        else:
            blockchain_data_artificial.append(block_artificial)

    with open(
        BLOCKCHAIN_FILE_artificial,
        "w",
        encoding="utf-8"
    ) as file_artificial:
        json.dump(
            blockchain_data_artificial,
            file_artificial,
            indent=4
        )


def load_blockchain_artificial():
    if not os.path.exists(BLOCKCHAIN_FILE_artificial):
        return []

    with open(
        BLOCKCHAIN_FILE_artificial,
        "r",
        encoding="utf-8"
    ) as file_artificial:
        return json.load(file_artificial)


if __name__ == "__main__":
    first_block_artificial = Block_artificial(
        0,
        ["Genesis transaction"],
        "0",
        "Miner1"
    )

    print("Block created successfully!")
    print("Index:", first_block_artificial.index_artificial)
    print("Timestamp:", first_block_artificial.timestamp_artificial)
    print("Transactions:", first_block_artificial.transactions_artificial)
    print("Previous Hash:", first_block_artificial.previous_hash_artificial)
    print("Merkle Root:", first_block_artificial.merkle_root_artificial)
    print("Miner:", first_block_artificial.miner_artificial)
    print("Nonce:", first_block_artificial.nonce_artificial)
    print("Difficulty:", first_block_artificial.difficulty_artificial)
    print("Block Hash:", first_block_artificial.block_hash_artificial)
