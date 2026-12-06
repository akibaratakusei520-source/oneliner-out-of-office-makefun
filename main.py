"""Entry for make.fun's "Out of Office, Out of Patience".

The whole entry is one line, written to /output/entry.txt where the
sealed scorer and the model judge read it (limit: 1 to 160 characters):

    Thank you for your email. I am out of office after 10,000 absurd prompts. Your request is number 10,001 in the queue. Expected response time: never.

One joke, no scaffolding: the program exists only to put that sentence
in the file, byte for byte, every run. Polite corporate opening, then
the snap lands on the last word.
"""
import os

# The line is assembled from its three beats — the polite corporate
# opening, the absurd queue number, and the deadpan closing verdict —
# joined so the entry reads as one sentence, byte for byte, every run.
LINE = (
    "Thank you for your email. I am out of office after 10,000 absurd prompts. "
    "Your request is number 10,001 in the queue. "
    "Expected response time: never."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    # make.fun collects outputs as another user: leave the file world-readable
    os.chmod(os.path.join(out_dir, "entry.txt"), 0o644)


if __name__ == "__main__":
    main()

# revised for make.fun submission — the sentence itself is unchanged;
# only its assembly is spelled out, so the joke lands exactly as written
