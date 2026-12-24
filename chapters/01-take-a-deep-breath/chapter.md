::: unit
Chapter 1 of 12 · Part A: How an LLM answers · two sittings
:::

# Chapter 1. Does "take a deep breath" make AI smarter?

::: video ch01-v0
**Video 1.0** Welcome to Chapter 1 (30 seconds, captions available). A presenter introduces Maya's puzzle and what you will be able to do by the end of the chapter. The presenter is an AI avatar made with Google Vids, and everything said is also in Section 1.
:::

::: budget
**Two sittings: about 21 minutes, then about 31.** Sitting 1 needs only a pencil and some paper. Sitting 2 adds a few short pieces of code, in Python or in R, which run in this page with nothing to install. You can also type your answers under each activity. Links marked **+** open optional explanations.

| Sitting 1: why one result can mislead you | minutes |
|---|---|
| 1. Introduction and learning outcomes | 4 |
| 2. How an AI assistant writes an answer | 5 |
| 3. Running Maya's comparison again | 5 |
| 4. How big is a lucky gain? | 7 |
| **Sitting 1 total** | **21** |

| Sitting 2: telling a real gain from a lucky one | minutes |
|---|---|
| 5. The shuffle test | 5 |
| 6. The same ideas in code: Python or R | 7 |
| 7. A change that really works | 9 |
| 8. What the research says | 3 |
| 9. Exercises | 4 |
| 10. Summary, and what to do on Monday | 3 |
| **Sitting 2 total** | **31** |
| Video 1.1, the whole chapter in pictures (optional preview, in Section 1) | +2 |
| 11. Your turn: write the verdict (optional code challenge) | +8 |
:::

# Sitting 1

## 1. Introduction and learning outcomes | 4 min

Maya runs a small online shop that sells refurbished bicycles. An AI assistant answers her customers' everyday sums: what is 15% off £240, and what do two tyres and a pump come to? One evening she reads that four extra words, "Take a deep breath", make AI better at maths. She tests her assistant on 40 questions and it gets 21 right. She adds the four words to its written instructions, called its *prompt*, tests it again, and it gets 27. Maya is delighted.

The next morning she repeats both tests to show her brother. This time the assistant gets 22 right without the four words, and only 20 with them. Nobody has changed anything overnight. The questions are the same, the assistant is the same, and so are the four words. So which result should Maya believe?

You have probably been in Maya's position. A new prompt, a new model or a new setting looks better the first time you try it, and you have to decide whether to keep it. This chapter gives you a way to decide. First we look at how an AI assistant writes an answer, because that explains why the same question can go well one day and badly the next. Then we measure how large a gain luck alone can produce, and learn a simple test, done by shuffling cards, that tells you when a gain is too large for luck to explain easily. By the end you will know what Maya should do, and you will be able to check a claim like hers yourself.

This is the first chapter of the book, and it assumes nothing about AI or statistics beyond averages and percentages. The ideas you meet here return in every later chapter.

::: key Learning outcomes
By the end of this chapter you should be able to:

1. explain why an AI assistant can answer the same question correctly on one try and wrongly on the next;
2. estimate how large a gain luck alone can produce, using one short formula;
3. use a shuffle test and an error bar to judge whether a change really made an assistant better.
:::

