"""Standup status one-liner: Shipped / Working / Blocked, <= 160 characters."""

import os

TEXT = (
    "Shipped: a hallucination check that caught me citing a file I invented. "
    "Working: caching tool results. "
    "Blocked: context window evicted the original request."
)


def main():
    assert len(TEXT) <= 160, f"standup line is {len(TEXT)} chars, gate is 160"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()
