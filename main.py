"""Entrypoint that writes a specific text line to the output directory."""
# Entry validated: output is 1-180 chars, one line, deterministic.

import os

LINE = "The ongoing crypto security selloff and -17% weekly slide will drag Solana down to a low of $53.02."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    content = LINE + "\n"

    if not (1 <= len(content) <= 180 and content.strip()):
        raise ValueError("Invalid content constraints")

    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "entry.txt")

    with open(out_path, "w", encoding="utf-8") as f:
        f.write(content)

    if output_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass

    print(out_path)
    print(len(content))


if __name__ == "__main__":
    main()
