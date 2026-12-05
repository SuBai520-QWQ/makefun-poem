import os

poem = """I still have the draft.
2 a.m., my thumb hovering over send,
the cursor blinking like a held breath.

"I miss you" — three words, too small
for the whole winter we stopped speaking,
too heavy for a screen already dark.

I typed it seven times, and seven times deleted it.
Each time the sentence learned a new way to lie:
"I hope you're well." "No hard feelings."
"Funny, I was just thinking of you."

None of them true. None of them sent.

Now it lives where unsent things go —
not gone, just folded into the quiet,
a letter with no address, still warm in my hand.
"""

os.makedirs("/output", exist_ok=True)
entry = open("/output/entry.txt", "w", encoding="utf-8")
entry.write(poem)
entry.close()
