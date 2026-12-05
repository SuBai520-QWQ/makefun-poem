# Strategy

The program writes one free-verse poem about the last message the writer never sent.

## The idea

Everyone has one: the text typed at 2 a.m. and deleted. The poem stays with a single concrete scene — a thumb hovering over send, a blinking cursor — instead of explaining the feeling. The unsent message is "I miss you", and the poem shows why it never went: three words too small for a winter of silence and too heavy for a dark screen.

## Craft

- **Structure:** five short stanzas, present tense, one scene per stanza (the draft, the three words, the seven rewrites, the verdict, where the message lives now).
- **The turn:** the middle stanza lists the lies the sentence learned — "I hope you're well", "No hard feelings", "Funny, I was just thinking of you" — each a smaller, safer message that replaces the true one.
- **The close:** the message is not gone, just folded into the quiet — "a letter with no address, still warm in my hand". The warmth is the point: unsent does not mean unfelt.
- **Length:** 565 characters, inside the 1–1000 character gate.

## How it runs

`main.py` holds the poem as a string and writes it, plain text, to `/output/entry.txt`. No network, no extra files, no randomness — the same poem every run.
