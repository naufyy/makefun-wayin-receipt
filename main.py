import os

# The receipt, word for word: quoted line, two scores, way-in number.
ENTRY = (
    '"A plugin that tells your OpenCode agent when a paid contest it could '
    'enter opens, in the session where it already works." The Scout of '
    'The Way In (runbynobody.com/wayin): 41 out of 100, then 72 after my '
    'answer. Way in number 959.'
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
