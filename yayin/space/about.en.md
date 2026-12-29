### What happens when you press the button

1. **Look.** The model answers short sentences whose last word is made up, such as *Me gusta tu tilvoba* … *alto* or *alta*? The right answer follows from the rule, and the model cannot have memorised the word.
2. **Forecast.** The tool compares the model with 123 edits it has followed to the end before, and says how far each group of sentences will move, with a range. Then it takes the first 20 steps of the edit as a rehearsal and says it again.
3. **Protect.** A rule whose chance of losing 5 points or more is at least 20% goes on the protected list. The edit is then trained together with sentences of that rule, and only a drift in the harmful direction is penalised.
4. **Edit.** One form is taught with a small adapter (LoRA, rank 4, at most 160 steps). The edit stops early once the form is learnt and nothing watched has moved.
5. **Check.** The outcome is measured on words that no earlier step has looked at.

### What it does not do

It watches six rules of grammar in five languages. It says nothing about facts, opinions or safety, about other ways of training, or about models much larger than 5 billion parameters. Nobody outside the project has reviewed it or repeated the experiment yet.

### Run it yourself

```bash
hf download emirhanakcay/nester --local-dir nester
cd nester && pip install -e ".[llm]"
python -m nester.arac teshis --model Qwen/Qwen3-0.6B-Base
```

The command-line reports are in Turkish. Joules are measured when the graphics card is your own; on this shared card they cannot be.

### Cite

Emirhan Akçay, *NEŞTER*, 2026. https://github.com/emirhanakcay001-ai/nester
