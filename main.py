"""An unpopular food opinion for the dinner table.

One plain-text sentence, capped at 180 characters, that
could spark an argument at any dinner table.
"""


def line():
    """Return the dinner-table argument line."""
    # The real crime is never the pineapple. It is always the steak.
    # Say it at the table and watch the room split into two camps.
    return (
        "Pineapple on pizza isn't the crime — the crime is ordering "
        "a well-done steak and then asking for ketchup."
    )


def main():
    """Print the entry line."""
    print(line())


if __name__ == "__main__":
    main()
