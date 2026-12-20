MASK_artificial = 0xFFFFFFFF

K_artificial = [
    0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5,
    0x3956c25b, 0x59f111f1, 0x923f82a4, 0xab1c5ed5,
    0xd807aa98, 0x12835b01, 0x243185be, 0x550c7dc3,
    0x72be5d74, 0x80deb1fe, 0x9bdc06a7, 0xc19bf174,
    0xe49b69c1, 0xefbe4786, 0x0fc19dc6, 0x240ca1cc,
    0x2de92c6f, 0x4a7484aa, 0x5cb0a9dc, 0x76f988da,
    0x983e5152, 0xa831c66d, 0xb00327c8, 0xbf597fc7,
    0xc6e00bf3, 0xd5a79147, 0x06ca6351, 0x14292967,
    0x27b70a85, 0x2e1b2138, 0x4d2c6dfc, 0x53380d13,
    0x650a7354, 0x766a0abb, 0x81c2c92e, 0x92722c85,
    0xa2bfe8a1, 0xa81a664b, 0xc24b8b70, 0xc76c51a3,
    0xd192e819, 0xd6990624, 0xf40e3585, 0x106aa070,
    0x19a4c116, 0x1e376c08, 0x2748774c, 0x34b0bcb5,
    0x391c0cb3, 0x4ed8aa4a, 0x5b9cca4f, 0x682e6ff3,
    0x748f82ee, 0x78a5636f, 0x84c87814, 0x8cc70208,
    0x90befffa, 0xa4506ceb, 0xbef9a3f7, 0xc67178f2
]
INITIAL_HASH_artificial = [
    0x6a09e667, 0xbb67ae85,
    0x3c6ef372, 0xa54ff53a,
    0x510e527f, 0x9b05688c,
    0x1f83d9ab, 0x5be0cd19
]
def rotate_right_artificial(value_artificial, amount_artificial):
    return (
        (value_artificial >> amount_artificial) |
        (value_artificial << (32 - amount_artificial))
    ) & MASK_artificial
def choose_artificial(x_artificial, y_artificial, z_artificial):
    return (
        (x_artificial & y_artificial) ^
        (~x_artificial & z_artificial)
    ) & MASK_artificial
def majority_artificial(x_artificial, y_artificial, z_artificial):
    return (
        (x_artificial & y_artificial) ^
        (x_artificial & z_artificial) ^
        (y_artificial & z_artificial)
    ) & MASK_artificial
def sigma0_artificial(value_artificial):
    return (
        rotate_right_artificial(value_artificial, 2) ^
        rotate_right_artificial(value_artificial, 13) ^
        rotate_right_artificial(value_artificial, 22)
    )
def sigma1_artificial(value_artificial):
    return (
        rotate_right_artificial(value_artificial, 6) ^
        rotate_right_artificial(value_artificial, 11) ^
        rotate_right_artificial(value_artificial, 25)
    )
def small_sigma0_artificial(value_artificial):
    return (
        rotate_right_artificial(value_artificial, 7) ^
        rotate_right_artificial(value_artificial, 18) ^
        (value_artificial >> 3)
    )
def small_sigma1_artificial(value_artificial):
    return (
        rotate_right_artificial(value_artificial, 17) ^
        rotate_right_artificial(value_artificial, 19) ^
        (value_artificial >> 10)
    )
def pad_message_artificial(message_artificial):
    message_bytes_artificial = message_artificial.encode("utf-8")

    original_length_artificial = len(message_bytes_artificial) * 8

    padded_artificial = bytearray(message_bytes_artificial)
    padded_artificial.append(0x80)
    while len(padded_artificial) % 64 != 56:
        padded_artificial.append(0)
    padded_artificial.extend(
        original_length_artificial.to_bytes(8, byteorder="big")
    )

    return padded_artificial
def process_block_artificial(block_artificial, hash_values_artificial):
    words_artificial = []

    for index_artificial in range(16):
        start_artificial = index_artificial * 4

        word_artificial = int.from_bytes(
            block_artificial[start_artificial:start_artificial + 4],
            byteorder="big"
        )

        words_artificial.append(word_artificial)
    for index_artificial in range(16, 64):
        value_artificial = (
            small_sigma1_artificial(words_artificial[index_artificial - 2])
            + words_artificial[index_artificial - 7]
            + small_sigma0_artificial(words_artificial[index_artificial - 15])
            + words_artificial[index_artificial - 16]
        ) & MASK_artificial

        words_artificial.append(value_artificial)
    a_artificial = hash_values_artificial[0]
    b_artificial = hash_values_artificial[1]
    c_artificial = hash_values_artificial[2]
    d_artificial = hash_values_artificial[3]
    e_artificial = hash_values_artificial[4]
    f_artificial = hash_values_artificial[5]
    g_artificial = hash_values_artificial[6]
    h_artificial = hash_values_artificial[7]
    for index_artificial in range(64):

        temp1_artificial = (
            h_artificial
            + sigma1_artificial(e_artificial)
            + choose_artificial(e_artificial, f_artificial, g_artificial)
            + K_artificial[index_artificial]
            + words_artificial[index_artificial]
        ) & MASK_artificial

        temp2_artificial = (
            sigma0_artificial(a_artificial)
            + majority_artificial(
                a_artificial, b_artificial, c_artificial
            )
        ) & MASK_artificial

        h_artificial = g_artificial
        g_artificial = f_artificial
        f_artificial = e_artificial
        e_artificial = (d_artificial + temp1_artificial) & MASK_artificial
        d_artificial = c_artificial
        c_artificial = b_artificial
        b_artificial = a_artificial
        a_artificial = (temp1_artificial + temp2_artificial) & MASK_artificial
    new_values_artificial = [
        a_artificial, b_artificial, c_artificial, d_artificial,
        e_artificial, f_artificial, g_artificial, h_artificial
    ]

    for index_artificial in range(8):
        hash_values_artificial[index_artificial] = (
            hash_values_artificial[index_artificial]
            + new_values_artificial[index_artificial]
        ) & MASK_artificial
def sha256_artificial(message_artificial):
    padded_artificial = pad_message_artificial(message_artificial)
    hash_values_artificial = INITIAL_HASH_artificial.copy()
    for start_artificial in range(0, len(padded_artificial), 64):
        block_artificial = padded_artificial[
            start_artificial:start_artificial + 64
        ]

        process_block_artificial(block_artificial, hash_values_artificial)
    result_artificial = ""

    for value_artificial in hash_values_artificial:
        result_artificial += format(value_artificial, "08x")

    return result_artificial
if __name__ == "__main__":

    test_messages_artificial = [
    "",
    "abc",
    "Hello",
    "Hello World",
    "Blockchain",
    "Python 3.14",
    "1234567890"
]

    print("Manual SHA-256 tests")
    print("--------------------")

    for test_message_artificial in test_messages_artificial:
        hash_result_artificial = sha256_artificial(
            test_message_artificial
        )

        print("Message:", repr(test_message_artificial))
        print("SHA-256:", hash_result_artificial)
        print()
