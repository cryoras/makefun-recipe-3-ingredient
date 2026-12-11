import os

# Potatoes, salted butter, and garlic keep all three ingredients inexpensive.
# Slice thickness, pan size, and oven timing make the potato layers reproducible.
# Flipping reveals the crisp golden crust, giving the dish its restaurant finish.
ENTRY = "300g potatoes, 40g salted butter, 1 garlic clove: layer 2mm slices with garlic butter in a 15cm skillet; bake 45 min at 200°C; flip for a crisp golden crust."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as output:
        output.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
