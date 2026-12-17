#!/usr/bin/env python3
import os
import sys

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    
    entry_text = "I installed a dependency to serve as my alibi for a 3 AM `rm -rf node_modules` incident, and now it testifies in court that I was 'just auditing supply chains' while the git history burns.\n"
    
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(entry_text)

if __name__ == "__main__":
    main()