# Chapter 1. Does "take a deep breath" make AI smarter? {#sec-ch1}

*Is It Really Better? Part A: How an LLM answers. About 51 minutes in two sittings of about 25 minutes. Simulated data only: no language model was run for this chapter.*

*Sitting 1.*

## 1. The question (4 min) {#question}

A colleague posts in the team chat: *"Added 'Take a deep breath' to our assistant's prompt. Accuracy on our test set went from 52.5% to 67.5%. Fifteen points for four words!"* Someone replies that offering the model a tip works even better. Someone else swears by "You are an expert". Should you change your prompt on Monday?

This chapter answers that question the way the rest of the book answers every question: by running the experiment, rerunning it, and asking how big a difference has to be before it means anything. On the way you will learn what a language model is doing when it answers, which explains why the same question can get a right answer on one try and a wrong one on the next.

::: {.callout-important title="Learning outcomes"}
By the end of this chapter you should be able to:

1. explain why a language model can give different answers to the same prompt, using the words **token**, **next-token probabilities** and **sampling**;

2. measure **run-to-run variation** by rerunning an evaluation, and say whether a gain is larger than the noise;

3. put an **error bar** on a success rate with the **bootstrap**, and test a difference between two prompts with a **permutation test**.
:::

**The surprise, before we explain anything.** Figure 1.1 is a tournament between six prompts on the same 40 questions. Press the button and every prompt takes the test once. Press it again: same questions, same prompts, a new run. Watch which prompt wins.

*Figure 1.1, interactive in the web edition; its data, computed in Python, is in `figures/tournament.json`.* The prompt tournament. Each press runs all six prompts once on the same 40 everyday maths questions. Bars show the share answered correctly; the winner of the run is outlined. Grey bars are prompts that, by construction, do nothing; the green bar is the one prompt built to help. The tally counts wins over the runs you have pressed. Simulated assistant: every result was computed in Python with the chapter's own code (runs 1 to 200).

Press three times: the step-by-step prompt wins runs 1 and 2, then `expert`, a prompt that does nothing, wins run 3 with 31 right answers out of 40. Across all 200 runs in Figure 1.1, the one prompt that really helps wins outright in 106 of them; in the other 94, a prompt that does nothing ties with it or beats it. One run is a poor judge.

