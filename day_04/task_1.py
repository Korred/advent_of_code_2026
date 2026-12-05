with open("input.txt", "r") as f:
    barcodes = f.read().splitlines()


def get_shortest_instruction(barcode):
    barcode = barcode.strip("?")
    # For each possible pattern length, check for each slot (position modulo pattern length) if all non-wildcard chars are the same
    for pattern_length in range(1, len(barcode) + 1):
        if all(
            len(set(barcode[slot::pattern_length]) - {"?"}) <= 1
            for slot in range(pattern_length)
        ):
            return pattern_length

    # An empty barcode or one containing only wildcards needs one instruction
    return 1


required_instructions = sum(get_shortest_instruction(code) for code in barcodes)
print(f"Part 1: {required_instructions}")
