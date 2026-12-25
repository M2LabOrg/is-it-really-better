::: unit
Chapter 1 of 12 · Part A: How an LLM answers · two sittings
:::

# Chapter 1. Does "take a deep breath" make AI smarter?

::: video ch01-v0
**Video 1.0** Welcome to Chapter 1 (about 30 seconds, captions available). A presenter introduces Maya's puzzle and what you will be able to do by the end of the chapter. The presenter is an AI avatar made with Google Vids, and everything said is also in Section 1.
:::

::: route
:::

::: budget
**Nine short stops, one on screen at a time.** Each one ends with a recap and one quick question, and adds something to Maya's shop. Stop whenever you like, because your place is kept. If you prefer one long page, use *Show all on one page* above.

**Two sittings of main text: about 33 minutes, then about 40.** Sitting 1 needs only a pencil and some paper. Sitting 2 adds a few short pieces of code, in Python or in R, which run in this page with nothing to install. The pills along the way are optional, and each one shows its own length. Those marked *Video* and *New to this?* help if the ideas are new to you. Those marked *Go deeper* are for readers who know some statistics already.

| Sitting 1: why one result can mislead you | minutes |
|---|---|
| 1. Introduction and learning outcomes | 8 |
| 2. How an AI assistant writes an answer | 8 |
| 3. Running Maya's comparison again | 8 |
| 4. How large a gain can chance make? | 9 |
| **Sitting 1 total** | **33** |

| Sitting 2: telling a real gain from chance | minutes |
|---|---|
| 5. The shuffle test | 7 |
| 6. The same ideas in code: Python or R | 8 |
| 7. A change that really works | 13 |
| 8. What the research says | 3 |
| 9. Exercises | 5 |
| 10. Summary, and what to do on Monday | 4 |
| **Sitting 2 total** | **40** |
| 11. Your turn: write the verdict (optional) | +8 |
:::

# Sitting 1

## 1. Introduction and learning outcomes | 8 min

Maya runs a small online shop that sells refurbished bicycles. An **AI assistant**, a program that you write to in ordinary words and that writes back, answers her customers' everyday sums: what is 15% off £240, and what do two tyres and a pump come to?

One evening Maya reads that four extra words, "Take a deep breath", make AI better at maths. She decides to find out. She has a test of 40 sums, and she knows the correct answer to each one. She gives all 40 to her assistant, and it gets 21 of them right. Then she adds the four words to the assistant's instructions and gives it the same 40 sums again. This time it gets 27 right. Maya is delighted.

The next morning she repeats both tests to show her brother. Without the four words, the assistant now gets 22 of the 40 sums right. With them, it gets only 20. Nobody has changed anything overnight.

::: fig story
**Figure 1.1** Maya's test, on the evening and again the next morning. *Reading guide:* follow the arrows from the top. The same 40 sums go to the assistant twice, once without the four words and once with them, and Maya counts the right answers. Each strip below has 40 squares, one for each sum. A filled square is a right answer. *To remember it:* the same test on the same assistant gave a different score.
:::

The sums are the same, the assistant is the same, and so are the four words. So which result should Maya believe? Take her place for a minute. There is no wrong choice here, and you can come back and try the others.

::::: choice first You are Maya. What do you do next?
You have two results that disagree, and customers are writing to your assistant at this moment.

:::: path keep Keep the four words, and get on with the day
You leave the four words in. They cost nothing, and the first evening was so promising. A month later your brother asks how much they have helped. You open your notes and find the same two results as before, 15 points up and 5 points down. Customers have been busy, but nobody has been counting. You have been using the words for a month, and you know no more about them than you did on day one.

**What you take with you:** using something is not the same as testing it.
::::

:::: path again Run the same comparison once more | analyst
You make a pot of tea and repeat both tests, changing nothing. This time the assistant gets 27 of the 40 sums right *without* the four words, and 24 *with* them. The best score of the first evening has come back, on the wrong side. You now have three comparisons and three different answers.

**What you take with you:** the score moves even when nothing has changed. Section 2 explains why.
::::

:::: path longer Write a longer test first
You spend the weekend writing 120 more sums, so that you have 160. It is dull work, but it feels like the serious thing to do. Then a doubt creeps in. If 40 sums were too few, how do you know that 160 are enough?

**What you take with you:** a longer test is steadier, and a short formula tells you by how much. You will find it in Section 4, where Maya writes exactly this test.
::::
:::::

### Why this matters beyond Maya's shop

The same question comes up in companies, hospitals, universities and public services. People there write instructions for AI, build small AI helpers called *agents*, and collect them in shared libraries so that colleagues can use them. The aim is a good one: solve a problem once, and save everybody else the time. But many people worry about the results. If a hundred colleagues use the same instructions, will they all get work of the same standard?

The worry is reasonable, because an AI assistant is not like most of the software we are used to. A calculator is **deterministic**: the same input always gives the same output. Most AI assistants are **stochastic**: chance plays a part, so the same input can give different outputs. That does not make them useless. It does mean that one good result is not enough to go on, whether you are choosing four words for a shop or instructions for a whole company.

:::: pill watch ch01-v1 Deterministic or stochastic? | 1.5 min
::: video ch01-v1
**Video 1.1** Deterministic or stochastic? Everyday examples of each, why an AI assistant belongs with the stochastic ones, and what the setting called *temperature* does (narrated by Daniel, captions and a transcript available).
:::
::::

:::: pill new words1 New words: AI assistant, deterministic, stochastic | 1 min
::: term #assistant AI assistant
A computer program that you write to in ordinary words, and that writes back. Maya's assistant sits on her shop's website and answers questions from customers. ChatGPT, Claude and Gemini are well-known assistants of this kind. *Picture:* a new shop assistant who answers by text message, day and night.
:::

::: term #deterministic Deterministic
A system is **deterministic** when the same input always gives the same output. *Picture:* a calculator. Type 240 × 15% today or next year, and it shows 36.
:::

::: term #stochastic Stochastic
A system is **stochastic** when chance plays a part, so that the same input can give different outputs. *Picture:* rolling a die. You throw it in the same way, and the number keeps changing.
:::

::: fig kinds
**Figure 1.2** Two kinds of system. *Reading guide:* in each half, the same input goes in three times, and the three outputs are shown on the right. *To remember it:* a calculator repeats itself, and an AI assistant may not.
:::
::::

### What you will learn

You have probably been in Maya's position. Some new wording, a new model or a new setting looks better the first time you try it, and you have to decide whether to keep it. This chapter gives you a way to decide. It assumes nothing about AI or statistics beyond averages and percentages.

::: key Learning outcomes
By the end of this chapter you should be able to:

1. explain why an AI assistant can answer the same question correctly on one try and wrongly on the next;
2. estimate how large a gain chance alone can produce, using one short formula;
3. use a shuffle test and an error bar to judge whether a change really made an assistant better.
:::

::: aside Where the numbers come from
Maya, her shop and her assistant are invented for teaching. The assistant's results come from a computer simulation, and no real AI model was tested for this chapter. We built the simulation, so we know the truth about each change Maya tries, and at the end we can check whether our methods found it.

We chose Maya's first evening on purpose. It is an evening on which chance happened to produce a large gain, and that is how such claims reach us in real life. Somebody whose first test shows a big improvement tells everyone about it. Somebody whose first test shows nothing usually says nothing. The published studies in Section 8 are real.
:::

:::: pill deep sim How the simulation works | 1 min
Each of the 40 questions has its own probability of a right answer from the plain assistant, drawn once between 30% and 95% and then kept. In every run, the computer draws a random number for each question and marks the answer right if the number falls below that probability. "Take a deep breath", "please", the tip and the expert instruction leave every probability exactly as it was. "Step by step" raises each one, by 11.9 points on average. The full code is in the chapter notebook.