::: aside Where the numbers come from
Maya, her shop and her assistant are invented for teaching. The assistant's results come from a computer simulation, and no real AI model was tested for this chapter. A simulation has one great advantage: we built it, so we know the truth about each change Maya tries, and at the end we can check whether our methods found it. We also chose Maya's first evening on purpose. It is one with a large lucky gain, because those are the evenings people talk about. The published studies in Section 8 are real ([how the simulation works](#more-sim)).
:::

Before we start, here is a short preview of where the chapter goes.

::: video ch01-v1
**Video 1.1** Maya's puzzle in two minutes: a preview of the whole chapter (optional; narrated in British English by two voices, Daniel and Lily; captions available). Watch it now for the map of the chapter, and again after Section 10 as a recap. The transcript below describes what is on screen, so nothing is lost on paper.
:::

## 2. How an AI assistant writes an answer | 5 min

To see how the same assistant can score 27 one evening and 20 the next morning, we need to know what it does when a customer asks a question. The surprising part is that chance plays a role every time.

::: term #lm Language model
The program inside an AI assistant. Given some text, it works out how likely each possible next piece of text is. Large ones are called **large language models**, or **LLMs**. *Picture:* the suggestions above the keyboard on your phone, made by a program that has read a great deal more.
:::

::: term #prompt Prompt
The text an assistant is given before it answers. It holds the standing instructions written by the owner, followed by the customer's question. *Picture:* the note on the counter that a new shop assistant reads before serving anyone.
:::

::: term #token Token
One piece of text, as a language model sees it: a word, part of a word, a number or a punctuation mark. The model writes its answer one token at a time. *Picture:* the tiles in a word game, laid down one after another.
:::

Suppose a customer asks Maya's assistant: "The bicycle costs £240 and there is 15% off. What do I pay?" The correct answer is £204, because 15% of 240 is 36, and 240 minus 36 is 204. The assistant begins its answer with "15% of £240 is £" and now has to choose the next token. It does not look the number up. It gives each possible token a probability, and then picks one at random, with likelier tokens picked more often. If it picks "36", the rest of the answer goes well. If it picks "24", which is 10% of 240, every step after it is built on a mistake. (Some assistants pass their sums to a calculator. Maya's does not, and Chapter 4 shows how that is done.)

::: term #sampling Sampling
Choosing the next [token](#def-token) at random, according to its probability. *Picture:* spinning a prize wheel on which some slices are much wider than others. Most assistants sample when they answer, because it makes their writing more natural. A setting called **temperature** controls how adventurous the choice is ([does temperature zero remove the luck?](#more-temp)).
:::

Figure 1.1 lets you watch this happen for the bicycle question.

**What to do.** First predict: if the assistant gives "36" a probability of 80%, how many of the next ten customers will be told the right price? Write your number down. Then press the play button once and read the answer it gives. Press it nine more times, and count.

::: fig ask
**Figure 1.1** One question, asked again and again. *Reading guide:* each bar is a token the assistant could write next, and its length is the token's probability. The highlighted bar is the token picked this time, and the sentence above the bars shows the answer that follows from it. Each dot in the bottom row is one customer: a filled blue dot was told the right price, and a hollow dot was told a wrong one. The four probabilities are invented for this example.
:::

**What you should have seen.** The question never changed and neither did the bars, but the answer did. In the first ten tries seven of the ten customers are told the right price, and after 100 tries 80 are. The assistant does not simply "know" or "not know" that 15% of £240 is £36. It has an 80% chance of getting there, and each customer gets a fresh spin of the wheel.

::: key A chance of being right
For each question, an AI assistant has a **chance** of answering correctly. For an easy question the chance may be close to 100%, and for a hard one it may be 30%. Asking again means drawing again.
:::

We can now put Maya's question more precisely. The four extra words change the prompt, and so they may change the probabilities of the tokens that follow. If they help, they raise the chance of a right answer. The trouble is that Maya cannot see the chances. She sees only how many answers came out right, and that number depends partly on luck. How much of it is luck?

## 3. Running Maya's comparison again | 5 min

The simplest way to find out how much luck there is in a result is to do the same thing again and see how far it moves. Two terms will help us describe what we see.

::: term #run Test run
One pass through all the test questions, with one answer to each. Maya's evening had two runs: one without the four words and one with them. *Picture:* one sitting of an exam.
:::

::: term #rate Success rate and gain
The **success rate** is the share of questions answered correctly in a run. Maya's first run had 21 right out of 40, a success rate of 21 ÷ 40 = 52.5%. The **gain** is the new success rate minus the old one, in **percentage points**, or *points* for short. On the first evening it was 67.5% − 52.5% = 15 points. *Picture:* the difference between two exam marks.
:::

Figure 1.2 repeats Maya's whole comparison as many times as you like. Each time, the assistant answers the same 40 questions without the four words, and then again with them.

**What to do.**

1. Press play once. You will see Maya's first evening: 21 right, then 27.
2. Press play again. This is the next morning: 22 right, then 20.
3. Before you go on, predict: if you repeat the comparison many times, will most gains be above zero, below zero, or about half and half?
4. Press *Repeat 10 times* a few times and watch where the orange dots collect. Then press *All 200*.

::: fig rerun
**Figure 1.2** Maya's comparison, repeated. *Reading guide:* each square is one of the 40 questions, always in the same place. A filled square was answered correctly, blue without the four words and orange with them. The row of dots underneath collects the gain from every comparison so far. Dots to the right of zero are comparisons in which the four words looked helpful; dots to the left are comparisons in which they looked harmful. The latest one has a dark ring.
:::

**What you should have seen.** Individual squares switch on and off from one run to the next, although nothing about the question or the assistant has changed. The gains collect around zero, with about half on each side. Over all 200 comparisons the average gain is −0.7 points, but single comparisons range from −30 to +27.5. In 38 of the 200, the four words looked at least 10 points better, and in 42 they looked at least 10 points worse.

So Maya's delight on the first evening and her disappointment the next morning have the same cause. In this simulation the four words do nothing at all. We know, because we built it that way. All the ups and downs in Figure 1.2 come from the assistant's own [sampling](#def-sampling).

::: term #variation Run-to-run variation
How much a result changes when you repeat it and change nothing. *Picture:* stepping on and off the bathroom scales and getting a slightly different weight each time.
:::

:::: pause
Suppose Maya had stopped after the first evening. What would she have told her brother, and what would she have done with her assistant?

::: solution Answer
She would have said that four words made her assistant 15 points better, and she would have kept them. She would not have been careless: she tested on 40 questions, which is more than most people do. What was missing was a sense of how far the score moves by itself, which is the subject of Section 4.
:::
::::

## 4. How big is a lucky gain? | 7 min

Maya cannot repeat her comparison 200 times, as we have just done. With a real assistant every run costs time and money. Fortunately, a short formula tells her roughly how far a score moves by luck, using a single run.

::: term #se Standard error
*Picture:* the needle on the bathroom scales trembles a little around your true weight. The **standard error**, written **SE**, says how far a score typically trembles around its true value. The true value is the success rate you would get from an endless test on questions like yours.
:::

For a run of $n$ questions with success rate $p$, written as a fraction between 0 and 1, the [standard error](#def-se) in points is

$$\mathrm{SE}=100\times\sqrt{\frac{p\,(1-p)}{n}}.\tag{1.1}$$

Read (1.1) as: "multiply the share right by the share wrong, divide by the number of questions, take the square root, and turn the result into points". The number of questions is on the bottom of the fraction, so more questions make the standard error smaller ([where the formula comes from](#more-se)).

A gain compares two runs, and both of them tremble. Its standard error is therefore larger than that of one run, by a factor of $\sqrt2\approx1.41$:

$$\mathrm{SE}_{\text{gain}}=\sqrt2\times\mathrm{SE}.\tag{1.2}$$

Let us work out how surprising Maya's 15 points really are. For the success rate $p$ we use her run without the four words, in which 21 answers out of 40 were right.

| Step | What we do, and why | Result |
|---|---|---|
| 1 | Find the success rate $p$, by dividing the right answers by the questions asked. | $21\div40=0.525$ |
| 2 | Multiply the share right by the share wrong, as (1.1) asks. | $0.525\times0.475=0.2494$ |
| 3 | Divide by the 40 questions in one run, and take the square root. | $\sqrt{0.2494\div40}=0.0790$ |
| 4 | Turn it into points. This is the SE of one run's score. | $100\times0.0790=7.9$ points |
| 5 | Multiply by $\sqrt2$, as in (1.2), because a gain compares two runs. | $1.414\times7.90=11.2$ points |
| 6 | Compare Maya's gain with this typical size of a lucky gain. | $15\div11.2=1.34$ |

::: check
When nothing has changed at all, a comparison on 40 questions typically shows a gain or a loss of about 11 points. Maya's 15 points is only 1.34 times that size. We can check the formula against Figure 1.2: the 200 gains there have a typical size of 10.6 points, close to the 11.2 we worked out by hand from a single run.
:::

As a rule of thumb, luck alone rarely produces a gain of more than **two** standard errors. It happens in about one comparison in twenty, counting gains and losses together. For Maya's test, two standard errors is 22 points. Figure 1.3 turns this into a ruler that you can hold against any result from a test like Maya's.

::: fig ruler
**Figure 1.3** The luck ruler for a comparison on 40 questions. *Reading guide:* the line shows the gain in points, drawn to scale. The dark band is one standard error on either side of zero, and the light band is two. *To remember it:* on 40 questions, anything under about 22 points could easily be luck.
:::

Maya's evening (+15) and her next morning (−5) both lie inside the bands, where luck is an easy explanation. That does not prove that the four words are useless. It means that a test of this size cannot tell, one way or the other.

:::: activity Activity 1. A longer test | 2 min
**Pencil first.** Maya writes 120 more questions, so each run now has 160. The success rate is still 0.525.

(a) What is the standard error of one run's score now? (b) What is the standard error of a gain? (c) If Maya saw a gain of 15 points on this longer test, should she take it more seriously?

::: workspace
:::

::: solution Solution
| Step | What we do, and why | Result |
|---|---|---|
| (a) | Use (1.1) with $n=160$. The top of the fraction is still 0.2494. | $100\times\sqrt{0.2494\div160}=3.9$ points |
| (b) | Multiply by $\sqrt2$, as in (1.2). | $1.414\times3.95=5.6$ points |
| (c) | Compare the gain with its standard error. | $15\div5.6=2.7$ |

**Meaning.** Yes. On 160 questions a gain of 15 points is 2.7 standard errors, well outside the two that luck usually stays within. The same gain that meant little on 40 questions means a good deal on 160.

**The common slip.** Expecting four times as many questions to cut the standard error to a quarter. It is halved, from 7.9 to 3.9 points, because of the square root in (1.1).
:::
::::

::: sitting End of sitting 1
This is a good place to stop. We have seen that an AI assistant draws its answers by chance, that a score therefore moves from run to run, and that a gain on 40 questions typically moves by about 11 points when nothing has changed. Take a break, and come back for sitting 2 (about 31 minutes). It gives you a sharper test, the code to run it, and a change that really does help Maya.
:::

# Sitting 2

## 5. The shuffle test | 5 min

Welcome back. In sitting 1 we found that Maya's 15 points could easily be luck. The ruler in Figure 1.3 is quick, but it is only a rule of thumb. In this section we ask the question directly: if the four words did nothing, how often would we see a gap as large as Maya's?

Think of Maya's evening as a pack of 80 cards, one for each answer. On each card is written "right" or "wrong". There are 21 + 27 = 48 cards that say "right" and 32 that say "wrong". The cards lie in two piles of 40, labelled "without the four words" and "with the four words".

Here is the key step. If the four words do nothing, the labels on the piles mean nothing either. Any card could just as well have landed in the other pile. So we may gather up all 80 cards, shuffle them, and deal two new piles of 40. Whatever gap appears between the new piles was made by shuffling, and by nothing else. If we do this many times, we learn what gaps look like when only luck is at work.

::: term #perm Shuffle test and p-value
A **shuffle test** mixes the results of two runs, deals them into two new groups many times, and counts how often the gap is at least as large as the real one, in either direction. That share is called the **p-value**. A small p-value means that luck alone rarely makes such a gap. *Picture:* dealing the same pack of cards again and again to see how uneven two hands can be. Statisticians call it a **permutation test**.
:::

**What to do.** Predict first: out of 100 shuffles, how many will show a gap of 15 points or more? Then use Figure 1.4. Press play once and look at the two new piles. When you are happy with what one shuffle does, press *Shuffle 100 times*, and finally *All 2,000*.

::: fig shuffle
**Figure 1.4** Shuffling Maya's 80 answers. *Reading guide:* the squares are the cards, filled for "right" and hollow for "wrong", dealt into two new piles of 40. The bars underneath count the gaps from all the shuffles so far. Orange bars are gaps of 15 points or more in either direction, at least as large as Maya's. The tiles give the number of shuffles and the share that are orange, which is the p-value.
:::

**What you should have seen.** Most shuffles give a small gap, but large ones are not rare. Of the 2,000 shuffles, 513 have a gap of 15 points or more, so the p-value is 513 ÷ 2,000 = 0.26. In plain words, if the four words did nothing, Maya would still see a gap as large as hers about one time in four.

::: key How to read a p-value
Many people treat a p-value below 0.05, one time in twenty, as a sign that something more than luck is at work. Maya's 0.26 is nowhere near it. Her evening gives her no good reason to believe in the four words.

The line at 0.05 is a habit, not a law of nature. If a wrong decision would cost you a great deal, ask for a smaller p-value.
:::

::: warning What a p-value does not tell you
A p-value of 0.26 does **not** mean that there is a 26% chance that the four words do nothing. It answers a narrower question: if they did nothing, how often would we see a gap like this one?
:::

There is one thing the shuffle test does not use. Both of Maya's runs answered the same 40 questions, so a sharper test would compare them question by question. Chapter 3 shows you how.

## 6. The same ideas in code: Python or R | 7 min

We now have everything Maya needs. The next step is to put it into a few lines of code, so that she (and you) can check any comparison in seconds. There are four short cells. Choose Python or R with the tabs at the top of any cell, and the whole page follows your choice. Press the play button to run a cell. Lines marked with a dot have a note: tap the dot to read it. You can change anything and run it again.

Maya did not stop after two comparisons. She made ten in all, over two weeks. Cell 1 holds the number of right answers in each run and works out the ten gains.

::: cell 1 Maya's ten comparisons
```python
old = [21, 22, 27, 23, 20, 23, 23, 23, 20, 24]
new = [27, 20, 24, 20, 24, 19, 24, 25, 22, 18]

gains = [100 * (b - a) / 40 for a, b in zip(old, new)]
print("gains:", *gains)
print("average gain:", sum(gains) / 10)
```
```r
old <- c(21, 22, 27, 23, 20, 23, 23, 23, 20, 24)
new <- c(27, 20, 24, 20, 24, 19, 24, 25, 22, 18)

gains <- 100 * (new - old) / 40
cat("gains:", gains, "\n")
cat("average gain:", mean(gains), "\n")
```
note old = | old <- :: Right answers out of 40 in each run without the four words. The first two are Maya's evening (21) and the next morning (22).
note new = | new <- :: Right answers in each run with the four words, in the same order: 27 on the evening, 20 the next morning.
note gains = | gains <- :: For each pair of runs: new minus old, divided by the 40 questions and multiplied by 100 to give points.
:::

**Reading the output.** The first two gains, 15 and −5, are the evening and the morning we already know. The other eight go up and down in the same way. Averaged over all ten comparisons, the gain is −0.75 points: next to nothing.

Cell 2 repeats the pencil calculation from Section 4, and compares it with how much Maya's ten gains really moved.

::: cell 2 How big is a lucky gain?
```python
from math import sqrt
from statistics import stdev

p = sum(old) / 400
se = 100 * sqrt(p * (1 - p) / 40)
print("SE of one score:", round(se, 1))
print("SE of a gain:", round(sqrt(2) * se, 1))
print("spread of Maya's gains:", round(stdev(gains), 1))
```
```r
p <- sum(old) / 400
se <- 100 * sqrt(p * (1 - p) / 40)
cat("SE of one score:", round(se, 1), "\n")
cat("SE of a gain:", round(sqrt(2) * se, 1), "\n")
cat("spread of Maya's gains:", round(sd(gains), 1), "\n")
```
note p = | p <- :: The usual success rate: 226 right answers out of 400 questions, which is 0.565.
note se = | se <- :: Equation (1.1), with 40 questions in a run.
note stdev(gains) | sd(gains) :: The standard deviation: the typical distance of the ten gains from their own average.
:::

**Reading the output.** The first two lines are 7.8 and 11.1 points. By hand we had 7.9 and 11.2, because we used one run and the cell uses all ten. The third line is the *standard deviation* of Maya's ten gains, which is their typical distance from their own average: 9.7 points. The formula predicted the size of her luck quite well.

Cell 3 is the shuffle test. It defines two small functions, `score` and `shuffle_test`, and then uses them on Maya's first evening.

::: cell 3 The shuffle test
```python
import random

def score(answers):
    return 100 * sum(answers) / len(answers)

def shuffle_test(new, old, times=2000):
    rng = random.Random(1)
    real_gap = abs(score(new) - score(old))
    cards = new + old
    as_large = 0
    for i in range(times):
        rng.shuffle(cards)
        gap = score(cards[:len(new)]) - score(cards[len(new):])
        if abs(gap) >= real_gap:
            as_large += 1
    return as_large / times

evening_old = [1] * 21 + [0] * 19
evening_new = [1] * 27 + [0] * 13
print("p-value:", round(shuffle_test(evening_new, evening_old), 2))
```
```r
score <- function(answers) 100 * sum(answers) / length(answers)

shuffle_test <- function(new, old, times = 2000) {
  set.seed(1)
  real_gap <- abs(score(new) - score(old))
  cards <- c(new, old)
  pile <- seq_along(new)
  as_large <- 0
  for (i in seq_len(times)) {
    cards <- sample(cards)
    gap <- score(cards[pile]) - score(cards[-pile])
    if (abs(gap) >= real_gap) as_large <- as_large + 1
  }
  as_large / times
}

evening_old <- rep(c(1, 0), c(21, 19))
evening_new <- rep(c(1, 0), c(27, 13))
cat("p-value:", round(shuffle_test(evening_new, evening_old), 2), "\n")
```
note def score | score <- function :: The success rate of a list of answers, where 1 means right and 0 means wrong.
note random.Random(1) | set.seed(1) :: Fixes the shuffles, so that you get the same result every time you run the cell. Try another number. (In an R script of your own, call set.seed once at the top instead.)
note real_gap = | real_gap <- :: The gap we want to test, without its sign: 15 points for the evening.
note cards = new | cards <- c(new :: Gather both piles into one pack.
note rng.shuffle | sample(cards) :: Shuffle the pack. The next line deals two new piles and measures the gap between them.
note abs(gap) >= :: Count this shuffle if its gap is at least as large as the real one, in either direction.
note evening_new = | evening_new <- :: 27 ones and 13 zeros: the run with 27 right answers.
:::

**Reading the output.** The p-value is 0.26, as in Figure 1.4. Python and R shuffle in different orders, so their counts differ slightly (513 and 516 out of 2,000), but both round to 0.26.

:::: activity Activity 2. When would you believe it? | 2 min
**Predict, then run.** In Cell 3, how many right answers out of 40 would the new run need before the p-value fell below 0.05? Write down a guess. Then change `27` and `13` in the last lines (they must add up to 40) and run the cell until you find out.

::: workspace
:::

::: solution Solution
With 21 right in the old run, the new run needs **31 right out of 40**. That is a gain of 25 points, with a p-value of about 0.03. One fewer right answer gives 0.07 in Python. In R it gives 0.053, which is printed as 0.05 but is still above the line.

**Meaning.** On 40 questions, only a very large gain stands out from luck. It is close to the two standard errors (22 points) of Figure 1.3, which is a useful check that the ruler and the test agree.

**The common slip.** Changing `27` but not `13`. The new run then has more or fewer than 40 answers, and the comparison is no longer the one you meant.
:::
::::

## 7. A change that really works | 9 min

Maya is a little disappointed, but she has one more idea. Instead of asking her assistant to breathe, she asks it to do something useful: "Work through the problem step by step". She makes ten comparisons, just as before. This time the assistant gets 285 questions right out of 400, against 226 without the instruction. That is a gain of 71.25% − 56.5% = 14.75 points.

The number should look familiar. It is almost the same gain as on that first evening. The difference is that it now rests on 400 answers from each version (40 questions, ten times each) instead of 40. To show that difference, a gain should always be reported with an error bar.

::: term #bar Error bar
A range drawn around a result. *Picture:* the "plus or minus 3 points" printed under an opinion poll. The **true gain** is the one an endless test would show, and the error bar tells you where it could reasonably be. We use a **95% interval**: if you repeated the whole experiment many times, about 95 in 100 of the ranges made this way would contain the true gain.
:::

How do we find it? Imagine two bags, one for each version of the assistant. Each bag holds 400 slips of paper, one for each answer, marked "right" or "wrong". Take a slip from the first bag, write down what it says, and put it back. Do this 400 times, and you have a new set of answers that Maya might have seen. Do the same with the second bag, and work out the gain.

Why put each slip back? If you kept them out, you would empty the bag and get the same 400 answers every time. Putting them back lets each new set come out a little different, as a new experiment would.

The computer repeats this 2,000 times and sorts the 2,000 gains. We leave out the lowest 2.5% and the highest 2.5%, and the range that remains is the error bar. The method is called the **bootstrap** ([why drawing from your own data works](#more-boot)).

::: cell 4 Error bars for both ideas
```python
def error_bar(new, old, times=2000):
    rng = random.Random(1)
    gains = []
    for i in range(times):
        a = rng.choices(new, k=len(new))
        b = rng.choices(old, k=len(old))
        gains.append(score(a) - score(b))
    gains.sort()
    cut = times // 40
    return gains[cut], gains[-cut - 1]

before = [1] * 226 + [0] * 174
for idea, right in [("deep breath", 223), ("step by step", 285)]:
    after = [1] * right + [0] * (400 - right)
    low, high = error_bar(after, before)
    print(idea, "| gain:", score(after) - score(before))
    print("   error bar:", round(low), "to", round(high))
    print("   p-value:", round(shuffle_test(after, before), 2))
```
```r
error_bar <- function(new, old, times = 2000) {
  set.seed(1)
  gains <- replicate(times, {
    a <- sample(new, replace = TRUE)
    b <- sample(old, replace = TRUE)
    score(a) - score(b)
  })
  cut <- times %/% 40
  sort(gains)[c(cut + 1, times - cut)]
}

before <- rep(c(1, 0), c(226, 174))
ideas <- c("deep breath" = 223, "step by step" = 285)
for (idea in names(ideas)) {
  after <- rep(c(1, 0), c(ideas[idea], 400 - ideas[idea]))
  bar <- error_bar(after, before)
  cat(idea, "| gain:", score(after) - score(before), "\n")
  cat("   error bar:", round(bar[1]), "to", round(bar[2]), "\n")
  cat("   p-value:", round(shuffle_test(after, before), 2), "\n")
}
```
note a = rng | a <- sample :: Draw a new set of answers from the ones we have, putting each back before the next draw.
note cut = | cut <- :: One fortieth is 2.5%. Of 2,000 gains, we leave out the lowest 50 and the highest 50.
note before = | before <- :: All ten runs without any extra instruction: 226 right out of 400.
note after = | after <- :: All ten runs with the idea being tested, as ones and zeros.
:::

**Reading the output.** Start with "take a deep breath". Its gain is −0.75 points, and its error bar runs from about −8 to 6. Zero is well inside the bar. In plain words, the four words may do nothing, and ten comparisons give no sign that they help.

Now look at "step by step". Its gain is 14.75 points, and its error bar runs from 8 to 21. The whole bar is above zero, so even the least favourable value in it is a gain worth having. The p-value is printed as 0 because none of the 2,000 shuffles made a gap that large. Luck is not impossible, but it would do this less than about once in 2,000 tries.

One caution. These are the same 40 questions, asked ten times. The answers tell us a great deal about those questions, and less about the ones that Maya did not ask.

Maya also tried three other popular tricks: saying please, offering the assistant a £20 tip, and telling it that it is an expert. Figure 1.5 shows all five ideas side by side.

::: fig forest
**Figure 1.5** Five ideas, ten comparisons each. *Reading guide:* the dot is the gain over the plain assistant, on 400 answers from each version, and the line through it is the 95% error bar. The numbers on the right are the gain and, in brackets, the two ends of the bar. Grey error bars include zero, so the idea may do nothing. The green one does not. *To remember it:* look at where the bar is, not only at the dot.
:::

Because this is a simulation, we can now look behind the curtain. "Step by step" really does help Maya's assistant, by 11.9 points on average, and that value lies inside the green error bar. The other four ideas do nothing at all. Our methods picked out the one idea that works, and raised no false alarm about the other four.

::: warning The more tricks you try, the luckier you get
Suppose Maya tests the plain assistant once, and then four tricks that do nothing, once each, on the same 40 questions. How often will at least one trick look 10 or more points better? In our simulation it happened in **427 of 1,000** attempts. Try enough tricks and one of them is bound to look like a discovery, so test the winner again before you believe it. Chapter 11 returns to this problem.
:::

Figure 1.6 is a playground for planning a fair test. Maya's next idea might be worthless or excellent, and she does not know which. How large a test does she need? The figure has three controls. The first sets how good the idea really is, which nobody could know in real life. The second sets how many different questions are in the test. The third sets how many times each version of the assistant answers all of them.

**What to do.**

1. Choose *Maya's first evening* and press play. The figure shows 400 shop owners who all run the same test on an idea that does nothing. Read off how many would celebrate.
2. Choose *A good idea, tested once*. Predict how many of the 400 will be able to show that it works. Then press play.
3. Choose *A good idea, tested properly* and compare.
4. Now change the settings yourself. What is the smallest test you would trust?

::: fig plan
**Figure 1.6** Plan a fair test. *Reading guide:* each bar counts the shop owners, out of 400, who saw a gain of that size. The dashed line is the true gain, which none of them can see. Orange bars are gains of 10 points or more, the sort that make people celebrate. The tiles below count how many would celebrate, and how many get a gain that passes the shuffle test with a p-value below 0.05.
:::

**What you should have seen.** With an idea that does nothing, tested once on 40 questions, 75 of the 400 shop owners see a gain of 10 points or more, and would celebrate. Only 1 of them passes the shuffle test, which is harder to fool. With an idea that really adds about 11 points, a single run convinces the shuffle test for only 41 of the 400. With ten runs, 375 of the 400 can show it. A small test misleads you in both directions: it makes useless ideas look good, and it hides good ones.

For step 4, here is one reasonable answer. With 100 questions and three runs of each version, 316 of the 400 shop owners can show that the good idea works. That is about four in five, a target many researchers use when they plan a study.

## 8. What the research says | 3 min

Maya is invented, but the four words are famous. Here is where they came from, and what happened when other researchers tested tricks of the same kind.

::: research Three studies worth knowing
**1. Where "take a deep breath" came from.** [Yang and colleagues](#ref-yang) at Google DeepMind asked one language model to search for better instructions for another. On a set of school maths problems, the best instruction found for the model PaLM 2-L was "Take a deep breath and work on this problem step-by-step". It scored 80.2%, against 71.8% for "Let's think step by step".

*How strong is this?* The test had 1,319 questions, so by (1.1) and (1.2) a lucky gain is only about 1.8 points, and 8.4 points is far more than luck. But this was the winner among a great many instructions tried, on a model that is now old. It also asks for step-by-step work, so it cannot tell us what the breath adds by itself.

**2. Tips and threats.** [Meincke and colleagues](#ref-tips) tested whether offering a tip to a model, or threatening it, improves its answers to hard questions. They found that it generally makes no significant difference overall, meaning none beyond what luck would produce, although it can change the result on a single question.

*How strong is this?* Each question was asked many times, which is the lesson of this chapter. It is a report rather than a journal article, and it covers models that were available in the spring of 2025.

**3. Most tests do not report their luck.** [Bean and colleagues](#ref-bean) reviewed 445 published tests of language models. Only 16% used uncertainty estimates or statistical tests to compare results.

*How strong is this?* Twenty-nine expert reviewers took part, and the work was published at NeurIPS, a leading AI conference. When you next see a claim that one AI beats another, look for the error bar. It is usually missing.
:::

So should *you* ask your assistant to take a deep breath? It is unlikely to do much harm, but nothing here gives you a reason to expect that the breath itself will help, and we have not found a study that tests those four words alone on a recent model. Asking for step-by-step work has better evidence behind it: [Kojima and colleagues](#ref-kojima) found large gains in 2022. Many recent assistants already work that way without being asked, and for them [the request adds little](#ref-cot). The only way to know for your own assistant and your own questions is to test it, and now you can.

## 9. Exercises | 4 min

:::: activity Exercise 1. A colleague's claim | 2 min
A colleague tells you: "I changed one sentence in our prompt, and the success rate went from 70% to 78% on 100 questions." Use (1.1) and (1.2) with $p=0.7$ to judge the claim. What would you say to your colleague?

::: workspace
:::

::: solution Solution
| Step | What we do, and why | Result |
|---|---|---|
| 1 | Find the gain. | $78-70=8$ points |
| 2 | Find the SE of one run from (1.1), with $p=0.7$ and $n=100$. | $100\times\sqrt{0.7\times0.3\div100}=4.6$ points |
| 3 | Find the SE of the gain from (1.2). | $1.414\times4.58=6.5$ points |
| 4 | Compare the two. | $8\div6.5=1.2$ |

**Meaning.** The gain is only 1.2 standard errors, so luck could easily explain it. A kind and useful reply is: "It looks promising. Could you run both versions a few more times, so that we can see whether it holds?"

**The common slip.** Saying that the change does not work. The test cannot tell, which is a different thing.
:::
::::

:::: activity Exercise 2. A shuffle test by hand | 2 min
An assistant answers three questions. The old version gets 1 right and the new version gets all 3 right, a gain of 67 points! Write the six results on six slips of paper: four say "right" and two say "wrong". There are 20 different ways to choose three slips for the new version's pile. In how many of them is the gap between the piles at least 2 right answers, in either direction?

::: workspace
:::

::: solution Solution
| Step | What we do, and why | Result |
|---|---|---|
| 1 | A gap of 2 means that one pile has 3 right and the other has 1, because there are 4 in all. | piles of 3 and 1 |
| 2 | Count the ways the new pile gets 3 right: choose 3 of the 4 "right" slips. | 4 ways |
| 3 | Count the ways the new pile gets 1 right: choose 1 of the 4 "right" slips, and take both "wrong" ones. | 4 ways |
| 4 | Add them, and divide by the 20 possible piles. | $8\div20=0.4$ |

**Meaning.** The p-value is 0.4. A gain of 67 points sounds enormous, but on three questions luck alone would produce a gap that large four times in ten.

**The common slip.** Counting only the four piles that favour the new version. The test counts gaps in both directions, because we would have been just as surprised by a large loss.
:::
::::

## 10. Summary, and what to do on Monday | 3 min

We began with a puzzle: the same four words made Maya's assistant look 15 points better one evening and 5 points worse the next morning. Here is what we found.

- An AI assistant draws each answer by chance, so its score moves from run to run even when nothing has changed.
- On 40 questions, a gain typically moves by about 11 points through luck alone. A longer test moves less.
- A shuffle test tells you how often luck would make a gap as large as yours. For Maya's evening the answer was about one time in four.
- An error bar shows the range of true gains that fit your data. If it includes zero, the change may do nothing.

**So which result should Maya believe?** Neither of them alone. Her ten comparisons together show no sign that the four words help, so she takes them out. She keeps "Work through the problem step by step", which has earned its place.

::: key Use it on Monday
The next time somebody shows you that a change made an AI system better:

1. Ask how many questions it was tested on, and work out the standard error with (1.1).
2. Ask for the same test to be run several more times, and look at the average. A lucky gain tends to fade, and a real one tends to stay.
3. Ask for an error bar, and check whether it includes zero.
4. Ask how many other changes were tried first.
:::

::: widget card
:::

**Keep the tools.** The shuffle test and the error bar come together in one function, `compare`, the first in the book's free companion package. The [chapter notebook](https://colab.research.google.com/github/M2LabOrg/is-it-really-better/blob/main/chapters/01-take-a-deep-breath/chapter.ipynb) shows how to use it, and includes an optional cell for testing a real assistant with your own key. R readers have [their own notebook](https://colab.research.google.com/github/M2LabOrg/is-it-really-better/blob/main/chapters/01-take-a-deep-breath/chapter-r.ipynb).

Finally, check yourself against the learning outcomes.

::: widget quiz
:::

**Next time.** Why did the assistant pick "24" when "36" was so much more likely? In Chapter 2 you will build a tiny text generator of your own, turn its temperature up and down, and watch the prize wheel from the inside.

<!-- play -->

## 11. Your turn: write the verdict (optional) | +8 min

This last part is for readers who enjoy writing code. It is outside the time budget.

**The goal.** Maya would like a function that gives her a plain verdict. Complete `verdict` so that it returns `"real"` when the new version has a positive gain **and** its p-value is below 0.05, and `"could be luck"` otherwise. It uses `score` and `shuffle_test` from Cell 3.

**How to test it.** Press play to run your version, then press the tick. The tick tries four cases, and tells you in words about the first one that is still wrong.

::: cell 5 Challenge: a plain verdict
```python
def verdict(new, old):
    gain = ...   # the score of new minus the score of old
    p = ...      # the p-value from shuffle_test
    # your rule goes here
    return "could be luck"

print(verdict(evening_new, evening_old))
```
```r
verdict <- function(new, old) {
  gain <- NA   # the score of new minus the score of old
  p <- NA      # the p-value from shuffle_test
  # your rule goes here
  "could be luck"
}

cat(verdict(evening_new, evening_old), "\n")
```
:::

::: solution One solution
In Python:

```python
def verdict(new, old):
    gain = score(new) - score(old)
    p = shuffle_test(new, old)
    if gain > 0 and p < 0.05:
        return "real"
    return "could be luck"

print(verdict(evening_new, evening_old))
```

```text
could be luck
```

In R:

```r
verdict <- function(new, old) {
  gain <- score(new) - score(old)
  p <- shuffle_test(new, old)
  if (gain > 0 && p < 0.05) "real" else "could be luck"
}

cat(verdict(evening_new, evening_old), "\n")
```

```text
could be luck
```

**What you have just done.** You have turned the argument of the whole chapter into a rule that a computer can apply: a change counts as better only when it gained, and when luck would rarely do the same.

**The common slip.** Forgetting to check the sign of the gain. In one of our simulated comparisons, telling the assistant that it is an expert *lost* 30 points, from 28 right answers to 16. Its p-value is about 0.01, so a rule that looks only at the p-value would call that loss an improvement.
:::

::: more sim How the simulation works
Each of the 40 questions has its own chance of a right answer from the plain assistant, drawn once between 30% and 95% and then kept. In every run, the computer draws a random number for each question and marks the answer right if the number falls below the chance. "Take a deep breath", "please", the tip and the expert instruction leave every chance exactly as it was. "Step by step" raises each one, by 11.9 points on average. The full code is in the chapter notebook.

In the warning box of Section 7, the plain assistant takes the test once and each of the four tricks takes it once, so all four are compared with the same plain run.
:::

::: more temp Does temperature zero remove the luck?
At a temperature of zero the assistant always takes the likeliest token, so in principle it gives the same answer every time. Two kinds of luck remain. First, many online assistants still vary a little between identical requests, because of how the calculations are shared between computers. Second, you chose these 40 questions and not another 40, and a different set would have given a different score. For a single score, the standard error in (1.1) allows for the choice of questions too, so it is still worth using. For a gain on the same questions, much of that second kind of luck cancels out, and Chapter 3 shows how to take advantage of it.
:::

::: more se Where the formula comes from
Give each answer the value 1 if it is right and 0 if it is wrong. If a fraction $p$ of answers are right, the average squared distance of these values from $p$ is $p(1-p)$, which is called the **variance**. When you average $n$ independent answers, the variance of the average is $p(1-p)/n$. The square root brings it back to the original scale, and multiplying by 100 turns it into points.

For a gain, the variances of the two runs add up: $\mathrm{SE}^2+\mathrm{SE}^2=2\,\mathrm{SE}^2$. The square root of that is $\sqrt2\times\mathrm{SE}$, which is (1.2).

Formula (1.1) treats the 40 questions as a fresh sample each time. Maya reuses the same 40, and some are always easy or always hard, so her score moves a little less than (1.1) says: 7.2 points instead of 7.8. The formula errs on the safe side.
:::

::: more boot Why drawing from your own data works
Ideally, Maya would write thousands of new questions and repeat the whole experiment. She cannot, but the answers she has are her best picture of what those questions would show. Drawing from them at random, and putting each one back, imitates collecting new data of the same kind. The spread of the results tells her how much her gain could have differed. The method was introduced by Bradley [Efron in 1979](#ref-efron).

One caution: ten runs of the same 40 questions are not quite as informative as 400 different questions. The error bar here is reliable for Maya's 40 questions and others very like them. Chapter 6 shows how to allow for repeated questions, and [Miller (2024)](#ref-miller) gives a clear account for AI tests.
:::

::: ref yang Yang and colleagues (2024)
C. Yang, X. Wang, Y. Lu, H. Liu, Q. V. Le, D. Zhou and X. Chen, *Large Language Models as Optimizers*, ICLR 2024 (first posted September 2023). The scores quoted are in Table 1. [arXiv:2309.03409](https://arxiv.org/abs/2309.03409)
:::

::: ref tips Meincke and colleagues (2025)
L. Meincke, E. Mollick, L. Mollick and D. Shapiro, *Prompting Science Report 3: I'll pay you or I'll kill you -- but will you care?*, August 2025. [arXiv:2508.00614](https://arxiv.org/abs/2508.00614)
:::

::: ref kojima Kojima and colleagues (2022)
T. Kojima, S. S. Gu, M. Reid, Y. Matsuo and Y. Iwasawa, *Large Language Models are Zero-Shot Reasoners*, 2022. [arXiv:2205.11916](https://arxiv.org/abs/2205.11916)
:::

::: ref cot Meincke and colleagues (2025), on step-by-step prompts
L. Meincke, E. Mollick, L. Mollick and D. Shapiro, *Prompting Science Report 2: The Decreasing Value of Chain of Thought in Prompting*, June 2025. [arXiv:2506.07142](https://arxiv.org/abs/2506.07142)
:::

::: ref bean Bean and colleagues (2025)
A. M. Bean and colleagues, *Measuring what Matters: Construct Validity in Large Language Model Benchmarks*, NeurIPS 2025 Datasets and Benchmarks. The 16% figure is in the Results section. [arXiv:2511.04703](https://arxiv.org/abs/2511.04703)
:::

::: ref miller Miller (2024)
E. Miller, *Adding Error Bars to Evals: A Statistical Approach to Language Model Evaluations*, November 2024. [arXiv:2411.00640](https://arxiv.org/abs/2411.00640)
:::

::: ref efron Efron (1979)
B. Efron, "Bootstrap methods: another look at the jackknife", *The Annals of Statistics* 7(1), 1 to 26. [doi:10.1214/aos/1176344552](https://doi.org/10.1214/aos/1176344552)
:::
