import os


def solve(data):
    total = 0
    for token in data.split():
        # Parity is decided by the final decimal digit.  Skipping odd
        # tokens avoids converting potentially thousand-digit odd values
        # that cannot contribute to the answer.
        if token[-1:] in (b"0", b"2", b"4", b"6", b"8"):
            value = int(token)
            total += value * value
    return total


def main():
    input_dir = os.environ.get("EVEN_SQUARE_INPUT_DIR", "/input")
    output_dir = os.environ.get("EVEN_SQUARE_OUTPUT_DIR", "/output")

    os.makedirs(output_dir, exist_ok=True)

    for name in sorted(os.listdir(input_dir)):
        if not name.endswith(".in"):
            continue
        input_path = os.path.join(input_dir, name)
        if not os.path.isfile(input_path):
            continue
        with open(input_path, "rb") as source:
            answer = solve(source.read())
        output_path = os.path.join(output_dir, name[:-3] + ".out")
        with open(output_path, "wb") as destination:
            destination.write(str(answer).encode("ascii"))
            destination.write(b"\n")


if __name__ == "__main__":
    main()