In the warning box of Section 7, the plain assistant takes the test once and each of the four tricks takes it once, so all four are compared with the same plain run.
::::

Before we start, here is a short preview of where the chapter goes. You can also come back to it after Section 10, as a recap.

::: video ch01-v2
**Video 1.2** Maya's puzzle: a preview of the whole chapter in about two and a half minutes (narrated by Daniel and Lily, captions and a transcript available).
:::

::::: stop puzzle Maya's puzzle
- The same four words gained 15 points on the first evening and lost 5 points the next morning.
- A calculator is deterministic. An AI assistant is stochastic, because chance plays a part in every answer.
- One good result is not enough to go on.

?? Maya's spreadsheet adds up the day's sales. She runs it twice on the same numbers. What should she expect?
+ The same total both times :: Yes. A spreadsheet is deterministic: the same input always gives the same output.
- Two slightly different totals :: That can happen with a stochastic system, such as an AI assistant. No chance is involved when a spreadsheet adds up.
- A better total the second time :: Nothing has changed between the two runs, so there is nothing to make the second one better.

**In the shop.** The sign is up and the lamp is lit. Maya is open for questions.
:::::

## 2. How an AI assistant writes an answer | 8 min

With the four words added, Maya's assistant got 27 of the 40 sums right one evening, and only 20 of the same 40 the next morning. To see how that can happen, we follow a single question from the moment a customer sends it.

The customer writes: "The bicycle costs £240 and there is 15% off. What do I pay?" The correct answer is £204, because 15% of 240 is 36, and 240 minus 36 is 204. The assistant answers in four steps.

1. **It is given a prompt.** The prompt is all the text the assistant reads before it answers: the instructions Maya wrote, followed by the customer's question.
2. **A language model works out what could come next.** This is the program inside the assistant. It does not give one answer. It gives a list of possible next pieces of text, and says how likely each one is.
3. **The answer grows one token at a time.** A token is one such piece: a word, part of a word, a number or a punctuation mark.
4. **Each token is picked by chance.** The likeliest token is picked most often, but not always. This is called **sampling**, and a setting called the **temperature** decides how often an unlikely token gets through.

:::: pill watch ch01-v3 How an assistant writes an answer | 1.25 min
::: video ch01-v3
**Video 1.3** How an assistant writes an answer: from the customer's question to the price, and why the next customer may be told something else (narrated by Lily, captions and a transcript available).
:::
::::

:::: pill new words2 New words, with pictures: prompt, language model, token | 2 min
::: term #prompt Prompt
All the text an assistant is given before it answers. It holds the standing instructions written by the owner, followed by the customer's question. *Picture:* the note on the counter that a new shop assistant reads before serving anyone.
:::

::: fig prompt
**Figure 1.3** What is in a prompt. *Reading guide:* the owner writes the top part once, and it is sent with every question. The customer writes the bottom part. The four extra words go into the owner's part. *To remember it:* the assistant reads the instructions and the question together, as one piece of text.
:::

::: term #lm Language model
The program inside an AI assistant. Given some text, it works out how likely each possible next piece of text is. Large ones are called **large language models**, or **LLMs**. *Picture:* the suggestions above the keyboard on your phone, made by a program that has read a great deal more.
:::

::: fig lm
**Figure 1.4** What a language model does. *Reading guide:* text goes in at the top. A list of possible next pieces comes out at the bottom, each with a probability. *To remember it:* a language model does not give one answer. It gives a list of possibilities, and says how likely each one is.
:::

::: term #token Token
One piece of text, as a language model sees it: a word, part of a word, a number or a punctuation mark. *Picture:* the tiles in a word game, laid down one after another.
:::

::: fig tokens
**Figure 1.5** An answer made of tokens. *Reading guide:* each tile is one token, and the assistant lays them down from left to right. The dashed tile is the one it has to choose next. The tiles are drawn to show the idea. Each language model cuts text into tokens in its own way. *To remember it:* the assistant writes one tile, looks at everything so far, and only then writes the next.
:::
::::

