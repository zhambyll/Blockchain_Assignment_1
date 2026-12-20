
from hash_function import sha256_artificial


def mine_block_artificial(block_data_artificial, difficulty_artificial=2):
    nonce_artificial = 0
    target_artificial = "0" * difficulty_artificial

    while True:
        mining_data_artificial = (
            block_data_artificial + str(nonce_artificial)
        )

        hash_artificial = sha256_artificial(
            mining_data_artificial
        )

        if hash_artificial.startswith(target_artificial):
            return nonce_artificial, hash_artificial

        nonce_artificial += 1


if __name__ == "__main__":
    block_data_artificial = "My first mined block"
    difficulty_artificial = 2

    nonce_artificial, hash_artificial = mine_block_artificial(
        block_data_artificial,
        difficulty_artificial
    )

    print("Mining successful!")
    print("Block data:", block_data_artificial)
    print("Difficulty:", difficulty_artificial)
    print("Nonce:", nonce_artificial)
    print("Block hash:", hash_artificial)
