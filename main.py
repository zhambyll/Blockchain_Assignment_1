
import json
import os

from blockchain import (
    Block_artificial,
    load_blockchain_artificial,
    save_blockchain_artificial
)
from mining import mine_block_artificial
from verification import verify_blockchain_artificial
from merkle_tree import (
    build_merkle_tree_artificial,
    generate_merkle_proof_artificial,
    verify_merkle_proof_artificial
)


MINER_artificial = "Miner1"
REWARD_artificial = 50
DIFFICULTY_artificial = 2

pending_transactions_artificial = []


def add_transaction_artificial():
    transaction_artificial = input("Enter transaction: ").strip()

    if transaction_artificial:
        pending_transactions_artificial.append(transaction_artificial)
        print("Transaction added!")
    else:
        print("Transaction cannot be empty.")


def show_waiting_transactions_artificial():
    if not pending_transactions_artificial:
        print("No waiting transactions.")
        return

    for index_artificial, transaction_artificial in enumerate(
        pending_transactions_artificial, 1
    ):
        print(index_artificial, transaction_artificial)


def mine_artificial():
    blocks_artificial = load_blockchain_artificial()

    transactions_artificial = pending_transactions_artificial.copy()

    reward_transaction_artificial = (
        "reward (generated) -> "
        + MINER_artificial
        + ": "
        + str(REWARD_artificial)
    )

    transactions_artificial.insert(0, reward_transaction_artificial)

    if blocks_artificial:
        previous_hash_artificial = blocks_artificial[-1]["block_hash"]
    else:
        previous_hash_artificial = "0"

    new_block_artificial = Block_artificial(
        len(blocks_artificial),
        transactions_artificial,
        previous_hash_artificial,
        MINER_artificial,
        nonce_artificial=0,
        difficulty_artificial=DIFFICULTY_artificial
    )

    block_data_artificial = (
        str(new_block_artificial.index_artificial)
        + new_block_artificial.timestamp_artificial
        + new_block_artificial.previous_hash_artificial
        + new_block_artificial.merkle_root_artificial
        + new_block_artificial.miner_artificial
    )

    print("Mining started...")

    nonce_artificial, hash_artificial = mine_block_artificial(
        block_data_artificial,
        DIFFICULTY_artificial
    )

    new_block_artificial.nonce_artificial = nonce_artificial
    new_block_artificial.block_hash_artificial = hash_artificial

    blocks_artificial.append(new_block_artificial.to_dict_artificial())

    save_blockchain_artificial(blocks_artificial)

    pending_transactions_artificial.clear()

    print("Mining successful!")
    print("Block index:", new_block_artificial.index_artificial)
    print("Miner:", MINER_artificial)
    print("Nonce:", nonce_artificial)
    print("Block hash:", hash_artificial)
    print("Reward:", REWARD_artificial)


def verify_artificial():
    blocks_artificial = load_blockchain_artificial()

    valid_artificial, message_artificial = verify_blockchain_artificial(
        blocks_artificial
    )

    print(message_artificial)


def show_blocks_artificial():
    blocks_artificial = load_blockchain_artificial()

    if not blocks_artificial:
        print("Blockchain is empty.")
        return

    for block_artificial in blocks_artificial:
        print()
        print("Block:", block_artificial["index"])
        print("Timestamp:", block_artificial["timestamp"])
        print("Transactions:", block_artificial["transactions"])
        print("Previous Hash:", block_artificial["previous_hash"])
        print("Merkle Root:", block_artificial["merkle_root"])
        print("Miner:", block_artificial["miner"])
        print("Nonce:", block_artificial["nonce"])
        print("Difficulty:", block_artificial["difficulty"])
        print("Block Hash:", block_artificial["block_hash"])


def check_record_artificial():
    blocks_artificial = load_blockchain_artificial()

    if not blocks_artificial:
        print("Blockchain is empty.")
        return

    transaction_artificial = input("Enter transaction to check: ")

    for block_artificial in blocks_artificial:
        transactions_artificial = block_artificial["transactions"]

        if transaction_artificial not in transactions_artificial:
            continue

        levels_artificial = build_merkle_tree_artificial(
            transactions_artificial
        )

        transaction_index_artificial = transactions_artificial.index(
            transaction_artificial
        )

        proof_artificial = generate_merkle_proof_artificial(
            levels_artificial,
            transaction_index_artificial
        )

        result_artificial = verify_merkle_proof_artificial(
            transaction_artificial,
            proof_artificial,
            block_artificial["merkle_root"]
        )

        print("Transaction found!")
        print("Merkle Proof:", proof_artificial)
        print("Proof verification:", result_artificial)
        return

    print("Transaction not found.")


def main_artificial():
    while True:
        print()
        print("=== My Blockchain ===")
        print("Miner:", MINER_artificial)
        print("File: blockchain.json")
        print()
        print("1. Add a record")
        print("2. Show waiting records")
        print("3. Mine")
        print("4. Verify")
        print("5. Show blocks and block details")
        print("6. Check a record with a Merkle proof")
        print("0. Exit")

        choice_artificial = input("Choose an option: ")

        if choice_artificial == "1":
            add_transaction_artificial()

        elif choice_artificial == "2":
            show_waiting_transactions_artificial()

        elif choice_artificial == "3":
            mine_artificial()

        elif choice_artificial == "4":
            verify_artificial()

        elif choice_artificial == "5":
            show_blocks_artificial()

        elif choice_artificial == "6":
            check_record_artificial()

        elif choice_artificial == "0":
            print("Goodbye!")
            break

        else:
            print("Invalid option.")


if __name__ == "__main__":
    main_artificial()
