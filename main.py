"""Write the one-line grilled cheese recipe to entry.txt."""

import os

RECIPE = (
    "Layer grated aged cheddar and mozzarella edge-to-edge on thick "
    "sourdough, mayo the outsides thinly, cook low in a dry skillet "
    "4 minutes a side, and fry loose cheddar around it into a lace skirt."
)


def check_gate(recipe):
    """Refuse to ship a line the sealed scorer would reject.

    The gate is UTF-8 text of 1 to 200 characters, not only whitespace,
    and the brief asks for exactly one sentence on one line: a single
    full stop, at the end, with no line breaks anywhere.
    """
    if not 1 <= len(recipe) <= 200:
        raise ValueError(f"recipe is {len(recipe)} characters, gate is 1-200")
    if not recipe.strip():
        raise ValueError("recipe is only whitespace")
    if "\n" in recipe or "\r" in recipe:
        raise ValueError("recipe must stay on one line")
    if not recipe.endswith(".") or recipe.count(".") != 1:
        raise ValueError("recipe must be one sentence ending in a full stop")
    recipe.encode("utf-8")  # raises if the text cannot be encoded


def main():
    check_gate(RECIPE)
    payload = (RECIPE + "\n").encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(payload)
    # The judge must be able to read the file whatever the umask was.
    os.chmod(path, 0o644)
    # Read back what actually landed on disk: a silent short write would
    # hand the judge nothing, so verify the exact bytes before exiting.
    with open(path, "rb") as fh:
        written = fh.read()
    if written != payload:
        raise IOError(f"entry.txt holds {written!r}, expected {payload!r}")


if __name__ == "__main__":
    main()
