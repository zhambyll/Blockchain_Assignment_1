
from hash_function import sha256_artificial


def hash_transaction_artificial(transaction_artificial):
    return sha256_artificial(transaction_artificial)


def hash_pair_artificial(left_artificial, right_artificial):
    combined_artificial = left_artificial + right_artificial
    return sha256_artificial(combined_artificial)


def build_merkle_tree_artificial(transactions_artificial):
    if not transactions_artificial:
        return []

    hashes_artificial = []

    for transaction_artificial in transactions_artificial:
        hashes_artificial.append(
            hash_transaction_artificial(transaction_artificial)
        )

    levels_artificial = [hashes_artificial]

    while len(hashes_artificial) > 1:
        if len(hashes_artificial) % 2 != 0:
            hashes_artificial.append(hashes_artificial[-1])

        new_level_artificial = []

        for index_artificial in range(0, len(hashes_artificial), 2):
            parent_artificial = hash_pair_artificial(
                hashes_artificial[index_artificial],
                hashes_artificial[index_artificial + 1]
            )

            new_level_artificial.append(parent_artificial)

        hashes_artificial = new_level_artificial
        levels_artificial.append(hashes_artificial)

    return levels_artificial


def generate_merkle_proof_artificial(levels_artificial, transaction_index_artificial):
    if not levels_artificial:
        return []

    proof_artificial = []
    current_index_artificial = transaction_index_artificial

    if current_index_artificial < 0 or current_index_artificial >= len(levels_artificial[0]):
        return []

    for level_artificial in levels_artificial[:-1]:
        if current_index_artificial % 2 == 0:
            sibling_index_artificial = current_index_artificial + 1
            position_artificial = "right"
        else:
            sibling_index_artificial = current_index_artificial - 1
            position_artificial = "left"

        if sibling_index_artificial >= len(level_artificial):
            sibling_index_artificial = current_index_artificial

        proof_artificial.append({
            "hash": level_artificial[sibling_index_artificial],
            "position": position_artificial
        })

        current_index_artificial = current_index_artificial // 2

    return proof_artificial


def verify_merkle_proof_artificial(transaction_artificial, proof_artificial, merkle_root_artificial):
    current_hash_artificial = hash_transaction_artificial(
        transaction_artificial
    )

    for proof_item_artificial in proof_artificial:
        if proof_item_artificial["position"] == "left":
            current_hash_artificial = hash_pair_artificial(
                proof_item_artificial["hash"],
                current_hash_artificial
            )
        else:
            current_hash_artificial = hash_pair_artificial(
                current_hash_artificial,
                proof_item_artificial["hash"]
            )

    return current_hash_artificial == merkle_root_artificial


if __name__ == "__main__":
    transactions_artificial = [
        "Transaction A",
        "Transaction B",
        "Transaction C",
        "Transaction D"
    ]

    levels_artificial = build_merkle_tree_artificial(
        transactions_artificial
    )

    merkle_root_artificial = levels_artificial[-1][0]

    print("Merkle Root:", merkle_root_artificial)

    selected_transaction_artificial = "Transaction A"
    selected_index_artificial = 0

    proof_artificial = generate_merkle_proof_artificial(
        levels_artificial,
        selected_index_artificial
    )

    print()
    print("Selected transaction:", selected_transaction_artificial)
    print("Merkle Proof:")

    for proof_item_artificial in proof_artificial:
        print(proof_item_artificial)

    result_artificial = verify_merkle_proof_artificial(
        selected_transaction_artificial,
        proof_artificial,
        merkle_root_artificial
    )

    print()
    print("Proof verification:", result_artificial)
    fake_result_artificial = verify_merkle_proof_artificial(
    "Fake Transaction",
    proof_artificial,
    merkle_root_artificial
)
