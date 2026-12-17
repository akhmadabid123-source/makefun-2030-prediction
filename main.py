"""One-line 2030 prediction: the smart house that knows your walk
still makes you rotate your password. Deterministic, no network."""

import os

ENTRY = (
    "In 2030, my house will recognise my face, my voice and my walk, "
    "then still make me change my password every 90 days because "
    "security is security."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
