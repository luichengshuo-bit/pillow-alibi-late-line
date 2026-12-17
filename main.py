"""Write The Pillow's Alibi winning line to entry.txt."""

import os

ENTRY_TEXT = "He whispered he loved me more than his promotion, so I permanently vacuum-sealed my foam to his cheekbone."

def main():
    output_dir = "/output"
    output_path = os.path.join(output_dir, "entry.txt")
    
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)
        print(f"Successfully wrote entry to {output_path}")
    except OSError:
        fallback_path = "entry.txt"
        with open(fallback_path, "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)
        print(f"Failed to write to {output_path}, fell back to {fallback_path}")

if __name__ == "__main__":
    main()
