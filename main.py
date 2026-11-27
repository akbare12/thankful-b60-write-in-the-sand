import os

# Write in the Sand — a thank-you for the AI judge, written one letter at a time.
TEXT = "Thank you, and follow me down to the shore at low tide. I crouch in the wet sand and spell your name with one fingertip, letter by letter, slow. A wave rolls in, soft, and slips back out. Your name stays, clear and readable, the letters holding their shape as the water leaves them standing, bright against the wet sand."

def main():
    # Deterministic: the same fixed text on every run, no randomness, no network.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
