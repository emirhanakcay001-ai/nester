### What happens when you press the button?

1. **I measure the original error.** Would the model continue *Me gusta tu tilvoba …* with *alto* or *alta*? I made up *tilvoba* for this test and treated it as feminine, so I expect *alta*.
2. **I make two forecasts.** The first uses the unedited model and data from 123 edits I previously tracked to completion. I then try the first 20 training steps and use the new measurements to update the forecast.
3. **I protect rules at risk.** If the forecast gives a rule at least a 20% chance of gaining 5 or more errors per 100 sentences, I add examples of that rule to training. The penalty applies only to drift in the harmful direction.
4. **I make the edit.** I teach one form with a small rank-4 LoRA adapter for up to 160 steps. Training can stop early once the model has learnt the target and the monitored groups have settled.
5. **I test on fresh words.** I use words held out of training, forecasting and protection. The chart puts the measurement next to the forecast.

### How should I read the results?

I measured six grammar rules in five languages. Factual accuracy, opinions and safety were outside the scope of this study. The largest model I tested had about 5 billion parameters. I do not know how well the findings apply to other training methods or larger models. The study has yet to be replicated independently.

### Run it on your computer

```bash
hf download emirhanakcay/nester --local-dir nester
cd nester
python -m pip install -e ".[llm]"
python -m nester.tool teshis --model Qwen/Qwen3-0.6B-Base
```

The command-line reports are in Turkish. I cannot measure energy use on the shared GPU behind this demo. If your GPU exposes its energy counter, the local report includes joules.

### Cite the project

Emirhan Akçay, [*NEŞTER*](https://github.com/emirhanakcay001-ai/nester), 2026.
