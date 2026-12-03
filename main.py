import os

ENTRY = (
    "Count, you've outlived forty insurers and filed zero claims in six "
    "centuries. Life insurance from $2 a month \u2014 payable in the "
    "unlikely event that you ever, somehow, die."
)


def main():
    # Gate self-check (mirrors RULES.txt): UTF-8 text, 1-199 characters,
    # not only white space.
    assert 1 <= len(ENTRY) <= 199, "entry length out of gate"
    assert ENTRY.strip(), "entry is only white space"
    assert ENTRY.encode("utf-8").decode("utf-8") == ENTRY, "not clean UTF-8"

    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    payload = (ENTRY + "\n").encode("utf-8")
    with open(path, "wb") as f:
        f.write(payload)

    # Read back and confirm the bytes on disk are exactly what was written.
    with open(path, "rb") as f:
        assert f.read() == payload, "read-back mismatch"


if __name__ == "__main__":
    main()
