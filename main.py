import os

LINE = "Sorry I'm late, love — your smart lock wouldn't take 'nice list' for a code, so I knocked like a mortal."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
    fh.write(LINE + "\n")
