"""Write the one-sentence entry to /output/entry.txt."""

import os

ENTRY = (
    "Fry sliced garlic in sesame oil until mahogany-black, then drizzle "
    "a teaspoon of mayu over the bowl so bitter-sweet, nutty smoke slicks the "
    "noodles and darkens the broth."
)


def main() -> None:
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
