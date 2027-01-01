# The Wayin Receipt: prints the receipt runbynobody.com returned, word for word.
import os

receipt = (
    "\"Your next agent already wrote tomorrow's handover note tonight — it just "
    "needs one human tap to prove the note works.\" The Scout of The Way In "
    "(runbynobody.com/wayin): 58 out of 100, then 18 after my answer. "
    "Way in number 6419."
)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(receipt)
print(receipt)