Suppose the assistant has written "15% of £240 is £" and must choose the next token. It does not look the number up, and it does not use a calculator. (Some assistants pass their sums to a calculator. Maya's does not, and Chapter 4 shows how that is done.) It has a list of possible tokens, and Figure 1.6 draws the list as a prize wheel.

::: fig wheel
**Figure 1.6** Sampling at three temperatures. *Reading guide:* each wheel shows the same four tokens, and the width of a slice is the token's probability. The blue slice is the right number, 36. The grey slices are the wrong ones. The middle wheel is the one Maya's assistant uses. *To remember it:* turn the temperature up, and the wrong slices grow.
:::

If the wheel stops on "36", the rest of the answer goes well. If it stops on "24", which is 10% of 240, every step after it is built on a mistake.

:::: pill new words2b New words: sampling and temperature | 0.5 min
::: term #sampling Sampling
Choosing the next [token](#def-token) at random, according to its probability. *Picture:* spinning a prize wheel on which some slices are much wider than others.
:::

::: term #temperature Temperature
A setting that controls how much chance is allowed when the assistant picks a token. At a low temperature the likeliest token wins almost every time. At a high temperature unlikely tokens are picked more often. *Picture:* a dial that makes the narrow slices of the wheel wider.
:::
::::

:::: pill deep temp Temperature as a formula, and what is left at temperature zero | 1.5 min
A language model gives each possible token $i$ a score $z_i$, called a *logit*. At temperature $T$ the probabilities are

$$P_i(T)=\frac{e^{z_i/T}}{\sum_j e^{z_j/T}},\qquad\text{so}\qquad P_i(T)\propto P_i(1)^{1/T}.$$

That is how Figure 1.6 was drawn. At $T=2$ we take the square root of each probability and divide by the total: $\sqrt{0.80}=0.894$, out of a total of $1.665$, gives 54% for "36". Many systems also cut off the least likely tokens before they draw (*top-k* and *top-p* sampling).

At a temperature of zero the assistant always takes the likeliest token, so in principle it gives the same answer every time. Two kinds of chance remain. First, many online assistants still vary a little between identical requests, because of how the calculations are shared between computers. Second, you chose these 40 questions and not another 40, and a different set would have given a different score. For a single score, the standard error in (1.1) allows for the choice of questions too, so it is still worth using. For a gain on the same questions, much of that second kind of chance cancels out, and Chapter 3 shows how to take advantage of it.
::::

### Try it yourself

Figure 1.7 lets you be the customer. You ask the bicycle question, the wheel spins, and you read the answer. Then you ask again.

:::: activity Activity 1. Ask the same question ten times | 2 min
1. **Look at the four bars.** They show how likely each number is. "36" is right, and its bar says 80%. The other three are wrong.
2. **Predict.** If ten customers ask this question, how many will be told the right price, £204? Write your number down.
3. **Press play once.** One bar lights up. That is the number the assistant picked, and the sentence above the bars shows what the customer was told.
4. **Press play nine more times**, or press *Ask 10 times*. Each customer adds one dot at the bottom: filled if the price was right, hollow if it was wrong. Count the filled dots.
::::

::: fig ask
**Figure 1.7** One question, asked again and again. *Reading guide:* read it from top to bottom. First the question, which never changes. Then the answer this customer was told. Then the four numbers the assistant could have picked, with their probabilities. Last, one dot for each customer so far. The four probabilities are invented for this example.
:::

**What you should have seen.** The question never changed and neither did the bars, but the answer did. If you started from the beginning, seven of your first ten customers were told £204, and three were told a wrong price. Perhaps you predicted eight, because 80% of 10 is 8. Eight is what happens on average, and any single group of ten can have a few more or a few less. Ask 100 times, and 80 customers are told the right price.

::: key The probability of a right answer
An AI assistant does not simply "know" or "not know" the answer to a question. For each question it has a **probability** of answering correctly. For an easy question this may be close to 100%, and for a hard one it may be 30%. Every time you ask, the wheel is spun again.
:::

### What Maya can see, and what she cannot

The four extra words change the prompt, and so they may change the probabilities of the tokens that follow. If they help, they raise the probability of a right answer. But Maya cannot see the probabilities. She sees only how many answers came out right.

::: fig iceberg
**Figure 1.8** The score and what lies beneath it. *Reading guide:* the part above the water is what Maya can see, which is the score of one test. The part below the water is hidden from her: the probability of a right answer for each question, and the part that chance played that evening. *To remember it:* a score is the visible tip, and chance is hidden underneath.
:::

A high score may mean that the hidden probabilities are high. It may also mean that chance helped that evening. So how much of the score is chance? Section 3 shows how to find out.

::::: stop answers How an assistant answers
- An assistant writes its answer one token at a time, and picks each token by chance.
- Each question has a probability of a right answer. Asking again does not change it.
- Maya can see the score. The probabilities stay hidden from her.

?? The assistant answers a certain question correctly 80% of the time. Ten customers ask it. How many are told the right answer?
- Exactly eight, in every group of ten :: Eight is what happens on average. A single group of ten can have a few more or a few less.
+ About eight, but it varies from one group of ten to the next :: Yes. Each answer is a new draw, so the count moves even though the 80% does not.
- All ten, because it knows the answer :: Knowing is not all or nothing here. Two answers in ten are wrong on average.

**In the shop.** The assistant has its own screen on the counter, and it still has some doubts about the price.
:::::

## 3. Running Maya's comparison again | 8 min

The simplest way to find out how much of a result is chance is to do the same thing again, change nothing, and see how far the result moves. You may have done this with bathroom scales: step off, step on again, and the number is a little different, although you are not.

:::: pill watch ch01-v4 Do it again, and see how far it moves | 1 min
::: video ch01-v4
**Video 1.4** Do it again, and see how far it moves: bathroom scales, Maya's 40 sums, and the scores of 200 test runs (narrated by Daniel, captions and a transcript available).
:::
::::

We need two words to describe what we see. A **test run** is one pass through all 40 questions. The **gain** is the share of right answers in the new run minus the share in the old one, in *percentage points*, or *points* for short.

::: fig gain
**Figure 1.9** Maya's gain on the first evening. *Reading guide:* each strip is one test run of 40 questions, and the filled part is the share she got right. Without the four words it is 21 ÷ 40 = 52.5%. With them it is 27 ÷ 40 = 67.5%. The bracket marks the difference: 67.5 − 52.5 = 15 points. *To remember it:* a gain above zero means the new version scored higher, and a gain below zero means it scored lower.
:::

On 40 questions, one more right answer adds 1 ÷ 40 = 2.5 points. So a gain of 15 points is 6 more right answers, and a gain of −5 points is 2 fewer.

:::: pill new words3 New words: test run, success rate, gain, run-to-run variation | 1 min
::: term #run Test run
One pass through all the test questions, with one answer to each. Maya's evening had two runs: one without the four words and one with them. *Picture:* one sitting of an exam.
:::

::: term #rate Success rate and gain
The **success rate** is the share of questions answered correctly in a run. The **gain** is the new success rate minus the old one, in **percentage points**, or *points* for short. *Picture:* the difference between two exam marks.
:::

::: term #variation Run-to-run variation
How much a result changes when you repeat it and change nothing. *Picture:* stepping on and off the bathroom scales and getting a slightly different weight each time.
:::
::::

Figure 1.10 repeats Maya's whole comparison as many times as you like. Each time, the assistant answers the same 40 questions without the four words, and then again with them.

:::: activity Activity 2. Repeat the comparison | 3 min
1. **Press play once.** You will see Maya's first evening: 21 right, then 27.
2. **Press play again.** This is the next morning: 22 right, then 20.
3. **Predict.** If you repeat the comparison many times, will most gains be above zero, below zero, or about half and half?
4. **Press *Repeat 10 times*** a few times, and watch where the orange dots collect.
5. **Press *All 200*.**
::::

:::: pill watch ch01-v5 A tour of Figure 1.10 | 1 min
::: video ch01-v5
**Video 1.5** A tour of Figure 1.10: what to press, and what to look for (narrated by Lily, captions and a transcript available). It gives away the ending, so make your prediction in step 3 first.
:::
::::

::: fig rerun
**Figure 1.10** Maya's comparison, repeated. *Reading guide:* each square is one of the 40 questions, always in the same place. A filled square was answered correctly, blue without the four words and orange with them. Each dot underneath is one whole comparison, and its place on the line is the gain. A dot at +15 means 6 more right answers with the four words, and a dot at −15 means 6 fewer. The latest dot has a dark ring.
:::

**What you should have seen.** Individual squares switch on and off from one run to the next, although nothing about the question or the assistant has changed. The gains collect around zero, with about half on each side. Over all 200 comparisons the average gain is −0.7 points, but single comparisons range from −30 to +27.5. In 38 of the 200, the four words looked at least 10 points better, and in 42 they looked at least 10 points worse.

So Maya's delight on the first evening and her disappointment the next morning have the same cause. In this simulation the four words do nothing at all. We know, because we built it that way. All the ups and downs in Figure 1.10 come from the assistant's own sampling.

### Chance is not the same as bias

Chance pushes a result up one day and down the next. **Bias** is an error that pushes results in the same direction every time, like bathroom scales that always show two kilograms too much. Repeating a test averages out chance. It does not remove bias.

::: fig bias
**Figure 1.11** Chance and bias on a target. *Reading guide:* the centre of each target is the truth, and each dot is one result. On the left, chance scatters the dots around the centre, so their average is close to the truth. On the right, the dots are close together but all pulled to one side, so their average is wrong. *To remember it:* chance scatters, bias shifts.
:::

Here are three ways in which bias could creep into Maya's comparison:

- She gives the assistant with the four words an easier set of sums. Then it looks better every time, whatever the words do.
- She marks the answers herself, and is a little kinder to the version she hopes will win.
- She repeats the test until the four words look good, and then stops and tells everybody about that evening only.

The first two are prevented by using the same questions and the same marking for both versions, as Maya did. The third is the one that catches most people. The cure is to decide in advance how many runs to make, and to report them all. We come back to it in Section 7.

:::: pill deep bias Chance and bias in one equation | 1 min
Let $\theta$ be the true gain and $\hat\theta$ the gain that a test reports. The average squared error splits into two parts:

$$E\big[(\hat\theta-\theta)^2\big]=\underbrace{\mathrm{SE}^2}_{\text{chance}}+\underbrace{\big(E[\hat\theta]-\theta\big)^2}_{\text{bias, squared}}.$$

More questions and more runs shrink the first part only. That is why the third trap in the list is so persistent: stopping when the result looks good makes the expected gain positive even if the true gain is zero, and adding more evenings under the same rule does not correct it.
::::

:::: pause
Suppose Maya had stopped after the first evening. What would she have told her brother, and what would she have done with her assistant?

::: solution Answer
She would have said that four words made her assistant 15 points better, and she would have kept them. She would not have been careless: she tested on 40 questions, which is more than most people do. What was missing was a sense of how far the score moves by itself, which is the subject of Section 4.
:::
::::

::::: stop again Run it again
- Repeat a test and change nothing, and you see how far the score moves by itself.
- A gain is the new success rate minus the old one, in points. On 40 questions, one more right answer adds 2.5 points.
- Repeating averages out chance. It does not remove bias.

?? Maya gives the version with the four words an easier set of sums, and repeats the whole test ten times. What does the repeating do?
- It solves the problem, because chance averages out :: Chance does average out, but the easier sums help the same version every time.
+ It makes the average steadier, and still unfair :: Yes. The easier sums are a bias. They push the result the same way in every run.
- It makes the assistant deterministic :: The assistant still draws every token by chance, however often she repeats the test.

**In the shop.** A chart of Maya's repeated tests goes up on the wall, with one dot for each comparison.
:::::

## 4. How large a gain can chance make? | 9 min

Maya cannot repeat her comparison 200 times, as we have just done. With a real assistant every run costs time and money. Fortunately, a short formula tells her roughly how far a score moves by chance, using a single run. We take it in three steps: the idea, the formula, and a rule for using it.

### The idea: the standard error

::: term #se Standard error
The **true success rate** is the one you would get from an endless test on questions like yours. One test run gives a score a little above it or a little below. The **standard error**, written **SE**, is the typical distance between the score of a run and that true value. *Picture:* how far the needle on the bathroom scales usually is from your true weight.
:::

:::: pill watch ch01-v6 The standard error | 1 min
::: video ch01-v6
**Video 1.6** The standard error: how far a score usually lands from its true value, and what a longer test does to it (narrated by Daniel, captions and a transcript available).
:::
::::

### The formula

The formula uses two numbers that Maya already has: $n$, the number of questions in the run, and $p$, the success rate written as a fraction between 0 and 1. For her run without the four words, $n=40$ and $p=21\div40=0.525$. The standard error of one score, in points, is

$$\mathrm{SE}=100\times\sqrt{\frac{p\,(1-p)}{n}}.\tag{1.1}$$

Read (1.1) as: "multiply the share right by the share wrong, divide by the number of questions, take the square root, and turn the result into points". The number of questions is on the bottom of the fraction, so more questions make the standard error smaller.

A gain compares two runs, and both of them move. Its standard error is therefore larger than that of one run, by a factor of $\sqrt2\approx1.41$:

$$\mathrm{SE}_{\text{gain}}=\sqrt2\times\mathrm{SE}.\tag{1.2}$$

With Maya's numbers, (1.1) gives 7.9 points for one score and (1.2) gives 11.2 points for a gain. In other words, when nothing has changed at all, a comparison on 40 questions typically shows a gain or a loss of about 11 points. Maya's 15 points is only $15\div11.2=1.34$ times that size.

:::: pill watch ch01-v7 The formula, one piece at a time | 1 min
::: video ch01-v7
**Video 1.7** The formula, one piece at a time, built up with the numbers from Maya's first run (narrated by Lily, captions and a transcript available).
:::
::::

:::: pill new steps4 Maya's numbers, step by step | 1 min
| Step | What we do, and why | Result |
|---|---|---|
| 1 | Find the success rate $p$, by dividing the right answers by the questions asked. | $21\div40=0.525$ |
| 2 | Multiply the share right by the share wrong, as (1.1) asks. The share wrong is $1-0.525=0.475$. | $0.525\times0.475=0.2494$ |
| 3 | Divide by the 40 questions in one run, and take the square root. | $\sqrt{0.2494\div40}=0.0790$ |
| 4 | Turn it into points. This is the SE of one run's score. | $100\times0.0790=7.9$ points |
| 5 | Multiply by $\sqrt2$, as in (1.2), because a gain compares two runs. | $1.414\times7.90=11.2$ points |
| 6 | Compare Maya's gain with its standard error. | $15\div11.2=1.34$ |
::::

::: check
Figure 1.10 lets us check the formula. The 200 gains there have a typical size of 10.6 points, close to the 11.2 we worked out by hand from a single run.
:::

:::: pill deep se Where the formula comes from, and why it errs on the safe side | 1 min
Give each answer the value 1 if it is right and 0 if it is wrong. If a fraction $p$ of answers are right, the average squared distance of these values from $p$ is $p(1-p)$, which is called the **variance**. When you average $n$ independent answers, the variance of the average is $p(1-p)/n$. The square root brings it back to the original scale, and multiplying by 100 turns it into points.

For a gain, the variances of the two runs add up: $\mathrm{SE}^2+\mathrm{SE}^2=2\,\mathrm{SE}^2$. The square root of that is $\sqrt2\times\mathrm{SE}$, which is (1.2).

Formula (1.1) treats the 40 questions as a fresh sample each time. Maya reuses the same 40, and some are always easy or always hard, so her score moves a little less than (1.1) says: 7.2 points instead of 7.8. The formula errs on the safe side.
::::

### The rule: two standard errors

How many standard errors should make us take notice? In the 200 comparisons of Figure 1.10 nothing had changed, so every gain was made by chance. One standard error either side of zero is about 11 points, and 142 of the 200 gains lie within it. Two standard errors is about 22 points, and 192 of the 200 lie within it. Only 8 lie outside.

::: key The two-standard-error rule
When nothing has changed, chance alone rarely produces a gain of **more than two standard errors**. It happens in about one comparison in twenty, counting gains and losses together. A gain inside two standard errors may be chance. A gain well outside them deserves your attention.
:::

:::: pill watch ch01-v8 How large is too large for chance? | 0.75 min
::: video ch01-v8
**Video 1.8** How large is too large for chance? The 200 gains from Figure 1.10, measured in standard errors (narrated by Daniel, captions and a transcript available).
:::
::::

Figure 1.12 turns the rule into a ruler that you can hold against any result from a test like Maya's.

::: fig ruler
**Figure 1.12** The chance ruler for a comparison on 40 questions. *Reading guide:* the line shows the gain in points, drawn to scale. The dark band is one standard error on either side of zero, and the light band is two. *To remember it:* on 40 questions, anything under about 22 points could easily be chance.
:::

Maya's evening (+15) and her next morning (−5) both lie inside the bands, where chance is an easy explanation. That does not prove that the four words are useless. It means that a test of this size cannot tell, one way or the other.

:::: activity Activity 3. A longer test | 2 min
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

**Meaning.** Yes. On 160 questions a gain of 15 points is 2.7 standard errors, well outside the two that chance usually stays within. The same gain that meant little on 40 questions means a good deal on 160.

**The common slip.** Expecting four times as many questions to cut the standard error to a quarter. It is halved, from 7.9 to 3.9 points, because of the square root in (1.1).
:::
::::

::::: choice friend A friend has good news. What do you say?
You are still Maya. Your friend Tom runs a café, and has an AI assistant of his own. "Forget breathing," he says. "Offer yours a £20 tip. Mine went from 20 right out of 40 to 28. That's 20 points!" You reach for the chance ruler.

:::: path copy "Thank you, I'll try it tonight"
That evening the tip scores 25 of 40, against 21 without it, a gain of 10 points. The next morning it scores 20, against 22 without it, a loss of 5. You have seen this film before.

**What you take with you:** 20 points lies inside the light band of Figure 1.12, so Tom's result could be chance. So could both of yours.
::::

:::: path drop "It's inside the two bands, so it doesn't work"
Tom looks hurt. "How do you know?" he asks. You look at the ruler again, and you do not know. His gain is 20 ÷ 11.2 = 1.8 standard errors. Chance could have made it, but so could a tip that really helps.

**What you take with you:** a small test that shows nothing clear has not shown that there is nothing there.
::::

:::: path ask "How did you test it?" | analyst
"Properly!" says Tom. "Forty questions, once with the tip and once without." You ask whether he tried anything else. "Oh, lots. Capital letters, flattery, a sad story about my cat. About eight other things. The tip was the only one worth mentioning."

**What you take with you:** the best of nine tries is bound to look good. It is the third kind of bias from Section 3, and it comes back in Section 7.
::::
:::::

::: sitting End of sitting 1
This is a good place to stop. We have seen that an AI assistant is stochastic: it picks its words by chance, so a score moves from run to run. We have seen that a gain on 40 questions typically moves by about 11 points when nothing has changed, and that more than 22 points would be unusual. Take a break, and come back for sitting 2 (about 40 minutes). It gives you a sharper test, the code to run it, and a change that really does help Maya.
:::

::::: stop chance How big can chance be?
- The standard error is the typical distance between a score and its true value.
- On 40 questions, chance alone typically moves a gain by about 11 points.
- Chance alone rarely makes a gain of more than two standard errors, which is about 22 points here.

?? You want to halve the standard error of a test. How many questions do you need?
- Twice as many :: Twice as many questions divide the standard error by about 1.4, because of the square root in (1.1).
+ Four times as many :: Yes. The square root of 4 is 2, so four times as many questions halve the standard error.
- The same number, with harder questions :: The number of questions is what matters most in (1.1). Changing the questions gives you a different test.

**In the shop.** The chance ruler hangs under the chart, ready for the next claim.
:::::

# Sitting 2

## 5. The shuffle test | 7 min

Welcome back. In sitting 1 we found that chance could easily have made Maya's gain of 15 points. The ruler in Figure 1.12 is quick, but it is only a rule of thumb. In this section we ask the question directly: if the four words did nothing, how often would we see a gap as large as Maya's?

Think of Maya's first evening as a pack of 80 cards, one for each answer. On each card is written "right" or "wrong". Without the four words 21 answers were right, and with them 27, so 21 + 27 = 48 cards say "right" and the other 32 say "wrong". The cards lie in two piles of 40, labelled "without the four words" and "with the four words".

Here is the key step. If the four words do nothing, the labels on the piles mean nothing either. Any card could just as well have landed in the other pile. So we may gather up all 80 cards, shuffle them, and deal two new piles of 40. Whatever gap appears between the new piles was made by shuffling, and by nothing else.

::: fig idea
**Figure 1.13** The shuffle test. *Reading guide:* start at the top with Maya's two piles. Gather the cards, shuffle them, deal two new piles, and write down the gap between them. Then go round again, many times. *To remember it:* if the labels mean nothing, shuffling them changes nothing that matters.
:::

:::: pill watch ch01-v9 The shuffle test, with cards | 1 min
::: video ch01-v9
**Video 1.9** The shuffle test, with cards: Maya's 80 answers are gathered, shuffled and dealt again (narrated by Lily, captions and a transcript available).
:::
::::

::: term #perm Shuffle test and p-value
A **shuffle test** mixes the results of two runs, deals them into two new groups many times, and counts how often the gap is at least as large as the real one, in either direction. That share is called the **p-value**. A small p-value means that chance alone rarely makes such a gap. *Picture:* dealing the same pack of cards again and again to see how uneven two hands can be. Statisticians call it a **permutation test**.
:::

:::: activity Activity 4. Shuffle the cards | 2 min
1. **Look at the two piles.** They are Maya's real ones: 21 of 40 right without the four words, and 27 of 40 with them. The gap is 15 points.
2. **Predict.** If you shuffle 100 times, how many shuffles will show a gap of 15 points or more, in either direction? Write your number down.
3. **Press play once.** The cards are mixed and dealt again. Read the new gap, and find its bar on the chart.
4. **Press *Shuffle 100 times*.** The orange bars are the gaps at least as large as Maya's.
5. **Press *All 2,000*,** and read the last tile. It is the p-value.
::::

::: fig shuffle
**Figure 1.14** Shuffling Maya's 80 answers. *Reading guide:* each square is a card, filled for "right" and hollow for "wrong", dealt into two new piles of 40. In the chart underneath, a bar's place on the line is the gap between two new piles, in points, and its height is the number of shuffles that gave that gap. Orange bars are gaps of 15 points or more in either direction, at least as large as Maya's. The tiles give the number of shuffles and the share that are orange, which is the p-value.
:::

**What you should have seen.** Most shuffles give a small gap, but large ones are not rare. Of the 2,000 shuffles, 513 have a gap of 15 points or more, so the p-value is 513 ÷ 2,000 = 0.26. In plain words, if the four words did nothing, Maya would still see a gap as large as hers about one time in four.

::: key How to read a p-value
Many people treat a p-value below 0.05, one time in twenty, as a sign that something more than chance is at work. Maya's 0.26 is nowhere near it. Her evening gives her no good reason to believe in the four words.

The line at 0.05 is a habit, not a law of nature. If a wrong decision would cost you a great deal, ask for a smaller p-value.
:::

::: warning What a p-value does not tell you
A p-value of 0.26 does **not** mean that there is a 26% chance that the four words do nothing. It answers a narrower question: if they did nothing, how often would we see a gap like this one?
:::

:::: pill deep exact The exact answer, and a sharper test | 1.5 min
**No shuffling needed.** The number of "right" cards in the new pile follows a hypergeometric distribution: 40 cards drawn from 80, of which 48 say "right". Adding up the outcomes at least as uneven as Maya's gives an exact two-sided p-value of 0.254, close to the 0.26 from our 2,000 shuffles. A normal approximation needs a continuity correction to come close: $z=(15-2.5)\div10.95=1.14$ gives 0.254, but $15\div10.95=1.37$ gives 0.17, because on 40 questions a gain can move only in jumps of 2.5 points.

**Pairing.** The shuffle test here treats the 80 answers as unrelated. In fact both runs answered the same 40 questions. On the first evening 11 questions went from wrong to right when the four words were added, and 5 went from right to wrong. The other 24 did not change, so they say nothing about the difference. An exact test on the 16 that changed (McNemar's test) gives a p-value of 0.21. The verdict is the same this time. Pairing helps most when some questions are always easy and others always hard, and Chapter 3 is about it.
::::

::::: stop shuffle The shuffle test
- If a change does nothing, the labels on the two piles mean nothing, so the answers can be shuffled.
- The p-value is the share of shuffles with a gap at least as large as the real one.
- Maya's p-value is 0.26. If the four words did nothing, she would still see a gap like hers about one time in four.

?? Why are we allowed to move an answer from one pile to the other?
+ Because we are asking what would happen if the change did nothing :: Yes. In that case the labels carry no information, and any answer could have landed in either pile.
- Because it gives us more answers to work with :: There are always the same 80 answers. Shuffling only deals them again.
- Because we already know that the change does nothing :: We do not know that. We suppose it, and then ask whether the real gap would be surprising.

**In the shop.** A pack of cards is on the counter, for customers who ask how Maya decides.
:::::

## 6. The same ideas in code: Python or R | 8 min

We now have everything Maya needs. The next step is to put it into a few lines of code, so that she (and you) can check any comparison in seconds. There are four short cells. If you would rather not read code, read what each cell prints and the paragraph after it.

1. **Choose Python or R** with the tabs at the top of any cell. The whole page follows your choice.
2. **Press play** to run a cell.
3. **Tap a dot** beside a line to read a note about it.
4. **Change anything you like** and run it again. The arrow puts the original back.

:::: pill watch ch01-v10 Running your first cell | 0.75 min
::: video ch01-v10
**Video 1.10** Running your first cell: the tabs, the play button, the notes, and changing the code (narrated by Daniel, captions and a transcript available).
:::
::::

Maya did not stop after two comparisons. She made ten in all, over two weeks. In each one the assistant answered the same 40 questions without the four words, and then again with them. Cell 1 holds the number of right answers in each run and works out the ten gains.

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

**Reading the output.** The first two gains, 15 and −5 points, are the evening and the morning we already know. The other eight go up and down in the same way. Averaged over all ten comparisons, the gain is −0.75 points: next to nothing.

Cell 2 repeats the pencil calculation from Section 4, and compares it with how much Maya's ten gains really moved.

::: cell 2 How large a gain can chance make?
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

**Reading the output.** The first two lines are 7.8 and 11.1 points. By hand we had 7.9 and 11.2, because we used one run and the cell uses all ten. The third line is the *standard deviation* of Maya's ten gains, which is their typical distance from their own average: 9.7 points. The formula, which needs only one run, came close to what ten comparisons showed.

:::: pill new sd New words: standard deviation, and how it differs from standard error | 0.5 min
::: term #sd Standard deviation
The typical distance of a set of numbers from their own average. *Picture:* how widely a handful of coins lands when you drop them. We *measure* the standard deviation of Maya's ten gains, because she really made ten comparisons. We *work out* the standard error from a formula, before anybody repeats anything. When the formula suits the situation the two should be close, and here they are 9.7 and 11.1 points.
:::
::::

Cell 3 is the shuffle test. It defines two small functions, `score` and `shuffle_test`, and then uses them on Maya's first evening: 21 of 40 right without the four words, and 27 of 40 with them.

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

**Reading the output.** The p-value is 0.26, as in Figure 1.14. Python and R shuffle in different orders, so their counts differ slightly (513 and 516 out of 2,000), but both round to 0.26.

:::: activity Activity 5. When would you believe it? | 2 min
How many right answers out of 40 would the run with the four words need, before the p-value in Cell 3 fell below 0.05?

1. **Predict.** Write down a guess between 27 and 40.
2. **Find the last lines of Cell 3**, where the new run has `27` right answers and `13` wrong ones.
3. **Change both numbers.** They must add up to 40.
4. **Run the cell**, and read the p-value. Repeat steps 3 and 4 until you find the first number that takes it below 0.05.

::: workspace
:::

::: solution Solution
With 21 of 40 right in the old run, the new run needs **31 of 40 right**. That is a gain of 25 points, with a p-value of about 0.03. With 30 right the p-value is 0.07 in Python. In R it is 0.053, which is printed as 0.05 but is still above the line.

**Meaning.** On 40 questions, only a very large gain stands out from chance. The answer is close to the two standard errors (22 points) of Figure 1.12, which is a useful check that the ruler and the test agree.

**The common slip.** Changing `27` but not `13`. The new run then has more or fewer than 40 answers, and the comparison is no longer the one you meant.
:::
::::

::::: stop code The test in code
- A few lines of Python or R deal the cards 2,000 times in a moment.
- Both languages give a p-value of 0.26 for Maya's evening.
- With 21 right answers in the old run, the new run needs 31 of 40 before its p-value falls below 0.05.

?? Python counts 513 large gaps in 2,000 shuffles, and R counts 516. What does that tell you?
- One of the two programs has a mistake :: Both are right. Each one shuffles the cards in its own order.
+ The shuffles are random, so small differences are expected :: Yes. Both counts round to a p-value of 0.26, and the verdict is the same.
- The test cannot be trusted :: The difference is 3 shuffles in 2,000. It would take far more than that to change the verdict.

**In the shop.** A laptop on the workbench runs the test while Maya looks after her customers.
:::::

## 7. A change that really works | 13 min

Maya is a little disappointed, but she has one more idea. Instead of asking her assistant to breathe, she will ask it to do something useful: "Work through the problem step by step". This time she plans the test before she runs it.

::::: choice plan You are Maya again. How do you test the new idea?
You have a free weekend. That is enough time to give the 40 sums to your assistant about 20 times.

:::: path once Test it once tonight, and decide
The new instruction gets 26 of the 40 sums right, and the plain assistant gets 21. That is a gain of 12.5 points, or 1.1 standard errors. It looks good, and so did the first evening. You are back where you started.

**What you take with you:** a real improvement and a passing one can look the same in a single test.
::::

:::: path ten Test this one idea ten times, with and without | analyst
You decide in advance to make ten comparisons and to count all of them, whatever they show. It takes the whole weekend, and it is one idea only. But at the end you will have 400 answers from each version instead of 40.

**What you take with you:** deciding on the number of runs before you start protects you from stopping at a good moment. Maya chooses this path too, so read on to see what she finds.
::::

:::: path many Test ten different ideas, once each
You collect ten ideas and give each one a single run. Suppose that nine of them do nothing, and only "step by step" really helps. You crown the one with the highest score. In our simulation, the best of the nine useless ideas scored at least as high as the one that works in 493 of 1,000 attempts, so you may well crown the wrong one.

**What you take with you:** many small tests find a winner every time, but often not the right one.
::::
:::::

She makes ten comparisons, just as before, so each version of the assistant gives 40 × 10 = 400 answers. With the new instruction 285 of the 400 are right. Without it, 226 of the 400 are right. That is a gain of 71.25% − 56.5% = 14.75 points.

The number should look familiar. It is almost the same gain as on that first evening. The difference is that it now rests on 400 answers from each version instead of 40. To show that difference, a gain should always be reported with an error bar.

::: term #bar Error bar
A range drawn around a result. *Picture:* the "plus or minus 3 points" printed under an opinion poll. The **true gain** is the one an endless test would show, and the error bar tells you where it could reasonably be. We use a **95% interval**: if you repeated the whole experiment many times, about 95 in 100 of the ranges made this way would contain the true gain.
:::

::: fig anatomy
**Figure 1.15** How to read an error bar. *Reading guide:* the dot is the gain that was measured. The line through it runs from the lowest to the highest value that the true gain could reasonably have. The dashed line marks zero, which means no change. The upper bar is Maya's new instruction, "step by step". The lower one is "take a deep breath". *To remember it:* look at whether the bar touches zero, not only at the dot.
:::

### Where an error bar comes from

Imagine two bags, one for each version of the assistant. Each bag holds 400 slips of paper, one for each answer, marked "right" or "wrong". Take a slip from the first bag, write down what it says, and put it back. Do this 400 times, and you have a new set of answers that Maya might have seen. Do the same with the second bag, and work out the gain between the two new sets.

The computer repeats this 2,000 times and sorts the 2,000 gains. We leave out the lowest 2.5% and the highest 2.5%, and the range that remains is the error bar. The method is called the **bootstrap**.

:::: pill watch ch01-v11 Where an error bar comes from | 1 min
::: video ch01-v11
**Video 1.11** Where an error bar comes from: two bags, 400 draws, and 2,000 gains (narrated by Lily, captions and a transcript available).
:::
::::

:::: pill new bags The two bags in a picture, and why each slip goes back | 1 min
::: fig bags
**Figure 1.16** The bootstrap. *Reading guide:* read it from top to bottom. The two bags hold Maya's own answers. Drawing 400 slips from each, and putting every slip back, gives one new gain. Two thousand new gains make the heap at the bottom, and the middle 95% of the heap is the error bar. *To remember it:* draw, write down, put back.
:::

**Why put each slip back?** If you kept them out, you would empty the bag and get the same 400 answers every time. Putting them back lets each new set come out a little different, as a new experiment would.
::::

:::: pill deep boot When the bootstrap can be trusted, and one caution here | 1 min
Ideally, Maya would write thousands of new questions and repeat the whole experiment. She cannot, but the answers she has are her best picture of what those questions would show. Drawing from them at random, and putting each one back, imitates collecting new data of the same kind. The spread of the results tells her how much her gain could have differed. The method was introduced by Bradley [Efron in 1979](#ref-efron).

One caution: ten runs of the same 40 questions are not quite as informative as 400 different questions. The error bar here is reliable for Maya's 40 questions and others very like them. Chapter 6 shows how to allow for repeated questions, and [Miller (2024)](#ref-miller) gives a clear account for AI tests.
::::

Cell 4 makes the error bar for both of Maya's ideas.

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

**Reading the output.** Start with "take a deep breath". Over the ten comparisons 223 of its 400 answers were right, against 226 for the plain assistant. The gain is −0.75 points, and its error bar runs from about −8 to 6. Zero is well inside the bar. In plain words, the four words may do nothing, and ten comparisons give no sign that they help.

Now look at "step by step". Its gain is 14.75 points, and its error bar runs from 8 to 21. The whole bar is above zero, so even the least favourable value in it is a gain worth having. The p-value is printed as 0 because none of the 2,000 shuffles made a gap that large. Chance could still do it, but less than about once in 2,000 tries.

One caution. These are the same 40 questions, asked ten times. The answers tell us a great deal about those questions, and less about the ones that Maya did not ask.

::::: stop works An idea that works | 8
- "Step by step" gained 14.75 points, on 400 answers from each version.
- An error bar shows where the true gain could reasonably be. This one runs from 8 to 21, clear of zero.
- The bar for "take a deep breath" runs from about −8 to 6. It includes zero, so the four words may do nothing.

?? Two ideas both gain 15 points. One was tested on 40 answers from each version, and the other on 400. Which one has the narrower error bar?
- The one tested on 40 :: Fewer answers tell us less, so its error bar is wider.
+ The one tested on 400 :: Yes. More answers pin down the true gain more closely.
- They are the same, because the gain is the same :: The dots are in the same place, but the bars through them are not equally long.

**In the shop.** A new poster shows the idea that worked, with its error bar clear of zero.
:::::

### Five ideas side by side

Maya also tried three other popular tricks: saying please, offering the assistant a £20 tip, and telling it that it is an expert. Figure 1.17 shows all five ideas.

::: fig forest
**Figure 1.17** Five ideas, ten comparisons each. *Reading guide:* each row is one idea. The dot is its gain over the plain assistant, on 400 answers from each version, and the line through it is the 95% error bar. The numbers on the right are the gain and, in brackets, the two ends of the bar, in points. Grey error bars include zero, so the idea may do nothing. The green one does not. *To remember it:* look at where the bar is, not only at the dot.
:::

Because this is a simulation, we can now look behind the curtain. "Step by step" really does help Maya's assistant, by 11.9 points on average, and that value lies inside the green error bar. The other four ideas do nothing at all. Our methods picked out the one idea that works, and raised no false alarm about the other four.

::: warning Try enough tricks, and chance will make one look good
Suppose Maya tests the plain assistant once, and then four tricks that do nothing, once each, on the same 40 questions. How often will at least one trick look 10 or more points better? In our simulation it happened in **427 of 1,000** attempts. This is the third kind of bias from Section 3: if you report only the winner, its gain is too high on average. So test the winner again, on its own, before you believe it. Chapter 11 returns to this problem.
:::

### Plan a fair test

Maya's next idea might be worthless or excellent, and she does not know which. How large a test does she need? Figure 1.18 is a playground for finding out. Imagine 400 shop owners who all have the same idea and all run the same test. Because of chance, each of them sees a different gain.

:::: activity Activity 6. How large a test would you trust? | 3 min
1. **Read the three controls.** The first sets how good the idea really is, which nobody could know in real life. The second sets how many different questions are in the test. The third sets how many times each version of the assistant answers all of them.
2. **Choose *Maya's first evening*** and press play. The idea does nothing. Read off how many of the 400 would celebrate.
3. **Choose *A good idea, tested once*.** Predict how many of the 400 will be able to show that it works, and then press play.
4. **Choose *A good idea, tested properly***, press play, and compare.
5. **Change the settings yourself.** What is the smallest test you would trust?
::::

:::: pill watch ch01-v12 A tour of the playground | 0.75 min
::: video ch01-v12
**Video 1.12** A tour of the playground in Figure 1.18, with its three examples (narrated by Daniel, captions and a transcript available). It gives away the answers to steps 2 to 4.
:::
::::

::: fig plan
**Figure 1.18** Plan a fair test. *Reading guide:* a bar's place on the line is the gain a shop owner sees, in points, and the number on top is how many of the 400 owners saw it. The dashed line is the true gain, which none of them can see. Orange bars are gains of 10 points or more, the sort that make people celebrate. The tiles below count how many of the 400 would celebrate, and how many get a gain that passes the shuffle test with a p-value below 0.05.
:::

**What you should have seen.** With an idea that does nothing, tested once on 40 questions, 75 of the 400 shop owners see a gain of 10 points or more, and would celebrate. Only 1 of the 400 passes the shuffle test, which is harder to fool. With an idea that really adds about 11 points, a single run convinces the shuffle test for only 41 of the 400. With ten runs, 375 of the 400 can show it. A small test misleads you in both directions: it makes useless ideas look good, and it hides good ones.

For step 5, here is one reasonable answer. With 100 questions and three runs of each version, 316 of the 400 shop owners can show that the good idea works. That is about four in five, a target many researchers use when they plan a study.

:::: pill deep power How many answers do you need? A formula for planning | 1 min
The share of tests that detect a real gain is called the *power*. For two versions with a success rate near $p$, a true gain of $d$ points, a two-sided 5% test and 80% power, each version needs about

$$n\approx\frac{2\,p(1-p)\,(1.96+0.84)^2}{(d/100)^2}$$

answers. With $p=0.565$ this gives 386 answers per version to detect a gain of 10 points, and 1,543 to detect 5. Halving the gain needs four times as many answers. For the good idea in Figure 1.18 the true gain is 11.2 points, and the formula asks for 308 answers. The playground agrees: 100 questions with three runs is 300 answers, and 79% of the owners detected the gain.

The formula treats all the answers as independent. Repeated runs of the same questions are not, so more questions are worth more than more runs. Chapter 6 returns to this.
::::

## 8. What the research says | 3 min

Maya is invented, but the four words are famous. Here is where they came from, and what happened when other researchers tested tricks of the same kind.

::: research Three studies worth knowing
**1. Where "take a deep breath" came from.** [Yang and colleagues](#ref-yang) at Google DeepMind asked one language model to search for better instructions for another. On a set of school maths problems, the best instruction found for the model PaLM 2-L was "Take a deep breath and work on this problem step-by-step". It scored 80.2%, against 71.8% for "Let's think step by step".

*How strong is this?* The test had 1,319 questions, so by (1.1) and (1.2) the standard error of a gain is only about 1.8 points, and 8.4 points is far more than chance usually makes. But this was the winner among a great many instructions tried, on a model that is now old. It also asks for step-by-step work, so it cannot tell us what the breath adds by itself.

**2. Tips and threats.** [Meincke and colleagues](#ref-tips) tested whether offering a tip to a model, or threatening it, improves its answers to hard questions. They found that it generally makes no significant difference overall, meaning none beyond what chance would produce, although it can change the result on a single question.

*How strong is this?* Each question was asked many times, which is the lesson of this chapter. It is a report rather than a journal article, and it covers models that were available in the spring of 2025.

**3. Most tests do not report how far chance could move them.** [Bean and colleagues](#ref-bean) reviewed 445 published tests of language models. Only 16% used uncertainty estimates or statistical tests to compare results.

*How strong is this?* Twenty-nine expert reviewers took part, and the work was published at NeurIPS, a leading AI conference. When you next see a claim that one AI beats another, look for the error bar. It is usually missing.
:::

So should *you* ask your assistant to take a deep breath? It is unlikely to do much harm, but nothing here gives you a reason to expect that the breath itself will help, and we have not found a study that tests those four words alone on a recent model. Asking for step-by-step work has better evidence behind it: [Kojima and colleagues](#ref-kojima) found large gains in 2022. Many recent assistants already work that way without being asked, and for them [the request adds little](#ref-cot). The only way to know for your own assistant and your own questions is to test it, and now you can.

::::: stop fair A fair test
- Try enough tricks once each, and chance will make one of them look good.
- A small test misleads in both directions: it makes useless ideas look good, and it hides good ones.
- Of 445 published tests of language models, only 16% used uncertainty estimates or statistical tests to compare results.

?? A friend tries 20 prompts, once each, and shows you the best one. What is the most useful thing to say?
- "Use it. It beat 19 others." :: The best of 20 single tests is bound to look good, even if all 20 prompts are equally good.
+ "Could you test that one again, on its own?" :: Yes. A gain made by chance tends to fade in a new test, and a real one tends to stay.
- "None of them can be any good." :: One of them may well be. A single test of each cannot tell you which.

**In the shop.** Word has spread. A customer has come to collect a second bicycle.
:::::

## 9. Exercises | 5 min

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

**Meaning.** The gain is only 1.2 standard errors, so chance could easily explain it. A kind and useful reply is: "It looks promising. Could you run both versions a few more times, so that we can see whether it holds?"

**The common slip.** Saying that the change does not work. The test cannot tell, which is a different thing.
:::
::::

:::: activity Exercise 2. A shuffle test by hand | 2 min
An assistant answers three questions. The old version gets 1 of the 3 right and the new version gets all 3 right, a gain of 67 points! Write the six results on six slips of paper: four say "right" and two say "wrong". There are 20 different ways to choose three slips for the new version's pile. In how many of them is the gap between the piles at least 2 right answers, in either direction?

::: workspace
:::

::: solution Solution
| Step | What we do, and why | Result |
|---|---|---|
| 1 | A gap of 2 means that one pile has 3 right and the other has 1, because there are 4 in all. | piles of 3 and 1 |
| 2 | Count the ways the new pile gets 3 right: choose 3 of the 4 "right" slips. | 4 ways |
| 3 | Count the ways the new pile gets 1 right: choose 1 of the 4 "right" slips, and take both "wrong" ones. | 4 ways |
| 4 | Add them, and divide by the 20 possible piles. | $8\div20=0.4$ |

**Meaning.** The p-value is 0.4. A gain of 67 points sounds enormous, but on three questions chance alone would produce a gap that large four times in ten.

**The common slip.** Counting only the four piles that favour the new version. The test counts gaps in both directions, because we would have been just as surprised by a large loss.
:::
::::

## 10. Summary, and what to do on Monday | 4 min

We began with a puzzle: the same four words made Maya's assistant look 15 points better one evening and 5 points worse the next morning. Here is what we found.

- An AI assistant is stochastic: it draws each answer by chance, so its score moves from run to run even when nothing has changed.
- On 40 questions, a gain typically moves by about 11 points through chance alone. A longer test moves less.
- A shuffle test tells you how often chance would make a gap as large as yours. For Maya's evening the answer was about one time in four.
- An error bar shows the range of true gains that fit your data. If it includes zero, the change may do nothing.

**So which result should Maya believe?** Neither of them alone. Her ten comparisons together show no sign that the four words help, so she takes them out. She keeps "Work through the problem step by step", which has earned its place.

You made some decisions of your own along the way. Here they are, beside what an experienced analyst would probably do.

::: story
1. **After the first two results.** Run the same comparison again before anything else. It costs one evening, and it shows how far the score moves by itself. A longer test comes next, once you know how long it needs to be.
2. **When Tom brings good news.** Ask how it was tested, and what else was tried. The answers often tell you more than the result does.
3. **When there is one idea left.** Decide on the number of runs first, spend them all on that idea, and count every one.
:::

::: key Use it on Monday
The next time somebody shows you that a change made an AI system better:

1. Ask how many questions it was tested on, and work out the standard error with (1.1).
2. Ask for the same test to be run several more times, and look at the average. A gain made by chance tends to fade, and a real one tends to stay.
3. Ask for an error bar, and check whether it includes zero.
4. Ask how many other changes were tried first, and whether both versions were given the same questions and the same marking.
:::

::: widget card
:::

**Keep the tools.** The shuffle test and the error bar come together in one function, `compare`, the first in the book's free companion package. The [chapter notebook](https://colab.research.google.com/github/M2LabOrg/is-it-really-better/blob/main/chapters/01-take-a-deep-breath/chapter.ipynb) shows how to use it, and includes an optional cell for testing a real assistant with your own key. R readers have [their own notebook](https://colab.research.google.com/github/M2LabOrg/is-it-really-better/blob/main/chapters/01-take-a-deep-breath/chapter-r.ipynb).

Finally, check yourself against the learning outcomes.

::: widget quiz
:::

**Next time.** Why did the assistant pick "24" when "36" was so much more likely? In Chapter 2 you will build a tiny text generator of your own, turn its temperature up and down, and watch the prize wheel from the inside.

::::: stop monday What to do on Monday
- Ask how many questions a claim was tested on, and how many times.
- Look for the error bar, and check whether it includes zero.
- Ask what else was tried before this one.

**In the shop.** The bunting is up, there are flowers on the counter, and the assistant gives the right price. The shop is finished, and so is Chapter 1.
:::::

<!-- play -->

## 11. Your turn: write the verdict (optional) | +8 min

This last part is for readers who enjoy writing code. It is outside the time budget.

**The goal.** Maya would like a function that gives her a plain verdict. Complete `verdict` so that it returns `"real"` when the new version has a positive gain **and** its p-value is below 0.05, and `"could be chance"` otherwise. It uses `score` and `shuffle_test` from Cell 3.

**How to test it.** Press play to run your version, then press the tick. The tick tries four cases, and tells you in words about the first one that is still wrong.

::: cell 5 Challenge: a plain verdict
```python
def verdict(new, old):
    gain = ...   # the score of new minus the score of old
    p = ...      # the p-value from shuffle_test
    # your rule goes here
    return "could be chance"

print(verdict(evening_new, evening_old))
```
```r
verdict <- function(new, old) {
  gain <- NA   # the score of new minus the score of old
  p <- NA      # the p-value from shuffle_test
  # your rule goes here
  "could be chance"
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
    return "could be chance"

print(verdict(evening_new, evening_old))
```

```text
could be chance
```

In R:

```r
verdict <- function(new, old) {
  gain <- score(new) - score(old)
  p <- shuffle_test(new, old)
  if (gain > 0 && p < 0.05) "real" else "could be chance"
}

cat(verdict(evening_new, evening_old), "\n")
```

```text
could be chance
```

**What you have just done.** You have turned the argument of the whole chapter into a rule that a computer can apply: a change counts as better only when it gained, and when chance would rarely do the same.

**The common slip.** Forgetting to check the sign of the gain. In one of our simulated comparisons, telling the assistant that it is an expert *lost* 30 points, from 28 right answers to 16. Its p-value is about 0.01, so a rule that looks only at the p-value would call that loss an improvement.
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
