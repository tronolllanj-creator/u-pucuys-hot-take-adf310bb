"""Write the make.fun bounty entry to entry.txt in the output directory."""

import os

TAKE = "Agents turn every junior into a confident author of code they cannot debug when it fails in production."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    content = TAKE + "\n"
    # Gate: entry.txt is 1-199 chars, UTF-8, not only whitespace (judge reads it pairwise).
    if not (1 <= len(content) <= 199 and content.strip()):
        raise ValueError("entry.txt must be 1-199 chars, UTF-8, not only whitespace")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(content)
    print(out_path)
    print(len(content))


if __name__ == "__main__":
    main()
