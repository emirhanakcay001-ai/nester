### How far does an edit spread?

I tested 15 model–rule pairs across five models. Teaching the reverse of a familiar form disrupted other forms of its rule in all 15 pairs. Both language and rule type mattered. Results for unrelated rules were mixed, and I could not distinguish the immediate forecast from a simple average.

### How much could I forecast?

I then ran 89 edits on 18 new models. Of those, 86 met the prespecified criteria. One point is a change of one error per 100 sentences.

| Measurement | Result |
|---|---|
| Forecast error after 20 rehearsal steps | 6.2 points. The group average scored 11.5 points. The rehearsal did better on 18 of 18 models. |
| Forecast error without training | 8.4 points. Better than the average on 15 of 18 models. |
| Coverage of the 95% interval | **87%, below my target** of at least 88%. |
| Repair of genuine errors | The error rate fell from 31.7% to 0.3% on the taught form. On other forms it fell by 14.5 points (interval 11.6–17.4). |
| Protection of at-risk rules during reverse edits | Errors rose 16.2 points without protection and fell 7.8 points with it. |
| Side effects of repairs | In 0.8% of groups, errors increased by at least 5 points. |
| GPU energy relative to an unprotected edit and evaluation | The zero-step forecast used 2.5% and the rehearsal used 25.1%. |
| Restricting a change to one form | On other forms, errors rose 73.7 points without protection. With NEŞTER the change was −0.4 points. |

### Where the forecast fell short

After the study I tried a simple linear model using the same rehearsal. Its error was 5.2 points. The difference from NEŞTER’s 6.2 points was within the uncertainty interval. I also underestimated the size of the worst regressions.

[First experiment](https://github.com/emirhanakcay001-ai/nester/blob/main/results/bench-confirm/karar.md) · [Tool evaluation](https://github.com/emirhanakcay001-ai/nester/blob/main/results/tool-evaluation/karar.md) · [Additional baselines](https://github.com/emirhanakcay001-ai/nester/blob/main/results/tool-evaluation/taban.md)