::: {.callout-note title="What the published studies found"}
The phrase in the title is real. Yang and colleagues used one language model to search for better instructions for another. On a benchmark of school maths word problems (GSM8K), the best instruction found for the PaLM 2-L model was "Take a deep breath and work on this problem step-by-step.", which scored 80.2%, against 71.8% for "Let's think step by step." ([Yang et al., 2024](https://arxiv.org/abs/2309.03409), Table 1). Notice that the winning phrase also asks for step-by-step work, and that it was measured on one model.

Later studies reran popular tricks many times. Meincke and colleagues asked each of 198 hard science questions 100 times per prompt to GPT-4o and GPT-4o mini: saying "please" or "I order you" changed the results on individual questions, but "these differences disappear when aggregating across all questions" ([Meincke et al., 2025a](https://arxiv.org/abs/2503.04818)). A follow-up across five models found that "threatening or tipping a model generally has no significant effect on benchmark performance" ([Meincke et al., 2025b](https://arxiv.org/abs/2508.00614)).

And most published comparisons give no error bars at all: a review of 445 language model benchmarks found that only 16.0% used uncertainty estimates or statistical tests to compare results ([Bean et al., 2025](https://arxiv.org/abs/2511.04703)).
:::

*Runnable notebook: [Open in Colab](https://colab.research.google.com/github/M2LabOrg/is-it-really-better/blob/main/chapters/01-take-a-deep-breath/chapter.ipynb) (also `chapter.ipynb` in this folder). In the web edition the code boxes are live: Python runs in the browser.*

## 2. How a language model answers (7 min) {#how}

To see why reruns disagree, we need a picture of what happens when a model answers. Four terms carry the whole idea.

::: {.callout-note title="Language model"}
A program that, given some text, gives a probability for every possible next piece of text. Chat assistants are language models trained to continue a conversation helpfully. *Picture:* a very well-read autocomplete.
:::

::: {.callout-note title="Token"}
The unit a language model reads and writes: a word, part of a word, a digit or a punctuation mark. "Take a deep breath" is four or five tokens, depending on the model. *Picture:* the tiles in a word game, some whole words and some fragments.
:::

::: {.callout-note title="Next-token probabilities"}
For the text so far, the model's probability for each token it could write next. For the prompt "12 + 30 =" a model might give " 42" a probability of 0.97 and " 43" a probability of 0.01. *Picture:* a weighted die with one face per token.
:::

::: {.callout-note title="Sampling"}
Choosing the next token at random, in proportion to its probability, then repeating with the longer text. The **temperature** setting controls how far the choice favours the likeliest tokens; at temperature 0 the model always takes the likeliest one. Most chat assistants sample. *Picture:* rolling the weighted die once per token.
:::

If you evaluate at temperature 0, do not conclude that there is no noise. Many hosted models still vary a little between identical requests at temperature 0, and the choice of questions is a second source of noise that no setting removes; Section 6 has a tool that covers it.

An answer to a word problem is a chain of perhaps a hundred tokens, each one rolled from its own die. One unlucky roll early in the working (a wrong digit, a misread unit) can send the rest of the chain to a wrong answer. So for a given question and prompt, the model does not *have* an answer; it has a **chance** of producing a right one. Rerun it and you draw again.

A prompt trick works, if it works at all, by changing the text the model continues from, and so every die in the chain. It might raise the chance of a right answer, lower it, or leave it where it was. The question "does the trick help?" becomes: **does it raise the chance of a right answer, on questions like ours, by more than the dice move it by themselves?**

::: {.callout-note title="Success rate"}
The share of questions answered correctly in one run, written as a percentage. The book writes it as p. The chance that one particular question is answered correctly we write as c, so a test of n questions has chances c₁, …, cₙ. *Picture:* a mark out of 40, turned into a percentage.
:::

::: {.callout-note title="Run"}
One pass of a prompt through every question in the test set, with one answer per question. *Picture:* one sitting of an exam.
:::

::: {.callout-note title="Run-to-run variation"}
How much the success rate changes when the same prompt is rerun on the same questions, with nothing changed but the random draws. *Picture:* your score on two sittings of the same exam on two different days.
:::

**The simulated assistant.** Running hundreds of real models thousands of times costs money and changes as models are updated, so this chapter uses a simulated assistant that behaves the way the paragraphs above describe, and nothing more. Each of 40 questions has a chance of being answered correctly. A prompt can nudge that chance. Each answer is a random draw. Because we built it, we know the truth: four of the tricks do nothing, and one, *work through the problem step by step*, really helps. That is the advantage of a simulation: we can check whether our methods find the truth. Chapter 2 builds a real token-by-token generator; the notebook has an optional cell to repeat the experiment with your own model.

::: {.callout-warning title="This chapter's data is simulated"}
No language model was run for this chapter. The results come from Python's `random` module, with fixed seeds shown in the code, so you will get exactly the same numbers. The published studies in the box above are real and are cited for what they found.
:::

## 3. Worked example: two runs by hand (6 min) {#byhand}

**Target.** Before any code, see with small numbers how a prompt that does nothing can look like a big win, and how big the dice effect is.

Take five questions. Their chances of a right answer under the plain prompt are c₁ = 0.9, c₂ = 0.7, c₃ = 0.5, c₄ = 0.5 and c₅ = 0.3. The breath prompt does nothing, so the chances are the same under it. Suppose we run both prompts twice, and the dice fall like this (1 is right, 0 is wrong):

| Question | Chance c | Run A: plain | Run A: breath |
|---|---|---|---|
| 1 | 0.9 | 1 | 1 |
| 2 | 0.7 | 1 | 1 |
| 3 | 0.5 | 0 | 1 |
| 4 | 0.5 | 0 | 1 |
| 5 | 0.3 | 0 | 0 |
| Score |  | 40% | 80% |

| Question | Chance c | Run B: plain | Run B: breath |
|---|---|---|---|
| 1 | 0.9 | 1 | 1 |
| 2 | 0.7 | 1 | 0 |
| 3 | 0.5 | 1 | 1 |
| 4 | 0.5 | 0 | 1 |
| 5 | 0.3 | 1 | 0 |
| Score |  | 80% | 60% |

One more term before the arithmetic. The **variance** of a quantity that varies at random is the square of its typical distance from its average (that typical distance is the **standard deviation**). Variances are handy because, for independent quantities, they add.

| Step | What we do, and why | Result |
|---|---|---|
| 1 | Score each run: right answers divided by 5, times 100. | Run A: plain 2 of 5 = 40%, breath 4 of 5 = 80%. Run B: plain 4 of 5 = 80%, breath 3 of 5 = 60%. |
| 2 | The gain is the breath score minus the plain score, in **percentage points** (points for short). | Run A: 80 − 40 = +40 points. Run B: 60 − 80 = −20 points. |
| 3 | The expected number of right answers is the sum of the chances, because each question adds its chance on average. | 0.9 + 0.7 + 0.5 + 0.5 + 0.3 = 2.9 right answers, a score of 2.9 ÷ 5 = 58%, for both prompts. |
| 4 | How far one run's count typically falls from 2.9. A question with chance c gives a right-or-wrong result whose variance is c(1 − c); the questions are independent, so the variances add, and the square root of the total gives the typical distance. | 0.09 + 0.21 + 0.25 + 0.25 + 0.21 = 1.01; √1.01 ≈ 1.0 right answer, which is 1.0 ÷ 5 = 20 points. |

::: {.callout-important title="Check and meaning"}
Both prompts have the same expected score, 58%. Yet run A shows breath 40 points ahead and run B shows it 20 points behind. With five questions, one run's score typically lands about 20 points from its expected value, so a gain of 40 points between two runs is not even surprising. Nothing about the prompt changed between A and B; only the dice did.
:::

::: {.callout-note title="Standard error (SE)"}
The typical distance between a result from one run and the value you would get by averaging over a very large number of runs. For a score on n questions with chances c₁, …, cₙ, SE = 100 × √(c₁(1 − c₁) + … + cₙ(1 − cₙ)) ÷ n points. This is the run-to-run SE: the questions stay fixed and only the draws change. *Picture:* the width of the wobble you would see if you reran the same test many times.
:::

::: {.callout-caution title="Activity 1 (3 min)"}
**Pencil first.** A test has 10 questions, and every question has a chance of 0.5 under both prompts.

(a) What is the SE of one run's score, in points? (b) A colleague reports a gain of 10 points from one run of each prompt. Is that more or less than one SE of a single score?

*(Space for pencil work.)*
:::

::: {.callout-tip collapse="true" title="Solution to Activity 1"}
(a) Each question contributes 0.5 × 0.5 = 0.25. The sum over 10 questions is 2.5, and √2.5 ≈ 1.58 right answers. As a score: 100 × 1.58 ÷ 10 ≈ 15.8 points.

(b) Less. A 10-point gain is about two thirds of one SE of a single score, and a gain is the difference of two noisy scores, which is noisier still (Section 5 shows by how much).

**Common slip.** Using n instead of √n: the SE shrinks with the square root of the number of questions, so four times as many questions only halves it.
:::

## 4. The experiment in code (8 min) {#code}

**Cell 1 sets up the experiment.** It lists the six prompts and the sentence each one adds before the question, records the truth that only the simulation knows (`NUDGE`), and gives each of the 40 questions its chance under the plain prompt (`BASE`). It prints nothing.

```python
import math, random

PROMPTS = ["plain", "please", "tip", "expert", "breath", "steps"]
ADDED = {
    "plain":  "",
    "please": "Please answer carefully.",
    "tip":    "I will tip you £20 for a correct answer.",
    "expert": "You are an expert in everyday maths.",
    "breath": "Take a deep breath.",
    "steps":  "Work through the problem step by step.",
}
# The truth, which only a simulation lets us know: how much each
# prompt nudges the odds of a right answer. Only "steps" helps.
NUDGE = {"plain": 0, "please": 0, "tip": 0, "expert": 0, "breath": 0, "steps": 0.6}

maker = random.Random(1)
BASE = [round(maker.uniform(0.3, 0.95), 2) for q in range(40)]
```

| Lines | What it does, and why |
|---|---|
| 3 | The short names we use for the six prompts in the code. |
| 4 to 11 | `ADDED`: the sentence each prompt puts before the question. `plain` adds nothing; it is our baseline. |
| 12 to 14 | `NUDGE`: how much each prompt shifts a question's **log-odds** of a right answer (defined below). Zero means no effect. Only `steps` has one, 0.6. |
| 16 to 17 | `BASE`: each question's chance of a right answer with the plain prompt, drawn once between 0.3 and 0.95 and rounded to two decimals. Seed 1 makes the draw the same on every computer. |

**Log-odds** turns a chance c into ln(c ÷ (1 − c)), using the natural logarithm ln, and gives a number that can be any size. Adding the same nudge to every question's log-odds raises a hard question's chance by less than a middling one's, and can never push a chance past 1. For example, question 1 has a plain chance of 0.39: its log-odds are ln(0.39 ÷ 0.61) = −0.447; adding 0.6 gives 0.153; turning that back into a chance gives 1 ÷ (1 + e^−0.153) = 0.538. Cell 2 prints exactly these two numbers.

**Cell 2 is the simulated assistant.** `chance` applies the nudge; `run_eval` answers all 40 questions once with one prompt; `score` turns a list of right and wrong answers into a success rate. The last two lines print question 1's chance under `plain` and under `steps`, then the first ten results of run 1 of the plain prompt (1 is right, 0 is wrong).

```python
def chance(q, prompt):
    c = BASE[q]
    log_odds = math.log(c / (1 - c)) + NUDGE[prompt]
    return 1 / (1 + math.exp(-log_odds))

def run_eval(prompt, run):
    dice = random.Random(f"{prompt}-{run}")
    return [dice.random() < chance(q, prompt) for q in range(40)]

def score(results):
    return 100 * sum(results) / len(results)

print(round(chance(0, "plain"), 3), round(chance(0, "steps"), 3))
print("".join("1" if right else "0" for right in run_eval("plain", 1)[:10]))
```

```text
0.39 0.538
1111111100
```

| Lines | What it does, and why |
|---|---|
| 1 to 4 | `chance(q, prompt)`: question q's chance under a prompt, by adding the prompt's nudge to the plain log-odds (line 3) and converting back (line 4). |
| 6 to 8 | `run_eval(prompt, run)`: one run. Line 7 makes a die seeded by the prompt's name and the run number, so run 9 of breath is always the same run. Line 8 answers each question correctly when the die's number (between 0 and 1) falls below the chance: the step that stands in for sampling. |
| 10 to 11 | `score(results)`: the success rate in percent. `sum` counts `True` as 1. |

**Reading the output.** The first line, `0.39 0.538`, is the log-odds calculation above. The second line shows that eight of the first ten questions were answered correctly in run 1 of the plain prompt.

**Cell 3 reproduces the colleague's post.** It runs all six prompts once, in run 9, and prints each score with its gain over `plain`. We picked run 9 on purpose, because it is the kind of result that gets posted; Section 5 counts how often runs like it happen by luck.

```python
RUN = 9
for prompt in PROMPTS:
    s = score(run_eval(prompt, RUN))
    gain = s - score(run_eval("plain", RUN))
    print(f"{prompt:7} {s:5.1f}%   gain {gain:+5.1f}")
```

```text
plain    52.5%   gain  +0.0
please   67.5%   gain +15.0
tip      62.5%   gain +10.0
expert   52.5%   gain  +0.0
breath   67.5%   gain +15.0
steps    65.0%   gain +12.5
```

**Reading the output.** In run 9, `breath` scores 67.5% against 52.5% for `plain`: the colleague's fifteen points. `please` does just as well, and both beat `steps`, the one prompt that really helps. Taken at face value, this run says: add "Take a deep breath" and "Please", and do not bother with step-by-step working.

**Cell 4 reruns everything ten times.** Same questions, same prompts, runs 1 to 10. For each prompt it prints the number of right answers (out of 40) in every run, then the mean success rate and its gain over `plain`.

```python
print(f"{'prompt':7} {'right answers in runs 1 to 10':29}   mean%   gain")
plain_mean = sum(score(run_eval("plain", r)) for r in range(1, 11)) / 10
for prompt in PROMPTS:
    counts = [sum(run_eval(prompt, r)) for r in range(1, 11)]
    mean = sum(score(run_eval(prompt, r)) for r in range(1, 11)) / 10
    row = " ".join(f"{c:2d}" for c in counts)
    print(f"{prompt:7} {row}   {mean:5.1f}  {mean - plain_mean:+5.1f}")
```

```text
prompt  right answers in runs 1 to 10   mean%   gain
plain   27 23 20 23 23 23 20 24 21 22    56.5   +0.0
please  23 25 24 24 25 23 21 22 27 23    59.2   +2.8
tip     21 23 21 21 23 25 22 22 25 20    55.8   -0.8
expert  19 25 31 20 25 19 26 17 21 25    57.0   +0.5
breath  24 20 24 19 24 25 22 18 27 20    55.8   -0.8
steps   31 29 27 26 26 24 31 35 26 30    71.2  +14.8
```

**Reading the output.** Read along a row to see run-to-run variation: `plain` scores between 20 and 27 right answers, without any change to anything. Run 9 is the ninth column: breath 27, plain 21. Averaged over ten runs, the four tricks sit within 3 points of `plain` (gains +2.8, -0.8, +0.5 and -0.8), while `steps` is +14.8 points ahead. The true average gain of `steps` on these questions, which we can compute because we built the simulation, is 11.9 points.

::: {.callout-tip title="Pause and think"}
Look at the `expert` row. In one run it scored 31 out of 40, and in another 17. If you had seen only the 31, what would you have concluded? If you had seen only the 17?
:::

::: {.callout-note title="End of sitting 1"}
This is a good place to stop. You have seen that a single run can crown the wrong prompt, and why: each answer is a draw. Sitting 2 (about 25 minutes) measures the size of the noise and gives you two tools to tell a real gain from a lucky one. If you close the page, the live cells rerun what they need when you come back.
:::

*Sitting 2.*

## 5. How big is the noise? (8 min) {#noise}

Welcome back. To decide whether fifteen points is a lot, we need the size of the wobble. A simulation lets us measure it directly: rerun the same prompt many times and see how far its score moves.

**Cell 5 reruns `plain` and `breath` 200 times.** It defines `sd`, the **standard deviation** (the typical distance of a list of numbers from their mean), then prints the mean and spread of the plain score, and of breath's gain over plain.

```python
def sd(values):
    m = sum(values) / len(values)
    return math.sqrt(sum((v - m) ** 2 for v in values) / (len(values) - 1))

plain_200 = [score(run_eval("plain", r)) for r in range(1, 201)]
breath_200 = [score(run_eval("breath", r)) for r in range(1, 201)]
gains = [t - p for t, p in zip(breath_200, plain_200)]
print(f"plain: mean {sum(plain_200)/200:.1f}, SE {sd(plain_200):.1f}")
print(f"gain of breath over plain: mean {sum(gains)/200:+.1f}, SE {sd(gains):.1f}")
```

```text
plain: mean 58.1, SE 6.9
gain of breath over plain: mean -0.7, SE 10.6
```

**Reading the output.** Over 200 reruns, the plain score averages 58.1% and typically moves 6.9 points from run to run. That spread is the run-to-run standard error of a single run's score. The formula from the worked example gives about the same answer without any reruns (the 200 reruns are themselves a sample): the 40 values of c(1 − c) sum to 8.33, so SE = 100 × √8.33 ÷ 40 = 7.2 points. The gain of breath over plain averages −0.7 points, close to its true value of zero, but it typically moves 10.6 points either way.

A gain is a difference of two independent scores, so its variance is the sum of their variances, and its SE is √2 ≈ 1.41 times the SE of one score: 1.41 × 7.2 = 10.2 points. The colleague's fifteen points is about 1.5 SE: a little unusual for one run, far from remarkable.

::: {.callout-note title="Effect size"}
The size of a real difference between two prompts, in the units you care about: here, points of success rate. Run-to-run noise is not part of it. *Picture:* how much taller one person is than another, however the tape measure wobbles.
:::

::: {.callout-important title="Key idea: effect size versus noise"}
Before believing a gain, compare it with its standard error. A gain within about 2 SE of zero could easily be noise. More questions or more runs per question make the SE smaller; Chapter 3 shows a design that shrinks it further.
:::

**Cell 6 asks the colleague's question honestly.** Imagine you try all four do-nothing tricks once each, in each of 1,000 separate runs, and post whenever one of them beats plain by 10 points or more. How often would you post?

```python
TRICKS = ["please", "tip", "expert", "breath"]
lucky = 0
for r in range(1, 1001):
    base = score(run_eval("plain", r))
    best = max(score(run_eval(t, r)) - base for t in TRICKS)
    if best >= 10:
        lucky += 1
print(f"{lucky} of 1000 runs: some trick that does nothing gains 10 points or more")
```

```text
427 of 1000 runs: some trick that does nothing gains 10 points or more
```

**Reading the output.** In 427 of 1,000 runs, at least one trick that does nothing at all looks 10 or more points better than the plain prompt: 42.7%. Try four tricks once, and you have close to a coin's chance of finding a "breakthrough". This is the **multiple comparisons** problem in its simplest form; Chapter 11 handles it properly for leaderboards.

![Figure 1.2. Gains over plain in each of the 200 runs of Figure 1.1. Each dot is one run. Top row: `breath`, a prompt that does nothing (grey); its gains centre on zero and spread from about −30 to +30 points. Bottom row: `steps`, which really helps (green); its gains centre near its true value of 11.9 points (they average 10.5 over these 200 runs: even 200 runs carry some noise). The orange ring marks run 9, the one in the colleague's post. The two rows overlap a great deal: from a single run you often cannot tell them apart.](figures/fig-1-2-gains.svg)

## 6. Error bars and a test from a single run (10 min) {#tools}

Rerunning 200 times is a luxury of simulation. With a real model each run costs time and money, and you may have only the run you have. Two tools work from the data of one run.

::: {.callout-note title="Bootstrap"}
A way to estimate an SE from one run's data: draw a new set of 40 results at random, with replacement, from the 40 you have, score it, and repeat a few thousand times. The spread of those scores estimates how much a result like yours could vary if you drew both new questions like yours and new answers. That is a little more than the run-to-run SE of Section 3, which keeps the questions fixed. *Picture:* reshuffling and redealing your own cards to see what other hands were possible.
:::

::: {.callout-note title="Error bar (95% interval)"}
A range around a result that is meant to catch the prompt's long-run success rate on questions like these in about 95% of experiments. Here it runs from the 2.5th to the 97.5th percentile of the bootstrap scores. The book's notation calls such an interval a confidence interval, CI. A wide bar says the result could easily have been different. *Picture:* the margin of error on an opinion poll.
:::

**Cell 7 puts a bootstrap error bar on breath's score in run 9.** `rng.choices(results, k=k)` draws 40 results with replacement, so some answers appear twice and some not at all. The function scores 2,000 such resamples, sorts them, and reads off the 51st and the 1,950th (positions 50 and 1,949, counting from 0 as Python does).

```python
def bootstrap_interval(results, n=2000, seed=1):
    rng = random.Random(seed)
    size = len(results)
    scores = sorted(score(rng.choices(results, k=size)) for _ in range(n))
    return scores[int(0.025 * n)], scores[int(0.975 * n) - 1]

breath = run_eval("breath", RUN)
low, high = bootstrap_interval(breath)
print(f"breath in run {RUN}: {score(breath):.1f}%, 95% interval {low:.1f} to {high:.1f}")
```

```text
breath in run 9: 67.5%, 95% interval 52.5 to 82.5
```

**Reading the output.** Breath's 67.5% comes with a 95% interval from 52.5% to 82.5%: 15 points either way. The plain prompt's 52.5% in the same run sits at the bottom edge of that bar. The bar is about ±2 SE wide, in line with the 6.9 points we measured by rerunning; it is a little wider because it also allows for *which* 40 questions you happened to write, which matters if you care about questions like these and not just these 40.

::: {.callout-note title="Permutation test and p-value"}
A test of whether a difference could have come from the labels alone. If the prompt made no difference, the labels "breath" and "plain" on the 80 results are arbitrary; so shuffle the labels many times, recompute the gap each time, and count how often a shuffled gap is at least as large as the real one, in either direction. That share is the **p-value**; the code adds one to the count and to the number of shuffles, counting the real labelling as one of the shuffles, so it is never exactly zero. A small p-value (a common line is 0.05) says shuffled labels rarely produce a gap this large. *Picture:* dealing the same cards into two piles over and over, and asking how often chance alone makes the piles as unequal as yours.
:::

::: {.callout-caution title="Activity 2 (3 min)"}
**Pencil first.** In a tiny run, plain got `[1, 0, 0, 1]` and breath got `[1, 1, 1, 0]` on four questions: a gain of 25 points (2 right against 3).

Pool the eight results: five 1s and three 0s. Split them into two piles of four in every possible way. (a) Can any split have a gap of 0 right answers? (b) What, then, is the p-value for a gap of at least 1 right answer (25 points)?

*(Space for pencil work.)*
:::

::: {.callout-tip collapse="true" title="Solution to Activity 2"}
(a) No. The two piles share five right answers between them, an odd number, so they can never be equal: every split has a gap of at least 1.

(b) All 70 splits (8 choose 4 = 70) have a gap of 1 or more, so p = 70 ÷ 70 = 1. A 25-point gain on four questions is exactly what shuffling always gives: it carries no evidence at all.

**Common slip.** Reading p as the chance that the prompt does nothing. It is the share of shuffles that give a gap at least as large as yours, if the prompt did nothing.
:::

**Cell 8 runs the permutation test on the colleague's result.** `permutation_p` pools the two lists, shuffles 2,000 times, and counts the shuffled gaps at least as large as the real one (line 9). Then it tests breath against plain in run 9.

```python
def permutation_p(a, b, n=2000, seed=1):
    rng = random.Random(seed)
    observed = abs(score(a) - score(b))
    both = list(a) + list(b)
    extreme = 0
    for _ in range(n):
        rng.shuffle(both)
        fake = abs(score(both[:len(a)]) - score(both[len(a):]))
        if fake >= observed:
            extreme += 1
    return (extreme + 1) / (n + 1)

plain = run_eval("plain", RUN)
gain = score(breath) - score(plain)
print(f"breath vs plain, run {RUN}: gain {gain:+.1f}, "
      f"p-value {permutation_p(breath, plain):.3f}")
```

```text
breath vs plain, run 9: gain +15.0, p-value 0.256
```

**Reading the output.** A p-value of 0.256 says that about one shuffle in four gives a gap of 15 points or more. Labels attached at random do this well a quarter of the time, so run 9 gives no real evidence for the breath prompt.

**Cell 9 pools ten runs.** `pooled` joins the results of several runs into one list (400 results for ten runs of 40 questions), and the same test runs on breath and on steps.

```python
def pooled(prompt, runs):
    out = []
    for r in runs:
        out += run_eval(prompt, r)
    return out

ten = range(1, 11)
for prompt in ["breath", "steps"]:
    a, b = pooled(prompt, ten), pooled("plain", ten)
    print(f"{prompt:6} vs plain over 10 runs: gain {score(a) - score(b):+.1f}, "
          f"p-value {permutation_p(a, b):.4f}")
```

```text
breath vs plain over 10 runs: gain -0.8, p-value 0.8811
steps  vs plain over 10 runs: gain +14.8, p-value 0.0005
```

**Reading the output.** With ten runs, breath's gain shrinks to −0.8 points with a p-value of 0.88: no sign of an effect. Steps keeps its gain of +14.8 points, and none of the 2,000 shuffles came close, so its p-value is the smallest this test can give, 1 ÷ 2,001 ≈ 0.0005. The tools agree with the truth we built in.

::: {.callout-note title="Two honest caveats"}
Pooling ten runs shrinks the noise from the dice, but not the noise from the choice of questions: ten runs of the same 40 questions are not 400 different questions. Chapter 6 deals with this properly (clustered tasks and the effective sample size); [Miller (2024)](https://arxiv.org/abs/2411.00640) explains why it matters for published evaluations.

The test asks whether the prompt changes nothing on any of these 40 questions. Results from different questions are not interchangeable, so shuffling all results together is not an exact permutation test; it stays safe here because every question appears equally often under both prompts. It is cautious: in this simulation it raises a false alarm about 2% of the time instead of 5%, so it misses some real gains. Both prompts answered the *same* questions, and a test that pairs each question with itself is sharper; Chapter 3 introduces it.
:::

**Try other settings.** Figure 1.3, the playground, repeats the whole experiment 400 times for a range of settings: four strengths of trick, four numbers of questions and three numbers of runs per question. It draws a fresh set of questions for every experiment, so its numbers differ a little from Cells 4 to 9. Before you press play, predict: with one run of 40 questions, how often does a trick that truly adds about 11 points (the same strength as `steps`) pass the test?

*Figure 1.3, interactive in the web edition; its data, computed in Python, is in `figures/playground.json`.* The playground. Choose how strong the trick really is, how many questions and how many runs per question, then press play. The histogram shows the gain over plain in 400 repeated experiments; the dashed line marks the true average gain. Tiles report how often a single experiment looks like a win of 10 points or more, and how often the permutation test calls the gain real (positive and p below 0.05). Every number was computed in Python (numpy, fixed seeds) before the page was built.

**What you should have seen.** With a trick as strong as `steps` (about 11 points) and one run of 40 questions, the test calls it real in only 41 of 400 experiments; with 10 runs per question, in 375 of 400. A trick that does nothing looks like a 10-point win in 55 of 400 single experiments, the same story as Cell 6 for one trick instead of four. In this playground, 20 questions run 10 times and 200 questions run once give about the same spread. The difference is in what you learn: more questions tell you about more kinds of question, which reruns of the same 40 cannot (Chapter 6).

## 7. Verdict, and what to keep (5 min) {#keep}

**Should you add "Take a deep breath" on Monday?** On the evidence in front of you, there is no reason to. One run's fifteen points is about 1.5 standard errors, which shuffling alone matches a quarter of the time; ten runs put the gain at −0.8 points, with a 95% interval from −7.5 to +6.2. The interval does not rule out a small real gain of a few points; Chapter 6 shows how many runs you would need to detect one. And a trick that really works, step-by-step working, needed more than one run of 40 questions to show itself reliably.

**The function to keep.** The chapter's two tools, in one function. Cell 10 defines `compare`, which returns the gain, a 95% bootstrap interval for the gain and the permutation p-value. It is the first function in `isitbetter`, the book's companion package (`from isitbetter import compare`), which uses only the Python standard library; the package version accepts any lists of True and False.

```python
def compare(a, b, n=2000, seed=1):
    """Gain of a over b in points, a 95% bootstrap interval for
    the gain, and a permutation p-value. a and b hold True/False.
    Results are treated as independent and unpaired: for reruns of
    the same questions, use the same questions equally often in a
    and b (Chapter 3 adds a paired version)."""
    rng = random.Random(seed)
    boots = sorted(score(rng.choices(a, k=len(a)))
                   - score(rng.choices(b, k=len(b))) for _ in range(n))
    return {"gain": score(a) - score(b),
            "low": boots[int(0.025 * n)],
            "high": boots[int(0.975 * n) - 1],
            "p": permutation_p(a, b, n, seed)}
```

Cell 11 uses it on breath and steps over runs 1 to 10.

```python
for prompt in ["breath", "steps"]:
    r = compare(pooled(prompt, ten), pooled("plain", ten))
    print(f"{prompt:6} gain {r['gain']:+5.1f}, "
          f"95% interval {r['low']:+5.1f} to {r['high']:+5.1f}, "
          f"p-value {r['p']:.4f}")
```

```text
breath gain  -0.8, 95% interval  -7.5 to  +6.2, p-value 0.8811
steps  gain +14.8, 95% interval  +8.0 to +21.2, p-value 0.0005
```

**Reading the output.** For breath the interval runs from −7.5 to +6.2 points and includes zero: the data are consistent with no effect. For steps it runs from +8.0 to +21.2 and excludes zero, with the true gain of 11.9 inside it.

::: {.callout-important title="Result card"}
I reran four popular prompt tricks on 40 maths questions, 200 times (a simulated assistant). One run made "Take a deep breath" look 15 points better. Averaged over 200 runs its gain was −0.7 points. In a further 1,000 runs, 427 showed at least one of the four do-nothing tricks 10 or more points ahead of plain. Step-by-step working, the one real effect, is worth +11.9 points on these questions. Is it really better? m2lab.io/books
:::


::: {.callout-important title="Use it on Monday"}
1. Rerun your baseline at least five times before you trust any change, and write down how far its score moves.

2. Compare every gain with its standard error. Under about 2 SE, you cannot tell it from noise yet: rerun or add questions before deciding.

3. Give every result an error bar (`compare` gives a 95% interval), and report the number of questions and runs with it.

4. If you tried several tricks, expect one of them to win by luck. Confirm a winner on fresh runs before you adopt it.

5. Keep the questions fixed while you compare prompts, and change one thing at a time (Chapter 5 shows how to change several at once, properly).
:::

## 8. Summary and quick check (3 min) {#summary}

- A language model writes its answer one sampled token at a time, so for each question it has a *chance* of a right answer, not a fixed answer.
- Rerunning the same prompt on the same questions moves the score: on 40 questions, by about 7 points from run to run in our simulation.
- A gain is a difference of two noisy scores; compare it with its standard error (here about 10 points for one run of each).
- Try four tricks once each and, 43% of the time here, at least one looks 10 or more points better by luck alone.
- The bootstrap gives an error bar from one run; a permutation test asks whether shuffled labels could produce the gap.

::: {.callout-tip title="Quick check"}
1. Why can the same prompt get a question right on one run and wrong on the next?
   - The model forgets earlier runs
   - Each token is sampled from probabilities, so the chain of tokens can differ
   - The questions change between runs
   - The prompt is ignored

2. One run shows a gain of 15 points; the SE of a gain is about 10 points. What is the honest reading?
   - The trick works
   - Not enough evidence either way; rerun or add questions
   - The trick makes things worse
   - The SE is wrong

3. A permutation test gives a p-value of 0.256. What does that mean?
   - There is a 25.6% chance the prompt does nothing
   - About a quarter of label shuffles give a gap at least as large
   - The gain is 25.6 points
   - The prompt helps on 25.6% of questions
:::

::: {.callout-tip collapse="true" title="Quick check: answers"}
1. Each token is sampled from probabilities, so the chain of tokens can differ. Right. At temperature above 0 each token is a draw, and one different draw can change the answer.

2. Not enough evidence either way; rerun or add questions. Right. About 1.5 SE could easily be noise.

3. About a quarter of label shuffles give a gap at least as large. Right. Random labels do this well a quarter of the time.
:::

**Check against the learning outcomes.** Can you (1) say, with the words token, next-token probabilities and sampling, why reruns differ? (2) say how big the run-to-run noise is on 40 questions, and how you measured it? (3) name what the bootstrap and the permutation test each tell you? If any answer is no, reread that section.

**Sources.** [Yang et al. (2024), Large Language Models as Optimizers](https://arxiv.org/abs/2309.03409). [Meincke, Mollick, Mollick and Shapiro (2025a), Prompting Science Report 1: Prompt Engineering is Complicated and Contingent](https://arxiv.org/abs/2503.04818). [Meincke, Mollick, Mollick and Shapiro (2025b), Prompting Science Report 3: I'll pay you or I'll kill you, but will you care?](https://arxiv.org/abs/2508.00614). [Bean et al. (2025), Measuring what Matters: Construct Validity in Large Language Model Benchmarks](https://arxiv.org/abs/2511.04703). [Miller (2024), Adding Error Bars to Evals](https://arxiv.org/abs/2411.00640). Efron (1979), Bootstrap methods: another look at the jackknife, *Annals of Statistics* 7(1). Good (2005), *Permutation, Parametric and Bootstrap Tests of Hypotheses*, 3rd edition, Springer. Phipson and Smyth (2010), Permutation p-values should never be zero, *Statistical Applications in Genetics and Molecular Biology* 9(1).

**Next: Chapter 2, Why did it answer differently this time?** You will build a tiny text generator in the browser, turn the temperature dial, and see the dice of this chapter from the inside.

<!-- play -->

## 9. Optional: a challenge (+8 min) {#challenge}

This part is outside the chapter's time budget. **The goal:** turn the chapter's decision rule into code. Finish `verdict(prompt, runs)`, which returns `"real"` when a prompt's gain over plain is positive *and* its permutation p-value is below 0.05, and `"noise"` otherwise. Because the p-value counts gaps in either direction, adding "positive" makes the rule one-sided, with a false-alarm rate of at most about 2.5%. If you press play on the unfinished template it prints `real`: Python treats `...` as true, so the empty rule says yes to everything. That is the first thing the check catches.

| Template line | What to write, and why |
|---|---|
| 5 | The gain in points: the score of `a` minus the score of `b`. |
| 6 | The permutation p-value, from `permutation_p` in Cell 8. |
| 7 | The rule: both a positive gain and p below 0.05. A loss with a small p-value is not an improvement. |

**How to test it.** Press play to see what it prints, then the tick to check it: the check tries four cases, including one where a do-nothing trick *loses* 30 points with a p-value of 0.011 (run 23 of `expert`), and tells you in words the first thing that is still wrong.

```python
# Your turn: finish verdict(), so it says "real" or "noise".
def verdict(prompt, runs):
    a = pooled(prompt, runs)
    b = pooled("plain", runs)
    gain = ...      # the gain of the prompt over plain, in points
    p_value = ...   # the permutation p-value for a against b
    if ...:       # when should we call the gain real?
        return "real"
    return "noise"

print(verdict("please", range(1, 11)))
```

::: {.callout-tip collapse="true" title="One solution"}
Press play to run it; it replaces your own `verdict`. The loop prints the verdict for every prompt over runs 1 to 10.

```python
def verdict(prompt, runs):
    a = pooled(prompt, runs)
    b = pooled("plain", runs)
    gain = score(a) - score(b)
    p_value = permutation_p(a, b)
    if gain > 0 and p_value < 0.05:
        return "real"
    return "noise"

for prompt in PROMPTS[1:]:
    print(f"{prompt:6} {verdict(prompt, range(1, 11))}")
```

```text
please noise
tip    noise
expert noise
breath noise
steps  real
```

**Common slip.** Writing `if p_value < 0.05:` alone. Then run 23 of `expert`, which loses 30 points with a p-value of 0.011, would be called a real improvement.
:::
