### Two tests, both locked before their first run

I wrote down what I expected, locked the code, and let a public random source choose the test words. Then I ran models the project had never used. A locked script gave the verdicts; the ones that failed are in the table too. A point is one more (or one fewer) wrong answer per hundred sentences.

**The tool, on 18 models it had never seen** (Gemma 4, Qwen3.5, Ministral 3, Apertus 1.1, Granite 4.1 and others; 89 edits, 29 December 2026)

| What I expected | Verdict |
|---|---|
| After a 20-step rehearsal the outcome can be forecast | confirmed: error 6.2 points, against 11.5 for the average of similar groups; better in 18 of 18 models |
| It can be forecast without any training | confirmed: error 8.4 points; better in 15 of 18 models |
| The forecast's error bars are honest | **not confirmed**: the 95% range held 87% of the time; at least 88% was required |
| A real mistake is repaired, and the repair spreads to forms that were never shown | confirmed: 31.7% → 0.3% wrong in the taught form, 14.5 [11.6; 17.4] points fewer in the others |
| The protection chosen by the forecast prevents the damage | confirmed: protected rules lost 16.2 points without the tool and gained 7.8 with it |
| Repairs do not harm other rules | confirmed: 0.8% of the groups got worse by 5 points or more |
| Forecasting costs far less energy than trying | confirmed: 2.5% with zero steps, 25.1% with the rehearsal |
| On request only the one form changes | confirmed: the rest of the rule lost 73.7 points without the tool and stayed put with it (−0.4) |

**The experiment behind it, on five other models** (28 December 2026): of thirteen expectations, ten were confirmed, one held, one came out mixed, one could not be told apart. Teaching one form changed the rest of the rule in 15 of 15 edits, and the same kind of rule in another language was damaged too.

**Where the forecast is weak.** The heaviest damage is underestimated: six groups that lost 60 points or more had been forecast to lose about 36 (the tool did flag and protect all six). For repairs, where the effects are small, the forecast is no better than the simple average. And its strength is the 20-step rehearsal, not the machinery behind it: in a comparison made after the verdicts, a plain linear model that sees the same rehearsal did at least as well (error 5.2 against 6.2 points, not distinguishable).
