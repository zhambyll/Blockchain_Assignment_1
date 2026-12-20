from hash_function import sha256_artificial
from blockchain import create_merkle_root_artificial, load_blockchain_artificial


def verify_block_artificial(block_artificial):
    required_fields_artificial = [
        "index",
        "timestamp",
        "transactions",
        "previous_hash",
        "merkle_root",
        "miner",
        "nonce",
        "difficulty",
        "block_hash"
    ]

    for field_artificial in required_fields_artificial:
        if field_artificial not in block_artificial:
            return False, "Missing field: " + field_artificial

    calculated_merkle_root_artificial = create_merkle_root_artificial(
        block_artificial["transactions"]
    )

    if calculated_merkle_root_artificial != block_artificial["merkle_root"]:
        return False, "Merkle Root is incorrect"

    block_data_artificial = (
        str(block_artificial["index"])
        + block_artificial["timestamp"]
        + block_artificial["previous_hash"]
        + block_artificial["merkle_root"]
        + block_artificial["miner"]
        + str(block_artificial["nonce"])
    )

    calculated_hash_artificial = sha256_artificial(
        block_data_artificial
    )

    if calculated_hash_artificial != block_artificial["block_hash"]:
        return False, "Block hash is incorrect"

    difficulty_artificial = block_artificial["difficulty"]

    if not isinstance(difficulty_artificial, int) or difficulty_artificial < 1:
        return False, "Invalid difficulty"

    target_artificial = "0" * difficulty_artificial

    if not calculated_hash_artificial.startswith(target_artificial):
        return False, "Proof of Work is invalid"

    return True, "Block is valid"


def verify_blockchain_artificial(blocks_artificial):
    if not blocks_artificial:
        return False, "Blockchain is empty"

    for index_artificial in range(len(blocks_artificial)):
        block_artificial = blocks_artificial[index_artificial]

        valid_artificial, message_artificial = verify_block_artificial(
            block_artificial
        )

        if not valid_artificial:
            return False, (
                "Block "
                + str(index_artificial)
                + ": "
                + message_artificial
            )

        if index_artificial == 0:
            if block_artificial["previous_hash"] != "0":
                return False, "Genesis block has an invalid previous hash"

        else:
            previous_block_artificial = blocks_artificial[
                index_artificial - 1
            ]

            if block_artificial["previous_hash"] != previous_block_artificial["block_hash"]:
                return False, (
                    "Block "
                    + str(index_artificial)
                    + ": Previous hash does not match"
                )

    return True, "All blocks are valid"


if __name__ == "__main__":
    blocks_artificial = load_blockchain_artificial()

    valid_artificial, message_artificial = verify_blockchain_artificial(
        blocks_artificial
    )

    print(message_artificial)
