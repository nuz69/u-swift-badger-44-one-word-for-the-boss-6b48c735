"""Defines the winning word 'Quickquestion'—the universal corporate trap
preceding an unsolicited one-hour monologue that derails your afternoon.
"""

import os

def main():
    # The word that describes the boss who says "quick question" then talks for an hour.
    word = "Quickquestion"
    
    # Target directory from environment variable or default
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_path = os.path.join(output_dir, "entry.txt")
    
    # Ensure directory exists
    if not os.path.exists(output_dir):
        try:
            os.makedirs(output_dir, exist_ok=True)
        except OSError:
            # Fallback if we can't create the directory (e.g. permission error in /output)
            pass
            
    # Write the word to the file with no trailing newline
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(word)

if __name__ == "__main__":
    main()
