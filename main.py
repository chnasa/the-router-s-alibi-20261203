# The Router's Alibi: a deterministic one-line program. It writes exactly
# one line of 130 characters to the output file, with no trailing newline.
import os

LINE = "Sorry I cut you off mid-proposal — eleven devices were riding my one bar, and the fridge chose that exact second to update itself."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
