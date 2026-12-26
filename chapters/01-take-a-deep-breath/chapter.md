::: unit
Chapter 1 of 12 · Part A: How an LLM answers · two sittings
:::

# Chapter 1. Does "take a deep breath" make AI smarter?

::::: start How would you like to start?
People say that four extra words make AI better at maths. A shop owner called Maya tried them, and got two different answers.

::: video ch01-v0
**Video 1.0** Welcome to Chapter 1 (about 30 seconds, captions available). A presenter introduces Maya's puzzle and what you will be able to do by the end of the chapter. The presenter is an AI avatar made with Google Vids, and everything said is also in Section 1.
:::

**In this chapter:** why AI answers change, standard error, the shuffle test, p-values and error bars.

::: open meet Meet Maya.
She sells refurbished bicycles. On her website, an AI assistant works out prices for her customers.
:::

::: open wrong Sometimes it gets a price wrong.
A customer is told £216 for a bicycle that costs £204. They buy one somewhere else, and Maya loses the sale.
:::

::: open words Then she reads about four words.
Add "Take a deep breath" to the assistant's instructions, people say, and it gets better at maths. So she tests it on 40 sums, without the words and with them.
:::

::: open scores In the evening the words win. In the morning they lose.
Nothing changed overnight. So do the four words help, or not?
:::

::: learn What you will learn
- Why AI answers change :: How an assistant picks its words, and why the same question can get a different answer. :: Tokens, sampling, temperature
- How big a gain chance can make :: One short formula, worked through with Maya's numbers. :: Standard error
- How to tell a real gain from chance :: A test you can do with a pack of cards, and then in a few lines of Python or R. :: Shuffle (permutation) test, p-value, error bar
! What you need :: averages and percentages. No statistics or code before you start.
:::

[[ways]]
:::::

::: budget
**Nine short stops, one on screen at a time.** Each one ends with a recap and one quick question, and adds something to Maya's shop. Stop whenever you like, because your place is kept. If you prefer one long page, choose *Show the whole chapter* under *Map and options*, at the top of every stop. [How this book works](how-this-book-works) explains the rest.

**Two sittings of main text: about 34 minutes, then about 40.** Sitting 1 needs only a pencil and some paper. Sitting 2 adds a few short pieces of code, in Python or in R, which run in this page with nothing to install. The pills along the way are optional, and each one shows its own length. Those marked *Video* and *New to this?* help if the ideas are new to you. Those marked *Go deeper* are for readers who know some statistics already.

| Sitting 1: why one result can mislead you | minutes |
|---|---|
| 1. Introduction and learning outcomes | 9 |
| 2. How an AI assistant writes an answer | 8 |
| 3. Running Maya's comparison again | 8 |
| 4. How large a gain can chance make? | 9 |
| **Sitting 1 total** | **34** |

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

## 1. Introduction and learning outcomes | 9 min

::: short
Maya's bicycle shop has an AI assistant on its website that does sums for customers. She has a test of 40 sums with known answers, and she runs it with and without four extra words in the instructions, "Take a deep breath".

| Right out of 40 | Evening | Morning |
|---|---|---|
| Without | 21 | 22 |
| With | 27 | 20 |
| Gain | 15 points | −5 points |

A gain is counted in percentage points, or points for short: from 21 to 27 of 40 is from 52.5% to 67.5%, which is 15 points. Nothing changed overnight. The assistant is **stochastic**: chance plays a part in every answer, so a score is one draw from a distribution. The chapter asks how large a gain chance alone can produce, and answers it with a standard error, a shuffle test (also called a permutation test) and an error bar.
:::

One evening, after closing her bicycle shop, Maya reads that four extra words make AI better at maths. The words are "Take a deep breath". She has a good reason to care.

Her shop's website has an **AI assistant**, a program that you write to in ordinary words and that writes back. It answers her customers' everyday sums: what is 15% off £240, and what do two tyres and a pump come to? When it gets a sum wrong, a customer is told a wrong price.

So she decides to find out. She has a test of 40 sums, and she knows the correct answer to each one. She gives all 40 to her assistant, and it gets 21 of them right. Then she adds the four words to the assistant's instructions and gives it the same 40 sums again. This time it gets 27 right. Maya is delighted.

The next morning she repeats both tests to show her brother. Without the four words, the assistant now gets 22 of the 40 sums right. With them, it gets only 20. Nobody has changed anything overnight.

::: fig story
**Figure 1.1** Maya's test, on the evening and again the next morning. *Reading guide:* follow the arrows from the top. The same 40 sums go to the assistant twice, once without the four words and once with them, and Maya counts the right answers. Each strip below has 40 squares, one for each sum. A filled square is a right answer. *To remember it:* the same test on the same assistant gave a different score.
:::

The sums are the same, the assistant is the same, and so are the four words. So which result should Maya believe? Keep that question in mind. By the end of the chapter you will be able to answer it.

### What is at stake in the shop

A bicycle costs £240, and there is 15% off. The right price is £204. When Maya's assistant gives another price, it sounds just as sure of itself.

::: widget stake
:::

Nobody tells Maya when this happens. The customer who was told £216 simply does not come back.

The 40 sums in Maya's test are hard ones. Suppose that 40 customers a week ask something just as hard. If the first evening is right, the plain assistant tells 19 of them a wrong price, and the four words bring that down to 13. Six fewer customers a week would be told a wrong price. If the next morning is right, the four words make things slightly worse.

So this is not a puzzle about sums. If Maya keeps four words that do nothing, she will believe that she has solved a problem that she still has.

### Why this matters beyond Maya's shop

The same question comes up in companies, hospitals, universities and public services. People there write instructions for AI, build small AI helpers called *agents*, and share them so that colleagues can use them. The aim is a good one: solve a problem once, and save everybody else the time. But if a hundred colleagues use the same instructions, will they all get work of the same standard?

It is a reasonable worry. A calculator gives the same answer to the same sum, today and next year. Most of the software we are used to works like that, and the word for it is **deterministic**. Most AI assistants are different. Chance plays a part in what they write, so the same question can get a different answer. The word for that is **stochastic**.

That does not make them useless. It does mean that one good result is not enough to go on, whether you are choosing four words for a shop or instructions for a whole company.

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

**Precisely:** the output of a deterministic system is a function of its input. Repeating it on the same input adds no information, because the variance between repeats is zero.
:::

::: term #stochastic Stochastic
A system is **stochastic** when chance plays a part, so that the same input can give different outputs. *Picture:* rolling a die. You throw it in the same way, and the number keeps changing.

**Precisely:** the output of a stochastic system is a random variable. For a given input, each output is a draw from a probability distribution, and we learn about that distribution by repeating.
:::

::: fig kinds
**Figure 1.2** Two kinds of system. *Reading guide:* in each half, the same input goes in three times, and the three outputs are shown on the right. *To remember it:* a calculator repeats itself, and an AI assistant may not.
:::
::::

::::: mycase start Has anyone told you that something "works better"?
Maya's puzzle may not be yours. Think of a claim you have heard, about anything: a template at work, a study method, an app, a diet. We will come back to it as we go. What you write stays on this device.
?? How many times has it been tried, as far as you know?
- Once :: That is where Maya was after her first evening. One good result is a reason to look again.
- Several times :: That is a better start. Did every try count, or only the ones that people talk about?
- I don't know :: Most people don't. A claim without that number is hard to judge.
=> How many times was it tried, both the old way and the new way?
:::::

### What you will learn

You have probably been in Maya's position. Some new wording, a new model or a new setting looks better the first time you try it, and you have to decide whether to keep it. This chapter gives you a way to decide. All you need to begin with is averages and percentages.

If you already know some statistics, tap the word *Precisely* under a definition to read the exact version. Look also for two pills near the end of each stop. *Challenge* asks a question of the kind that comes up at work, and *Harder challenge* gives you a result to work on. Both have full solutions, and no later section depends on them.

::: key Learning outcomes
By the end of this chapter you should be able to:

1. explain why an AI assistant can answer the same question correctly on one try and wrongly on the next;
2. estimate how large a gain chance alone can produce, using one short formula;
3. use a shuffle test and an error bar to judge whether a change really made an assistant better.
:::

::: aside Where the numbers come from
Maya, her shop and her assistant are invented for teaching. The assistant's results come from a computer simulation, and no real AI model was tested for this chapter. We built the simulation, so we know the truth about each change Maya tries, and at the end we can check whether our methods found it.

We chose Maya's first evening on purpose, because chance happened to produce a large gain that day. That is how such claims reach us in real life. Somebody whose first test shows a big improvement tells everyone about it. Somebody whose first test shows nothing usually says nothing. The published studies in Section 8 are real.
:::

:::: pill deep sim How the simulation works | 1 min
Each of the 40 questions has its own probability of a right answer from the plain assistant, drawn once between 30% and 95% and then kept. In every run, the computer draws a random number for each question and marks the answer right if the number falls below that probability. "Take a deep breath", "please", the tip and the expert instruction leave every probability exactly as it was. "Step by step" raises each one, by 11.9 points on average. All the ten-run comparisons use the same ten runs of the plain assistant. The full code is in the chapter notebook.

In the warning box of Section 7, the plain assistant takes the test once and each of the four tricks takes it once, so all four are compared with the same plain run.
::::

Before we start, here is a short preview of where the chapter goes. You can also come back to it after Section 10, as a recap.

::: video ch01-v2
**Video 1.2** Maya's puzzle: a preview of the whole chapter in about two and a half minutes (narrated by Daniel and Lily, captions and a transcript available).
:::

:::: pill test posts What you hear, and what you don't | 3 min
Suppose that 1,000 shop owners try the four words, once each, on 40 sums like Maya's. The words do nothing for any of them. Those who gain 10 points or more tell everybody about it. The others say nothing.

1. Is anybody lying?
2. How many will tell their story, and how large will the average gain in those stories be? Write down two guesses.
3. You have read ten of the stories. What would you ask, and whom?

::: workspace
:::

::: solution Solution
**1. Nobody is lying.** Every story is true, and every number in it is correct.

**2. The stories.** With Maya's simulated assistant, about 195 of the 1,000 gain 10 points or more by chance. Their average gain is 14.5 points, although the true gain is zero. Maya's 15 points is just the kind of number you would expect to hear.

**3. What to ask.** Ask the 805 who said nothing, if you can find them. If you cannot, ask one of the 195 to run the test again and to tell you the result whatever it is. Reading more stories does not help, because they all passed through the same filter.

**The common slip.** Trusting a claim more because many people report it. A hundred honest reports can all be selected in the same way. Statisticians call this *selection bias*, and in published research it is called *publication bias*.
:::
::::

:::: pill hard teams The four weakest teams | 6 min
Twelve teams use the same assistant. In January each team ran its own test of 40 questions. The four teams with the lowest scores were given a new instruction, and in February everybody ran a test again.

| Right out of 40 | January | February |
|---|---|---|
| Four lowest teams | 20, 21, 21, 22 | 24, 22, 26, 25 |
| Other eight teams | 24, 24, 25, 25, 26, 27, 28, 29 | 23, 26, 22, 25, 27, 24, 21, 26 |

The report says: "The new instruction raised the four weakest teams from 21 to 24.25, a gain of 8 points. The others fell."

1. How much should twelve teams differ by chance alone, if they were all equally good? Compare that with January.
2. What would you expect the four teams to score in February with no new instruction?
3. What does February say about the instruction?

::: workspace
:::

::: solution Solution
**1. The spread in January.** The twelve scores average 24.3, so the success rate is about 0.61. For equally good teams the variance of a score is $40\times0.61\times0.39=9.5$. The variance of the January scores is 8.4. Chance alone explains all the difference between the teams.

**2. The forecast.** If the teams are equally good, the best forecast for any of them is the average of all twelve, about 24.3. The four were chosen *because* their scores were low. The same choice would have made them "improve" by about 3 answers without any help. This is called *regression to the mean*.

**3. February.** The four average 24.25, and so do the other eight. The estimate of what the instruction does is zero. It is not a precise estimate: the standard error of that difference is $\sqrt{9.5\times(1/4+1/8)}=1.9$ answers, or 4.7 points. An effect of a few points in either direction is still possible.

**A better plan.** Choose the four teams at random, or give the instruction to half of the weakest teams and compare them with the other half.

**The common slip.** Comparing a group with its own past when the group was chosen for its past.
:::
::::

::::: stop puzzle Maya's puzzle
- The same four words won by six right answers on the first evening, and lost by two the next morning.
- A calculator is deterministic. An AI assistant is stochastic, because chance plays a part in every answer.
- One good result is not enough to go on.

?? You ask an assistant the same question five times and get the same right answer each time. What can you conclude?
- It is deterministic, at least for this question :: Five answers cannot show that. An assistant that is right only 80% of the time gives five right answers in a row about one time in three.
+ It is probably right most of the time, and you cannot yet say how often :: Yes. Five answers rule out a very poor assistant, and leave a wide range of possibilities.
- Nothing at all, because chance plays a part :: Five answers do tell you something. An assistant that is right half the time would do this only about once in 32 tries.

**In the shop.** The sign is up and the lamp is lit. Maya is open for questions.
:::::

::::: turn first It is nine in the morning. What do you do?
You are Maya. Last night the four words gave you 27 right answers instead of 21. This morning they gave you 20 instead of 22. The shop is about to open, and customers will soon be asking your assistant for prices.

:::: door keep 11 Leave the four words in, and open the shop
~ They cost nothing, and last night looked good.
# Three weeks later
Mrs Reid comes in with a printed message. "Your assistant told me £216 for this bicycle," she says, "so I bought one somewhere else."

You check the label. The bicycle costs £240 and there is 15% off, which makes £204. The assistant got the sum wrong, and you have lost a sale.

Did the four words cause the mistake, or would it have happened anyway? You open your notes. They still hold only two results, and the two disagree.
! Customers :: Mrs Reid was told a wrong price and left. Others may have done the same without telling you.
! Money :: You lost a £204 sale.
! What you know :: Nothing new since three weeks ago.
& You left the four words in without another test.
> Mrs Reid was told £216 for a bicycle that costs £204. This stop shows how a wrong price can appear, even when the assistant usually gets the sum right.
::::

:::: door again 12 Test again before you open the shop | maya
~ Give the assistant the same 40 sums, with nothing changed. The shop opens an hour late.
# An hour later
You make a pot of tea and run both tests once more. This time the assistant gets 27 of the 40 sums right *without* the four words, and 24 *with* them. Last night's best score has come back, on the wrong side.

You now have three comparisons. The four words won the first one and lost the other two, and you changed nothing in between.

So something other than your four words moves the scores.
! Customers :: They had to wait an hour, but nobody was told a price that you doubted.
! Money :: You lost an hour of sales.
! What you know :: The scores move when nothing has changed. You could not have learnt that from one test.
& You tested again before you trusted a good result.
>> 2 you have seen that the scores move by themselves, and a short card tells you why :: You ran the same comparison three times, and the scores moved each time. In this stop you repeat it many more times, and see the pattern that all the results make together.
> You ran the same comparison three times and got three different results. This stop shows why the same assistant can give different answers to the same question.
::::

:::: door ask 13 Ask the assistant one sum, five times
~ Use exactly the same words each time, and watch what comes back.
# Five minutes later
"The bicycle costs £240 and there is 15% off. What do I pay?"

The first answer is £204, which is right. You ask again, and it says £204. Then £216. Then £204, and £204 once more.

You typed the same words five times. Four answers were right and one was wrong, and nothing on the screen tells you why.
! Customers :: If these had been five customers, one of them would have been told £12 too much.
! Money :: That customer might have bought the bicycle somewhere else.
! What you know :: The same question can get a different answer. You don't know yet how often, or why.
& You asked one sum five times, and saw the answer change.
> You asked one sum five times. Four answers were £204, and one was £216. This stop shows where the odd one came from.
::::
:::::

## 2. How an AI assistant writes an answer | 8 min

::: short
At each step a language model gives a probability to every possible next token, and the assistant samples one of them. So each question $i$ has a probability $p_i$ of a right answer, and asking it again is a new draw.

On a test of $n$ questions, the number of right answers $X$ is a sum of independent draws that do not share one probability:

$$E[X]=\sum_i p_i,\qquad \mathrm{Var}(X)=\sum_i p_i(1-p_i)\le n\,\bar p\,(1-\bar p),$$

where $\bar p$ is the average of the $p_i$. A change to the prompt matters only if it moves the $p_i$. We never see them. We see $X$, once per run.
:::

It is nine in the evening, and a customer writes to Maya's shop: "The bicycle costs £240 and there is 15% off. What do I pay?" The right answer is £204, because 15% of 240 is 36, and 240 minus 36 is 204. Most people who ask are told £204. Now and then, somebody is told £216.

How can the same question get two different answers? To find out, we follow it from the moment the customer sends it. The answer is made in four steps.

1. The assistant is given a **prompt**. That is all the text it reads before it answers: the instructions Maya wrote, followed by the customer's question.
2. A program inside the assistant works out what could come next. This program is called a **language model**. It does not give one answer. It gives a list of possible next pieces of text, and says how likely each one is.
3. The answer grows one piece at a time. Each piece is a **token**: a word, part of a word, a number or a punctuation mark.
4. Each token is picked by chance. The likeliest one is picked most often, but not always. This is called **sampling**, and a setting called the **temperature** decides how often an unlikely token gets through.

:::: pill watch ch01-v3 How an assistant writes an answer | 1.25 min
::: video ch01-v3
**Video 1.3** How an assistant writes an answer: from the customer's question to the price, and why the next customer may be told something else (narrated by Lily, captions and a transcript available).
:::
::::

:::: pill new words2 New words, with pictures: prompt, language model, token | 2 min
::: term #prompt Prompt
All the text an assistant is given before it answers. It holds the standing instructions written by the owner, followed by the customer's question. *Picture:* the note on the counter that a new shop assistant reads before serving anyone.

**Precisely:** the prompt is the sequence of tokens on which the model's predictions are conditioned. It includes the standing instructions, often called the *system prompt*, and any earlier turns of the conversation.
:::

::: fig prompt
**Figure 1.3** What is in a prompt. *Reading guide:* the owner writes the top part once, and it is sent with every question. The customer writes the bottom part. The four extra words go into the owner's part. *To remember it:* the assistant reads the instructions and the question together, as one piece of text.
:::

::: term #lm Language model
The program inside an AI assistant. Given some text, it works out how likely each possible next piece of text is. Large ones are called **large language models**, or **LLMs**. *Picture:* the suggestions above the keyboard on your phone, made by a program that has read a great deal more.

**Precisely:** a language model of this kind gives a probability distribution over the next token, conditional on all the tokens before it. Its parameters are estimated from a very large collection of text.
:::

::: fig lm
**Figure 1.4** What a language model does. *Reading guide:* text goes in at the top. A list of possible next pieces comes out at the bottom, each with a probability. *To remember it:* a language model does not give one answer. It gives a list of possibilities, and says how likely each one is.
:::

::: term #token Token
One piece of text, as a language model sees it: a word, part of a word, a number or a punctuation mark. *Picture:* the tiles in a word game, laid down one after another.

**Precisely:** a token is an entry in the model's fixed vocabulary, which usually holds tens or hundreds of thousands of them. The vocabulary is learnt from text before the model itself is trained.
:::

::: fig tokens
**Figure 1.5** An answer made of tokens. *Reading guide:* each tile is one token, and the assistant lays them down from left to right. The dashed tile is the one it has to choose next. The tiles are drawn to show the idea. Each language model cuts text into tokens in its own way. *To remember it:* the assistant writes one tile, looks at everything so far, and only then writes the next.
:::
::::

Suppose the assistant has written "15% of £240 is £" and must choose the next token. It does not look the number up, and it does not use a calculator. (Some assistants pass their sums to a calculator. Maya's does not, and Chapter 5 shows how that is done.) It has a list of possible tokens, and Figure 1.6 draws the list as a prize wheel.

::: fig wheel
**Figure 1.6** Sampling at three temperatures. *Reading guide:* each wheel shows the same four tokens, and the width of a slice is the token's probability. The blue slice is the right number, 36. The grey slices are the wrong ones. The middle wheel is the one Maya's assistant uses. *To remember it:* turn the temperature up, and the wrong slices grow.
:::

If the wheel stops on "36", the rest of the answer goes well. If it stops on "24", which is 10% of 240, every step after it is built on a mistake.

:::: pill new words2b New words: sampling and temperature | 0.5 min
::: term #sampling Sampling
Choosing the next [token](#def-token) at random, according to its probability. *Picture:* spinning a prize wheel on which some slices are much wider than others.

**Precisely:** each token is a draw from the model's conditional distribution for that position. The draw then becomes part of the text on which the next distribution is conditioned, so an early mistake can carry forward.
:::

::: term #temperature Temperature
A setting that controls how much chance is allowed when the assistant picks a token. At a low temperature the likeliest token wins almost every time. At a high temperature unlikely tokens are picked more often. *Picture:* a dial that makes the narrow slices of the wheel wider.

**Precisely:** at temperature $T$, the probability of token $i$ is proportional to $P_i(1)^{1/T}$, where $P_i(1)$ is its probability at temperature 1. As $T$ falls to zero, all the probability moves to the likeliest token.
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
4. **Press play nine more times**, or press *Ask up to the next 10*. Each customer adds one dot at the bottom: filled if the price was right, hollow if it was wrong. Count the filled dots.
::::

::: fig ask
**Figure 1.7** One question, asked again and again. *Reading guide:* read it from top to bottom. First the question, which never changes. Then the answer this customer was told. Then the four numbers the assistant could have picked, with their probabilities. Last, one dot for each customer so far. The four probabilities are invented for this example.
:::

::: solution What you should have seen
The question never changed and neither did the bars, but the answer did. If you started from the beginning, seven of your first ten customers were told £204, and three were told a wrong price. Perhaps you predicted eight, because 80% of 10 is 8. Eight is what happens on average, and any single group of ten can have a few more or a few less. Ask 100 times, and 80 customers are told the right price.
:::

::: key The probability of a right answer
An AI assistant does not simply "know" or "not know" the answer to a question. For each question it has a **probability** of answering correctly. For an easy question this may be close to 100%, and for a hard one it may be 30%. Every time you ask, the wheel is spun again.
:::

::: widget four-prob
:::

::::: mycase day Now turn the wheel on your own case
Maya's assistant can do better one day and worse the next, with nothing changed. Could the same be true of your case?
?? If you tried it again tomorrow, would you get exactly the same result?
- Yes, exactly the same :: Then it behaves like a calculator, and one careful test may be enough. Few things that involve people do.
- Probably not :: Then part of the result you heard about may be chance. The next stops show how to find out how much.
- I don't know :: Trying it twice, with nothing changed, would tell you.
=> If nothing is changed and it is tried again, how much does the result move?
:::::

### What Maya can see, and what she cannot

Maya never sees the wheel. She sees only how many answers came out right. The four extra words change the prompt, so they may also change the wheel. If they help, the slice for a right answer grows. Her score is the only clue she has.

::: fig iceberg
**Figure 1.8** The score and what lies beneath it. *Reading guide:* the part above the water is what Maya can see, which is the score of one test. The part below the water is hidden from her: the probability of a right answer for each question, and the part that chance played that evening. *To remember it:* a score is the visible tip, and chance is hidden underneath.
:::

A high score may mean that the hidden probabilities are high. It may also mean that chance helped that evening. So how much of the score is chance? Section 3 shows how to find out.

:::: pill test steady Two assistants with the same score | 3 min
You are choosing between two assistants for a team. On a test of 40 questions, both average 20 right answers. You look closer. Assistant A has a 50% probability of a right answer on every question. Assistant B is certain to be right on 20 of the questions, and gives the same wrong answer every time to the other 20.

1. By how much does each score move from run to run?
2. A colleague suggests a check: ask every question twice, and trust the answer if both are the same. For which assistant does that help?
3. Which one would you choose?

::: workspace
:::

::: solution Solution
**1. The scores.** The number of right answers varies by $\sqrt{\sum_i p_i(1-p_i)}$. For A that is $\sqrt{40\times0.5\times0.5}=3.2$ answers, or 7.9 points on 40 questions. For B every term is zero, because each $p_i$ is 0 or 1. B scores exactly 20 every time.

**2. The check.** With A, one answer is right and the other is wrong in $2\times0.5\times0.5=50\%$ of the pairs, so the check often warns you. How far you can trust two answers that agree depends on A's mistakes. If they differ from run to run, two wrong answers rarely agree. If A tends to repeat the same wrong answer, up to half of the pairs that agree are wrong. With B the two answers are always the same, so the check never catches a mistake.

**3. The choice.** There is a good case for either, and it depends on what you can do next. B's mistakes are always in the same places. If you can find out which kinds of question they are, you can send those to a person. A's mistakes can appear anywhere, but asking again gives you a warning. What you should not do is prefer B because its score is steady. Agreement between answers is not evidence that they are right.
:::
::::

:::: pill hard votes Would a vote of three help? | 6 min
An assistant answers 20 yes-or-no questions. Each question was asked ten times. Here is how many of the ten answers were right, question by question.

```text
10 10 10 10 10 10 10 10  9  9
 8  8  7  6  4  3  2  1  0  0
```

1. What score do you expect on one run of the 20 questions, and by how much does it move from run to run? Compare your answer with the formula that knows only the average success rate $p$, $\sqrt{20\,p(1-p)}$.
2. A colleague proposes to ask every question three times and keep the majority answer. What score do you expect then?
3. Which questions gain from the vote, and which lose?

::: workspace
:::

::: solution Solution
Use the share of right answers in each row as an estimate of $p_i$, the probability of a right answer to question $i$.

**1. One run.** There are 137 right answers in 200, so $p=0.685$ and the expected score is 13.7 of 20. The movement is $\sqrt{\sum_i p_i(1-p_i)}=1.3$ answers. The formula with the average gives $\sqrt{20\times0.685\times0.315}=2.1$. It is too large because it treats all questions as equally hard. Here ten of them always give the same result, and add no movement at all.

**2. The vote.** A majority of three is right with probability $p_i^3+3p_i^2(1-p_i)$. Added up over the questions, that gives 13.9. The vote triples the cost, and gains 0.2 of an answer.

**3. Winners and losers.** The vote helps when $p_i$ is above one half (0.8 becomes 0.90), and harms when it is below (0.2 becomes 0.10). The two nearly cancel here. Voting removes chance, and it makes a steady mistake steadier.

**How far to trust this.** Ten answers give only a rough $p_i$, and the sum assumes that the three answers are independent. The direction of the argument does not depend on either.

**The common slip.** Expecting a vote to repair the questions on which the assistant is usually wrong.
:::
::::

::::: bridge 2 Why did it say £216?
An assistant picks each small piece of its answer, called a **token**, by chance. So each question has a probability of a right answer, and asking again is a new draw.
?? It answers a certain question correctly 80% of the time. Ten customers ask it. How many are told the right answer?
- Exactly eight, every time :: Eight is the average. One group of ten can have a few more or a few less.
+ About eight, and it varies :: That is right. Each answer is a new draw.
:::::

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

::::: turn next Your brother asks: "So, do the four words help?" What do you do?
You know now that chance plays a part in every answer. You still have an evening when the four words did better, and a morning when they did worse.

:::: door add 21 Add the evening and the morning together
~ You already have the numbers, so it takes a minute.
# At the kitchen table
With the four words: 27 + 20 = 47 right answers out of 80. Without them: 21 + 22 = 43 out of 80.

"Four more," says your brother. "Is that a lot?"

You look at the 47 and the 43. To answer him, you would need to know how far a score moves when nothing has changed. You have never measured that.
! Customers :: Nothing changes for them tonight.
! Money :: You still cannot say whether the four words save you any sales.
! What you know :: You have a difference of four, and nothing to compare it with.
& You added two results together, and could not say what the total meant.
> You have 47 right answers against 43, and you cannot say whether four more is a lot. In this stop you measure how far a score moves by itself.
::::

:::: door ten 22 Repeat both tests until you have ten results | maya
~ It takes ten evenings, and every result goes in a notebook, good or bad.
# Ten evenings later
On some evenings the four words win. On others they lose. You are tempted to forget the bad evenings, but you write down every one.

::: tenevenings 22
:::

Your brother turns the pages. "Which evening should I look at?" he asks.

"All of them," you say. The score moves up and down by itself. But how far can it move?
! Customers :: Some are still told wrong prices while you test, as they were before.
! Money :: It costs you ten evenings of work.
! What you know :: You have ten honest pairs of scores. Neither of the other choices would tell you as much.
& You wrote down ten results, the bad ones too.
>> 3 you have repeated the comparison yourself, ten times :: Your notebook holds ten pairs of scores, and they move up and down by themselves. This stop shows how far you should expect them to move.
> Your notebook holds ten pairs of scores. In this stop you repeat the comparison many more times, and see the pattern that all the evenings make together.
::::

:::: door cool 23 Turn the temperature down, so that the answers stop changing
~ At a low temperature, the assistant nearly always picks its likeliest number.
# The next morning
You ask for the price of the £240 bicycle ten times, and get £204 ten times. It feels like a success.

Then you try a harder sum, one where a wrong number happens to be the likeliest. The assistant gives the same wrong price ten times in a row.

Your answers are steadier now, but they are not better. And you still cannot tell your brother whether the four words help.
! Customers :: Everybody who asks that harder sum is now told the same wrong price.
! Money :: If that price is too low, you lose money on every sale. If it is too high, you lose the sales.
! What you know :: Steady answers can be steadily wrong.
& You made the answers steadier, and found that steady is not the same as right.
> You turned the temperature down, and the answers became steadier but not better. To find out whether the four words help, you still need a fair comparison. This stop shows how to make one.
::::
:::::

## 3. Running Maya's comparison again | 8 min

::: short fig-rerun
Repeat the comparison 200 times and change nothing. The gains average −0.7 points, but single gains run from −30 to +27.5, with a typical size of 10.6 points. One comparison is one draw from that distribution.

Repeating averages out chance. It does not remove bias: easier questions for one version, kinder marking, or stopping when the result looks good.
:::

Step on the bathroom scales, step off, and step on again. The number is a little different, although you are not. That small change tells you how much the reading moves by itself.

Maya can do the same with her test. She gives it again, changes nothing, and sees how far the score moves. It is the simplest way to find out how much of a result is chance.

:::: pill watch ch01-v4 Do it again, and see how far it moves | 1 min
::: video ch01-v4
**Video 1.4** Do it again, and see how far it moves: bathroom scales, Maya's 40 sums, and the scores of 200 test runs (narrated by Daniel, captions and a transcript available).
:::
::::

Two words help us to describe what she sees. One pass through all 40 questions is a **test run**. The difference between two runs is the **gain**: the share of right answers in the new run minus the share in the old one. We count it in *percentage points*, or *points* for short.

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

**Precisely:** the gain is an absolute difference between two proportions, multiplied by 100. From 52.5% to 67.5% is a gain of 15 points. The relative increase is $15\div52.5=29\%$, which sounds larger and describes the same result.
:::

::: term #variation Run-to-run variation
How much a result changes when you repeat it and change nothing. *Picture:* stepping on and off the bathroom scales and getting a slightly different weight each time.

**Precisely:** run-to-run variation is the sampling variability of the score when the questions stay the same. If question $i$ is answered correctly with probability $p_i$, independently of the others, the number of right answers has variance $\sum_i p_i(1-p_i)$.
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

::: solution What you should have seen
Individual squares switch on and off from one run to the next, although nothing about the question or the assistant has changed. The gains collect around zero, with about half on each side. Over all 200 comparisons the average gain is −0.7 points, but single comparisons range from −30 to +27.5. In 38 of the 200, the four words looked at least 10 points better, and in 42 they looked at least 10 points worse.
:::

So Maya's delight on the first evening and her disappointment the next morning have the same cause. In this simulation the four words do nothing at all. We know, because we built it that way. All the ups and downs in Figure 1.10 come from the way the assistant picks its answers by chance.

Maya cannot know that. She has only her scores, and so will you when you test an idea of your own. So from here on we go back to her side of the counter, and ask what the scores alone can tell her.

### Chance is not the same as bias

Bathroom scales can mislead you in two ways. They can show a little too much one day and a little too little the next. That is chance. Or they can show two kilograms too much every time. An error that pushes every result in the same direction is called **bias**.

Repeating a test averages out chance. It does not remove bias.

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
She would have said that four words made her assistant 15 points better, and she would have kept them. What was missing was a sense of how far the score moves by itself, which is the subject of Section 4.
:::
::::

::::: mycase fair Was your own case a fair comparison?
An easier set of sums would have helped the four words every time, whatever they did. Something like that can happen in any comparison.
?? Did the old way and the new way face the same conditions?
- Yes, the same :: Good. Then chance is the main thing left to rule out.
- No, they differed :: Then the conditions may explain part of the result, and repeating the test will not remove that part.
- I don't know :: It is worth asking. An unfair comparison stays unfair, however often it is repeated.
=> Did both ways face the same conditions, and were they judged in the same way?
:::::

:::: pill test design The same questions, or new ones? | 3 min
You have a list of 1,000 questions, and time to collect 80 answers. You want to compare two versions of an assistant. Here are three plans.

- **Plan A:** choose 40 questions at random, and give the same 40 to both versions.
- **Plan B:** choose 40 at random for one version, and another 40 for the other.
- **Plan C:** choose 20 at random, and give them to both versions twice.

1. Suppose that the change does nothing. In which of plans A and B do the gains move less by chance?
2. Is plan B biased?
3. What is wrong with plan C?

::: workspace
:::

::: solution Solution
**1. Plan A moves less.** Some questions are easy and others are hard. In plan B one version may happen to get the easier 40. In plan A both versions meet the same mixture, so that part of the chance cancels out. With questions like Maya's, a gain typically moves by 10.2 points under plan A and by 11.0 under plan B. The advantage grows when the questions differ more in difficulty.

**2. Plan B is not biased.** The questions are chosen at random, so neither version is favoured on average. The plan adds chance and not bias. It would be biased if somebody chose the easier set for one version.

**3. Plan C learns less about the other 980.** It also collects 80 answers, but it has seen only 20 of the questions. If the change helps with one kind of question and harms another, 20 questions may miss that. When you can choose, more questions are usually worth more than more runs.

**The common slip.** Treating "fair" and "precise" as the same thing. Plans A and B are both fair. Plan A is more precise.
:::
::::

:::: pill hard markers Two markers | 6 min
Ana marked the old version of an assistant: 33 of 60 answers right. Ben marked the new version on the same questions: 45 of 60 right. Before anybody announced a gain of 20 points, both of them marked the same 40 answers, without seeing each other's marks.

| The same 40 answers | Ben: right | Ben: wrong |
|---|---|---|
| **Ana: right** | 21 | 1 |
| **Ana: wrong** | 7 | 11 |

1. By how many points is Ben more generous than Ana?
2. What is your best estimate of the gain, and its standard error?
3. The team offers to double both runs, with the same markers. Would that help?

::: workspace
:::

::: solution Solution
**1. The markers.** Ben said "right" 28 times and Ana 22 times, on identical answers. The difference is $6\div40=15$ points. It comes entirely from the 8 answers on which they disagree, 7 one way and 1 the other. For two results on the same items, the standard error of the difference is $100\times\sqrt{(7+1)-(7-1)^2\div40}\div40=6.7$ points.

**2. The gain.** The corrected gain is $20-15=5$ points. Both numbers are uncertain. With an average success rate of 0.65, the standard error of the 20 points is $100\times\sqrt{2\times0.65\times0.35\div60}=8.7$ points. Together that makes $\sqrt{8.7^2+6.7^2}=11.0$ points. The evidence for an improvement is gone, and so is any evidence against one. The correction assumes that Ben is as generous with the new version as he was with these 40 answers.

**3. More of the same.** No. A longer test makes the 8.7 smaller and leaves the 15 points of bias where they are. It would be better for both markers to mark answers from both versions, mixed together, without knowing which version wrote them.

**The common slip.** Adding the bias correction and keeping the old standard error, as if the correction were known exactly.
:::
::::

::::: bridge 3 What if she tried 200 times?
A **gain** is the new success rate minus the old one, in **points**. One more right answer in 40 is 2.5 points. Repeating a test averages out chance, but it does not remove **bias**, such as giving one version easier sums.
?? One version gets easier sums, and you repeat the test ten times. What does the repeating do?
- It solves the problem :: Chance does average out, but the easier sums help the same version every time.
+ It makes the result steadier, and still unfair :: That is right. The easier sums push the result the same way in every run.
:::::

::::: stop again How far do the scores move?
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

::: short fig-ruler
For a success rate $p$ on $n$ questions, the standard error of the gain between two independent runs, in points, is

$$\mathrm{SE}_{\text{gain}}=100\times\sqrt{\frac{2\,p\,(1-p)}{n}}.$$

With $p=0.525$ and $n=40$ this is 11.2 points. Maya's 15 points is 1.34 standard errors, well inside two. Because both runs use the same questions, the formula errs slightly on the safe side.
:::

In the evening, Maya's assistant got 21 sums right out of 40. The next morning it got 22, with the same instructions and the same sums. A score moves a little by itself.

With the four words, the evening score was 27, a gain of 15 points. Could a gain like that also turn up by itself?

She could repeat the whole test 200 times to find out, but every run costs time and money. Fortunately, one run is enough to work out roughly how far a score moves by chance. We take it in three steps: the idea, the formula, and a rule for using it.

### The idea: how far from the truth is one score?

If Maya could go on asking new sums for ever, she would know exactly how often her assistant is right. A score from only 40 questions usually misses that number, sometimes above and sometimes below. How far it usually misses is called the **standard error**.

::: term #se Standard error
The **true success rate** is the one you would get from an endless test on new questions like yours. The **standard error**, written **SE**, is the typical distance between the score of one run and that true value. *Picture:* how far one reading on the bathroom scales usually lands from the average of a great many readings.

**Precisely:** the standard error of a success rate is the standard deviation of that rate over repeated tests of the same size, each on a new random sample of questions. It measures the sampling variability of the rate. Maya asks the same 40 questions each time, so her own scores vary slightly less.
:::

:::: pill watch ch01-v6 The standard error | 1 min
::: video ch01-v6
**Video 1.6** The standard error: how far a score usually lands from its true value, and what a longer test does to it (narrated by Daniel, captions and a transcript available).
:::
::::

### The formula

If you would rather not work with formulas, read the sentence after each one and go on. To follow the story you need only one number from them: with Maya's 40 questions, chance alone typically moves a gain by about 11 points.

Two things decide how far a score moves. The first is the **number of questions**: one unexpected answer changes a score a good deal in a test of 10, and hardly at all in a test of 1,000. The second is the **success rate**. An assistant that is always right gets the same score every time, and one that is right about half the time has the most room to move.

Maya already has both numbers. She asked $n=40$ questions, and her success rate without the four words, written as a fraction between 0 and 1, was $p=21\div40=0.525$. The standard error of one score, in points, is

$$\mathrm{SE}=100\times\sqrt{\frac{p\,(1-p)}{n}}.\tag{1.1}$$

Read (1.1) as: "multiply the share right by the share wrong, divide by the number of questions, take the square root, and turn the result into points". The number of questions is on the bottom of the fraction, so more questions make the standard error smaller.

For Maya's score, (1.1) gives 7.9 points, or about 3 sums out of 40. She got 21 right that evening, and 18 or 24 would have been no surprise.

A gain compares two scores, and both of them move. On some evenings the assistant does a little worse than usual without the four words and a little better with them. The gap then looks large although nothing has improved. So a gain moves more than one score does. It does not move twice as much, because on other evenings both scores move the same way and the gap hardly changes:

$$\mathrm{SE}_{\text{gain}}=\sqrt2\times\mathrm{SE}\approx1.41\times\mathrm{SE}.\tag{1.2}$$

This is the **standard error of a gain**. For Maya's test it is 11.2 points, or between 4 and 5 sums out of 40. That is how far chance typically moves a gain when nothing has changed at all. Her 15 points is $15\div11.2=1.34$ standard errors.

**Precisely:** for two independent runs of $n$ questions with the same true success rate $p$, the variances add, so the standard error of the gain is $100\times\sqrt{2\,p\,(1-p)\div n}$. Maya's two runs share their 40 questions. Part of the variation is then common to both and cancels, so the formula errs slightly on the safe side. Chapter 3 compares such runs question by question.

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

::: widget four-se
:::

::: check
Figure 1.10, in stop 3, lets us check the formula. It repeats Maya's comparison 200 times, in a simulation that we built so that the four words do nothing. The 200 gains have a typical size of 10.6 points, close to the 11.2 we worked out by hand from a single run.
:::

:::: pill deep se Where the formula comes from, and why it errs on the safe side | 1 min
Give each answer the value 1 if it is right and 0 if it is wrong. If a fraction $p$ of answers are right, the average squared distance of these values from $p$ is $p(1-p)$, which is called the **variance**. When you average $n$ independent answers, the variance of the average is $p(1-p)/n$. The square root brings it back to the original scale, and multiplying by 100 turns it into points.

For a gain, the variances of the two runs add up: $\mathrm{SE}^2+\mathrm{SE}^2=2\,\mathrm{SE}^2$. The square root of that is $\sqrt2\times\mathrm{SE}$, which is (1.2).

The formula for the standard error of a score treats the 40 questions as a fresh sample each time. Maya reuses the same 40, and some are always easy or always hard, so her score moves a little less than the formula says. With the success rate over ten runs, 0.565, it is 7.2 points instead of 7.8. A gain behaves in the same way: 10.6 points in Figure 1.10, where the same success rate of 0.565 gives 11.1. The formula errs on the safe side.
::::

### The rule: when should Maya take notice?

How many standard errors should make Maya take notice? The 200 comparisons of Figure 1.10 suggest an answer. The four words do nothing in that simulation, so chance made every gain. One standard error is about 11 points, and 142 of the 200 gains lie within it, above zero or below. Two standard errors is about 22 points, and 192 of the 200 lie within it. Only 8 lie outside.

::: key The two-standard-error rule
When nothing has changed, chance alone rarely produces a gain of **more than two standard errors**. It happens in about one comparison in twenty, counting gains and losses together. A gain inside two standard errors may be chance. A gain well outside them deserves your attention.

**Precisely:** if the true gain is zero, and the two runs are independent and not very small, the observed gain is approximately normal with mean 0 and standard deviation $\mathrm{SE}_{\text{gain}}$. It falls outside $\pm2\,\mathrm{SE}_{\text{gain}}$ with probability of about 0.046, and outside $\pm1.96\,\mathrm{SE}_{\text{gain}}$ with probability 0.05. When both runs share their questions, as Maya's do, these probabilities are slightly smaller.
:::

:::: pill watch ch01-v8 How large is too large for chance? | 0.75 min
::: video ch01-v8
**Video 1.8** How large is too large for chance? The 200 gains from Figure 1.10, measured in standard errors (narrated by Daniel, captions and a transcript available).
:::
::::

Figure 1.12 turns the rule into a **chance ruler** that you can hold against any result from a test like Maya's.

::: fig ruler
**Figure 1.12** The chance ruler for a comparison on 40 questions. *Reading guide:* the line shows the gain in points, drawn to scale. The dark band is one standard error on either side of zero, and the light band is two. *To remember it:* on 40 questions, a gain of less than about 22 points may well be chance.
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

::::: mycase size How big is the gain in your own case?
Maya can judge 15 points because she knows that they rest on 40 questions.
?? Do you have a number for the gain, and do you know how many tries it rests on?
- I have both :: If it is a success rate, you can put it into (1.1) and (1.2) now, and see how many standard errors it is.
- Only the gain :: Ask for the number of tries. A gain of 15 points means little on 40 questions, and a good deal on 160.
- Neither :: "Better" without a number cannot be checked. Ask for the number first.
[[numbers]]
=> How large was the gain, and how many tries does it rest on?
:::::

::: sitting End of sitting 1
This is a good place to stop. We have seen that an AI assistant is stochastic: it picks its words by chance, so a score moves from run to run. We have seen that a gain on 40 questions typically moves by about 11 points when nothing has changed, and that more than 22 points would be unusual. Take a break, and come back for sitting 2 (about 40 minutes). It gives you a sharper test, the code to run it, and a change that really does help Maya.
:::

:::: pill test supplier A supplier's claim | 3 min
Your organisation answers questions from the public. A supplier writes: "Our new assistant raised correct answers from 88% to 92%, tested on 250 questions for each version. That cuts errors by a third."

1. Is the claim about errors true to the figures?
2. How many standard errors is the gain? Use $p=0.90$, halfway between the two rates.
3. How many questions for each version would make a gain of 4 points equal to two standard errors?
4. What would you write back?

::: workspace
:::

::: solution Solution
**1. The errors.** Wrong answers went from 12% to 8%, and $4\div12$ is one third. The arithmetic is right. It is the same gain of 4 points, described in the way that sounds largest.

**2. The gain.** $\mathrm{SE}_{\text{gain}}=100\times\sqrt{2\times0.9\times0.1\div250}=2.7$ points, and $4\div2.68=1.5$ standard errors. Chance could explain it.

**3. The size of the test.** We need $\mathrm{SE}_{\text{gain}}=2$ points. From $100\times\sqrt{2\times0.9\times0.1\div n}=2$ we get $n=0.18\times10{,}000\div4=450$ questions for each version.

**4. The reply.** Here is one version: "Thank you. A fall of a third would matter to us. On 250 questions, a gain of this size is within what chance can do. Could you repeat the test on at least 450 new questions, chosen before you see any results, and send us both scores?" Even 450 is a minimum. If the true gain is 4 points, a test of that size would miss two standard errors about half the time.

**The common slip.** Answering "so it does not work". A gain of 4 points may be real, and it may be worth having. The test is too small to say.
:::
::::

:::: pill hard pairs The answer to every question | 6 min
Both runs of a comparison used the same 60 questions, and here is the result for each question, in the same order (1 is right, 0 is wrong).

```text
Old version
1000101001 1010010101 0111110011
0011000110 1110111100 1111110111

New version
1000110001 1011110101 0011111111
0011110110 1111111110 1111110111
```

1. Find the standard error of the gain from the totals, with the average of the two success rates as $p$. How many standard errors is the gain?
2. Now line up the two runs, and count the questions that changed. Is the standard error from question 1 too large or too small?
3. If a change does nothing, each question that changed is equally likely to have gone either way. Use this to find an exact p-value. What do you conclude?

::: workspace
:::

::: solution Solution
**1. The totals only.** The old version has 36 right and the new one 43, a gain of 11.7 points. With $p=79\div120=0.658$ the standard error is $100\times\sqrt{2\times0.658\times0.342\div60}=8.7$ points. The gain is 1.3 standard errors.

**2. Question by question.** On 34 questions both are right, and on 15 both are wrong. Nine went from wrong to right, and two from right to wrong. Only those 11 carry information about the change. The standard error of the paired gain is $100\times\sqrt{(9+2)-(9-2)^2\div60}\div60=5.3$ points, so the gain is 2.2 standard errors. The 8.7 was too large, because it counted the difference between easy and hard questions as if it were chance.

**3. The exact answer.** Count the ways in which 11 fair coins fall 9 to 2 or more unevenly: $2\times(1+11+55)\div2048=0.065$. The rule of two standard errors is only approximate, and with 11 changed questions the two disagree. The honest summary is "a promising result, on the edge of what chance does". It is a good reason to run a longer test, and to line it up question by question.

**The common slip.** Reporting whichever of the three numbers looks best. Choose the method before you see the results. When the questions are the same, choose the paired one. It is the subject of Chapter 3.
:::
::::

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

::::: turn friend Tom has good news for you. What do you do?
Your friend Tom runs a café, and he has an AI assistant too. "Forget breathing," he says. "Offer yours a £20 tip. You only write the promise, and nobody pays. Mine went from 20 right out of 40 to 28. That's 20 points!" On your chance ruler, 20 points lies just inside the light band.

:::: door copy 41 Thank him, and add the tip to your instructions
~ 28 right answers instead of 20 sounds too good to miss.
# One month later
You were so sure of the tip that you told three other shop owners about it. Now one of them asks how much it has helped you, and you run the test at last.

In the evening the tip scores 25 of 40, against 21 without it, a gain of 10 points. The next morning it scores 20, against 22 without it, a loss of 5.

You have seen this pattern before. How surprising is a gap like Tom's, if the tip does nothing at all?
! Customers :: For a month they relied on a change that nobody had tested in your shop.
! Money :: The tip was free. Your good name with three other owners was not.
! What you know :: Tom's gain was 20 ÷ 11.2 = 1.8 standard errors. Chance could have made it.
& You used Tom's idea for a month before you tested it.
> The tip won one evening and lost the next morning. In this stop you find out how often chance alone makes a gap of a given size.
::::

:::: door drop 42 Tell him that it was only chance
~ His gain lies inside the bands of the ruler, so you leave your assistant as it is.
# Tom looks hurt
"How do you know?" he asks.

You look at the ruler again, and you do not know. His gain is 1.8 standard errors. Chance could have made it, but so could a tip that really helps.

How often would chance make a gap as large as his? "Sometimes" is not much of an answer to give a friend.
! Customers :: If the tip does work, they go on being told wrong prices that you could have prevented.
! Money :: You spent nothing, and you may have turned down something good.
! What you know :: A small test that shows nothing clear has not shown that there is nothing there.
& You told Tom that his result was chance, although you could not know that.
> Tom asked how you know, and you had no answer. This stop gives you one: how often chance alone makes a gap of a given size.
::::

:::: door ask 43 Ask him what else he tried first | maya
~ How a result was found can matter as much as the result.
# The best of nine
"Quite a few," says Tom. "Capital letters, flattery, telling it that my job was at risk. Nine things in all. The tip was the only one worth mentioning."

So the 20 points are the best of nine tries, and the best of nine is bound to look good. Tom is not hiding anything. He had not thought that it mattered.

You both look at his numbers again. If the tip did nothing, how often would a gap like that turn up?
! Customers :: Nothing changes for them today.
! Money :: It cost you five minutes and a coffee.
! What you know :: The tip looked better than it is, because eight failures were left out of the story.
& You asked Tom what else he had tried, and heard about the other eight.
> You know now that Tom's tip was the best of nine tries. In this stop you find out how often chance alone makes a gap of a given size, even in a single try.
::::
:::::

# Sitting 2

## 5. The shuffle test | 7 min

::: short fig-shuffle
This is a two-sided permutation test on the gap between two runs. Pool the 80 answers (48 right, 32 wrong), deal them into two piles of 40, and count the gaps of 15 points or more in either direction: 513 of 2,000, so $p=0.26$. The exact value is 0.254. An exact McNemar test, which uses the pairing, gives 0.21.

The verdict is that one evening gives no good reason to believe in the four words. It does not show that they do nothing.
:::

Welcome back. Suppose that the four words do nothing at all. How often would chance still give Maya a gap as large as the one on her first evening? The chance ruler in Figure 1.12 gave a quick answer: a gain of 15 points lies well inside what chance can do. A pack of cards gives a sharper one.

Write each answer from that evening on a card. There are 80 cards, and each one says "right" or "wrong". Without the four words 21 answers were right, and with them 27, so 21 + 27 = 48 cards say "right" and the other 32 say "wrong". The cards lie in two piles of 40, labelled "without the four words" and "with the four words".

Here is the key step. If the four words do nothing, the labels on the piles mean nothing either. Any card could just as well have landed in the other pile. So we may gather up all 80 cards, shuffle them, and deal two new piles of 40. Whatever gap appears between the new piles was made by shuffling, and by nothing else. Do that many times, and you see what chance can do.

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

**Precisely:** the test takes as its null hypothesis that the labels "old" and "new" are exchangeable. The p-value is the probability, under that hypothesis, of a gap at least as large as the observed one in absolute value. A share of 0.26 from 2,000 random shuffles estimates it with a standard error of about 0.01.
:::

:::: activity Activity 4. Shuffle the cards | 2 min
1. **Look at the two piles.** They are Maya's real ones: 21 of 40 right without the four words, and 27 of 40 with them. The gap is 15 points.
2. **Predict.** If you shuffle 100 times, how many shuffles will show a gap of 15 points or more, in either direction? Write your number down.
3. **Press play once.** The cards are mixed and dealt again. Read the new gap, and find its bar on the chart.
4. **Press *Shuffle up to the next 100*.** The orange bars are the gaps at least as large as Maya's.
5. **Press *All 2,000*,** and read the last tile. It is the p-value.
::::

::: fig shuffle
**Figure 1.14** Shuffling Maya's 80 answers. *Reading guide:* each square is a card, filled for "right" and hollow for "wrong", dealt into two new piles of 40. In the chart underneath, a bar's place on the line is the gap between two new piles, in points, and its height is the number of shuffles that gave that gap. Orange bars are gaps of 15 points or more in either direction, at least as large as Maya's. The tiles give the number of shuffles and the share that are orange, which is the p-value.
:::

::: solution What you should have seen
Most shuffles give a small gap, but large ones are not rare. Of the 2,000 shuffles, 513 have a gap of 15 points or more, so the p-value is 513 ÷ 2,000 = 0.26. In plain words, if the four words did nothing, Maya would still see a gap as large as hers about one time in four.
:::

::: key How to read a p-value
Many people treat a p-value below 0.05, one time in twenty, as a sign that something more than chance is at work. Maya's p-value is 0.26, which is nowhere near it. Her evening gives her no good reason to believe in the four words.

The line at 0.05 is a habit, not a law of nature. If a wrong decision would cost you a great deal, ask for a smaller p-value.
:::

The shuffle also ignores something that Maya knows: both versions answered the same 40 sums. Chapter 3 puts that fact to work, and gets a sharper test from the same answers.

::: widget four-p
:::

::: warning What a p-value does not tell you
A p-value of 0.26 does **not** mean that there is a 26% chance that the four words do nothing. It answers a narrower question: if they did nothing, how often would we see a gap like this one?
:::

:::: pill deep exact The exact answer, and a sharper test | 1.5 min
**No shuffling needed.** The number of "right" cards in the new pile follows a hypergeometric distribution: 40 cards drawn from 80, of which 48 say "right". Adding up the outcomes at least as uneven as Maya's gives an exact two-sided p-value of 0.254, close to the 0.26 from our 2,000 shuffles. A normal approximation needs a continuity correction to come close: $z=(15-2.5)\div10.95=1.14$ gives 0.254, but $15\div10.95=1.37$ gives 0.17, because the gap between the two shuffled piles can move only in jumps of 5 points. The correction, 2.5 points, is half a jump.

**Pairing.** The shuffle test here treats the 80 answers as unrelated. In fact both runs answered the same 40 questions. On the first evening 11 questions went from wrong to right when the four words were added, and 5 went from right to wrong. The other 24 did not change, so they say nothing about the difference. An exact test on the 16 that changed (McNemar's test) gives a p-value of 0.21. The verdict is the same this time. Pairing helps most when some questions are always easy and others always hard, and Chapter 3 is about it.
::::

:::: pill test hundred A hundred changes | 3 min
A company tests 100 changes to its AI assistant in a year. Suppose that 10 of them really help. Its tests detect 80% of the changes that help, and 5% of the useless ones pass by chance, with a p-value below 0.05.

1. How many changes will pass?
2. Of those that pass, what share is useless?
3. The company makes its tests much shorter, to save time. They now detect only 20% of the changes that help. What happens to that share?

::: workspace
:::

::: solution Solution
| | Helpful changes that pass | Useless changes that pass | Useless share |
|---|---|---|---|
| Long tests | $10\times0.80=8$ | $90\times0.05=4.5$ | $4.5\div12.5=36\%$ |
| Short tests | $10\times0.20=2$ | $90\times0.05=4.5$ | $4.5\div6.5=69\%$ |

**Meaning.** On average 12.5 changes pass the long tests, and more than a third of them do nothing. With short tests it is more than two thirds. Nobody has cheated, and every one of them has a p-value below 0.05.

**The common slip.** Reading a p-value below 0.05 as "there is less than a 5% chance that this change is useless". The 5% describes what useless changes do. To say how likely a change is to be useless, you also need to know how many of the ideas you test are good ones, and how well your test detects them.
:::
::::

:::: pill hard branches What should you shuffle? | 6 min
Eight branches of a company each tried two versions of an assistant, with 25 questions for each version.

| Branch | A | B | C | D | E | F | G | H | All |
|---|---|---|---|---|---|---|---|---|---|
| Old, right of 25 | 10 | 12 | 17 | 16 | 18 | 16 | 15 | 16 | 120 of 200 |
| New, right of 25 | 22 | 21 | 16 | 18 | 16 | 17 | 15 | 17 | 142 of 200 |

An analyst put all 400 answers on cards, shuffled them as Maya did, and reports a p-value of 0.03.

1. Look at the branches one by one. What do you notice?
2. If the change did nothing in any branch, "old" and "new" could be swapped inside each branch. There are $2^8=256$ ways to do that. In how many is the total difference 22 or more, in either direction?
3. The company has 300 branches. Which p-value speaks about them?

::: workspace
:::

::: solution Solution
**1. The differences.** They are +12, +9, −1, +2, −2, +1, 0 and +1. Two branches make 21 of the 22 extra right answers. In the other six nothing much happened.

**2. Swapping inside branches.** Without their signs, the differences add up to 28. The total stays at 22 or more when those that point the other way add up to 3 or less. From 1, 1, 1, 2 and 2 you can choose such a set in 16 ways, counting the empty one. Branch G has a difference of 0 and can be swapped freely, which makes 32. The other direction makes 64. The p-value is $64\div256=0.25$.

**3. Which one?** The 0.25. The analyst's shuffle treats 400 answers as 400 separate pieces of evidence about the company. For a statement about branches there are only eight pieces, and they disagree. The 0.03 answers a narrower question: could chance in single answers have made this gap, in these eight branches?

**What to do next.** Find out what A and B have in common. They had the lowest scores to begin with, so perhaps the change helps only where the assistant was weak. Perhaps those two branches had an unusual month. New data from other weak branches would tell you.

**The common slip.** Shuffling the smallest thing you can count. Shuffle the units that you want to speak about.
:::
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

::::: turn verdict The four words have a p-value of 0.26. What do you do now?
Two weeks have passed. The words are still in your assistant's instructions. You went on running both tests after closing time, and your notebook now holds ten evenings. Your p-value comes from the first one only. If the words did nothing, you would see a gap like that of your first evening about one time in four.

:::: door out 51 Take them out, and announce that they do nothing
~ 0.26 is far above 0.05, so the matter is closed.
# At dinner
"It's proved," you tell your brother. "The four words do nothing."

"Does 0.26 prove that?" he asks. "Or does it say that one evening could not show it?"

He is right. One evening of 40 sums could easily miss a small improvement. You have ten evenings in your notebook, and you announced the result after one.
! Customers :: They lose nothing that anybody can show.
! Money :: A small improvement could have slipped away, and you would not know.
! What you know :: Less than you said you did. One evening gave you no reason to believe in the words. It did not prove that they fail.
& You closed the case after one evening.
> You closed the case after one evening, and your brother noticed. In this stop you use all ten evenings, and a computer does the counting.
::::

:::: door all 52 Look at all ten evenings before you decide | maya
~ One evening cannot settle it, and your notebook holds more.
# Four hundred answers each
Your brother reads out the scores, and you add them up.

::: tenevenings 52
:::

With the four words, 223 of the 400 answers were right. Without them, 226 of the 400 were right.

"Ten evenings of deep breaths," he says, "and three right answers fewer."
! Customers :: Taking the words out will not harm them, as far as anybody can see.
! Money :: It costs you one more evening, and you stop relying on words that show no gain.
! What you know :: Ten evenings show no sign that the words help. A very small effect could still be hiding.
& You waited until you could use all ten evenings.
>> 6 you have the ten evenings added up, and you don't need the code today
> You added up all ten evenings, 223 right answers against 226. In this stop a few lines of code check how surprising a difference like that would be.
::::

:::: door again 53 Shuffle again until the p-value looks better
~ Every new set of shuffles gives a slightly different number.
# The twentieth try
You get 0.26. Then 0.25, then 0.27, then 0.26 again. By midnight you have shuffled the same 80 cards twenty times over, and the number has hardly moved.

You could write down the smallest one and forget the others. You think of what you would say to a customer who did that with prices.

Shuffling the same answers again tells you the same thing again. Only new answers could change the verdict.
! Customers :: They get a tired shopkeeper in the morning.
! Money :: It costs you a night's sleep, and brings in nothing.
! What you know :: What you knew at the start of the evening.
& You shuffled the same cards again and again, and learnt nothing new.
> You shuffled the same 80 cards until midnight. In this stop a computer does it in a moment, and you bring in all ten evenings.
::::
:::::

## 6. The same ideas in code: Python or R | 8 min

::: tenevenings 60
:::

::: short cell-1 cell-2 cell-3
Cell 1 holds Maya's ten comparisons, with an average gain of −0.75 points. Cell 2 compares the formula (11.1 points) with the spread of her ten gains (9.7 points). Cell 3 is the shuffle test, as a function that you can reuse. If 21 of 40 are right in the old run, the new run needs 31 of 40 to bring the p-value below 0.05.
:::

Nobody wants to shuffle 80 cards 2,000 times by hand. A computer does it in a moment, and the code is short enough to read. With three short cells here, and a fourth in Section 7, Maya can check any comparison like hers, and so can you. If you would rather not read code, read what each cell prints and the paragraph after it.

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

**Precisely:** the sample standard deviation of $x_1,\dots,x_n$ is $s=\sqrt{\sum_i(x_i-\bar x)^2\div(n-1)}$. We divide by $n-1$ because the average $\bar x$ was worked out from the same numbers. The standard deviation of an estimate over repeated samples is what we call its standard error.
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

:::: pill test peek Stop when it looks good | 3 min
Tom tests a change that does nothing. Each evening he runs his 40 questions once with it and once without it, adds the answers to those of the earlier evenings, and does a shuffle test on the total. He stops as soon as the p-value is below 0.05, and gives up after ten evenings.

1. Before you read on, write down how often you think he will announce a difference that is not there.
2. Tom says: "I used all my data, and I left nothing out." Is he right? What is still wrong?
3. How could he look at his results every evening and still be fair?

::: workspace
:::

::: solution Solution
**1. How often.** We simulated 4,000 people doing what Tom does, on Maya's 40 questions. About 11 in 100 announced a difference. When they looked only once, after the tenth evening, it was about 3 in 100. That is fewer than the 5 in 100 that the limit of 0.05 allows, because the shuffle test is over-cautious when both versions answer the same questions.

**2. What is wrong.** He is right that he left nothing out. The trouble is that the results decided when to stop. He gave chance ten opportunities to look convincing, and stopped at the first one.

**3. A fair way.** The simplest is to fix the number of evenings first. He may look every evening, as long as he does not stop early because of what he sees. If he must be able to stop early, he needs a stricter limit than 0.05 at each look. Methods for that exist, and they are used in medical trials under the name of *group sequential* designs.

**Try it in code.** Put `shuffle_test` from Cell 3 inside a loop over ten evenings. Give both versions the same success rate, and count how often the loop stops early.
:::
::::

:::: pill hard pounds Average or median? | 6 min
This time the result is not right or wrong, but the size of a mistake. An assistant estimated the cost of ten repairs with the old instruction, and of ten other repairs with a new one. Here is how far each estimate was from the final bill, in pounds.

```text
Old   14  9 12 20 16 11 18 13 17 10
New    4  6  3  8  5  7  2  9  6 95
```

1. Change `shuffle_test` from Cell 3 so that it compares any two lists of numbers, first by their averages and then by their medians. What are the two p-values?
2. Explain in words why they are so different.
3. Which one would you report?

::: workspace
:::

::: solution Solution
**1. The two tests.** The averages are £14.00 and £14.50, a gap of 50p, with a p-value of 1.00. The medians are £13.50 and £6.00, a gap of £7.50, with a p-value of 0.012. These come from all 184,756 ways of dealing the twenty numbers into two piles of ten. With 2,000 shuffles you should be close.

**2. Why.** Nine of the ten new estimates are at least as close as the best of the old ones. The tenth is £95 out. That single number decides the average, and in every shuffle the pile that receives it has the larger average, by at least 50p. The median hardly notices it.

**3. Which to report.** The two answer different questions. "Is a typical estimate closer?" is about the median, and the answer is probably yes. "What will the mistakes cost us over a year?" is about the average, and one mistake of £95 undoes all the improvement. Report both, say which one you had chosen beforehand, and read the £95 case before anybody switches. If it can happen again, it matters more than either p-value.

**In code.** Replace the line that works out the gap by one that takes the measure as an argument, such as `statistics.mean` or `statistics.median` in Python, and `mean` or `median` in R. Nothing else in the test changes, and that is the strength of a shuffle test.

**The common slip.** Removing the £95 as an "outlier" because it spoils the result.
:::
::::

::::: bridge 6 Can a few lines of code do this?
Over ten evenings the four words changed the score by −0.75 points on average. That is no sign that they help. The code is there whenever you want it.
?? Does that prove that they do nothing?
- Yes :: It shows no sign of a gain. A very small effect could still hide in 400 answers.
+ No, but there is no reason to expect a gain :: That is right. The evidence goes no further than that.
:::::

::::: stop code The test in code
- A few lines of Python or R deal the cards 2,000 times in a moment.
- Both languages give a p-value of 0.26 for Maya's evening.
- On 40 questions, only a very large gain brings the p-value below 0.05.

?? Python counts 513 large gaps in 2,000 shuffles, and R counts 516. What does that tell you?
- One of the two programs has a mistake :: Both are right. Each one shuffles the cards in its own order.
+ The shuffles are random, so small differences are expected :: Yes. Both counts round to a p-value of 0.26, and the verdict is the same.
- The test cannot be trusted :: The difference is 3 shuffles in 2,000. It would take far more than that to change the verdict.

**In the shop.** A laptop on the workbench runs the test while Maya looks after her customers.
:::::

::::: turn plan You have a new idea and a free weekend. How do you test it? | always Go on: you have a new idea
Ten evenings show no sign that the four words help. Your new idea is to tell the assistant: "Work through the problem step by step." The weekend is long enough to run the 40 sums about 20 times.

:::: door once 61 Test it once tonight, and take the weekend off
~ One run with the new instruction, and one without.
# Saturday night
The new instruction gets 26 of the 40 sums right, and the plain assistant gets 21. That is a gain of 12.5 points, or 1.1 standard errors. It looks good.

So did the first evening with the four words. You switch the new instruction on, but you are back where you started: hoping.
! Customers :: They may be told fewer wrong prices, or they may not.
! Money :: You have a free Sunday, and an instruction you cannot vouch for.
! What you know :: In a single test, a real improvement and a passing one can look the same.
& You tested your new idea only once.
> You have one good result, and you have had one of those before. This stop shows what Maya found when she gave the same idea ten tests.
::::

:::: door ten 62 Give this one idea the whole weekend | maya
~ Ten runs with it and ten without. You decide to count all of them, whatever they show.
# Sunday evening
You wrote "ten and ten" on the calendar before you started, so there was no question of stopping at a good moment. Some runs went well and some did not. You counted them all.

You now have 400 answers from each version, instead of 40. You haven't added them up yet.

You will add them up on Monday.
! Customers :: They wait until Monday.
! Money :: It costs you a whole weekend.
! What you know :: You have enough answers to tell a real gain from a passing one.
& You gave one idea ten fair tests, and counted every one.
>> 8 you planned a fair test yourself, and counted every run
> You have 400 answers from each version, and you decided in advance to count them all. This stop shows what they say.
::::

:::: door many 63 Test ten different ideas, and keep the best
~ Each idea gets a single run, and the highest score wins.
# The prize-giving
You give ten ideas one run each, and choose the one with the highest score. It feels like a productive weekend.

Suppose that nine of the ten do nothing, and only "step by step" really helps. In our simulation, the best of the nine useless ideas scored at least as high as the one that works in 493 of 1,000 attempts. You may well have chosen the wrong one.
! Customers :: If the wrong idea won, they are told as many wrong prices as before.
! Money :: The idea that would have saved you sales may be in the bin.
! What you know :: Many small tests always find a winner. Often it is not the right one.
& You chose the best of ten ideas after one run each.
> You chose the best of ten ideas, and it may be the wrong one. This stop shows what Maya found when she gave one idea all her time.
::::
:::::

## 7. A change that really works | 13 min

::: short cell-4
"Step by step" gets 285 of 400 right against 226 of 400, a gain of 14.75 points. Its 95% bootstrap interval runs from 8 to 21. "Take a deep breath" gains −0.75 points, with an interval from about −8 to 6.

One caution: the 400 answers are ten runs of the same 40 questions, so they say less about other questions than 400 different ones would.
:::

Maya has a new idea. Instead of asking her assistant to breathe, she asks it to do something useful: "Work through the problem step by step". One good evening is not enough for her now. She plans the test before she runs it: ten comparisons, all of them counted, whatever they show.

The new instruction wins. With it, 285 of 400 answers are right. Without it, 226 of 400 are right. (Each comparison asks the same 40 sums of both versions, and ten comparisons give 40 × 10 = 400 answers from each.) That is a gain of 71.25% − 56.5% = 14.75 points.

The number should look familiar. It is almost the same gain as on that first evening. The difference is that it now rests on 400 answers from each version instead of 40.

How can she show that difference to somebody else? She can draw a line through the result, to show how far chance might have moved it. With 40 answers the line is long, and with 400 it is much shorter. The line is called an **error bar**, and a gain should always be reported with one.

::: term #bar Error bar
A range drawn around a result. *Picture:* the "plus or minus 3 points" printed under an opinion poll. The **true gain** is the one that Maya's 40 questions would show if she could repeat the test without end, and the error bar tells you where it could reasonably be. We use a **95% interval**, the usual choice. It is made by a method that captures the true gain about 95 times in 100.

**Precisely:** this is a 95% confidence interval from the percentile bootstrap. If you repeated the whole experiment many times, about 95 in 100 of the intervals made this way would contain the true gain. Here it is slightly more than 95, because pooling the 400 answers ignores that some questions are always easier than others. The 95% describes the method. It is not the probability that this one interval contains the true gain.
:::

::: fig anatomy
**Figure 1.15** How to read an error bar. *Reading guide:* the dot is the gain that was measured. The line through it runs from the lowest to the highest value that the true gain could reasonably have. The dashed line marks zero, which means no change. The upper bar is Maya's new instruction, "step by step". The lower one is "take a deep breath". *To remember it:* look at whether the bar touches zero, not only at the dot.
:::

### Where an error bar comes from

Maya cannot repeat her ten comparisons 2,000 times. A computer can imitate that, using only the answers she has.

Imagine two bags, one for each version of the assistant. Each bag holds 400 slips of paper, one for each answer, marked "right" or "wrong". Take a slip from the first bag, write down what it says, and put it back. Do this 400 times, and you have a new set of answers that Maya might have seen. Do the same with the second bag, and work out the gain between the two new sets.

The computer does this 2,000 times and sorts the 2,000 gains. We leave out the lowest 2.5% and the highest 2.5%, and the range that remains, the middle 95%, is the error bar. The method is called the **bootstrap**.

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

One caution: ten runs of the same 40 questions are not quite as informative as 400 different questions. The error bar here speaks about Maya's 40 questions. To speak about new questions, you draw whole questions from the bag, each with all of its answers, instead of single answers. Chapter 7 shows how to allow for repeated questions, and [Miller (2024)](#ref-miller) gives a clear account for AI tests.
::::

Cell 4 makes the error bar for both of Maya's ideas. If it is your first cell, choose Python or R with the tabs at the top, and press play. The page runs the three cells of Section 6 for you first. If you would rather not read code, read the paragraph under the output.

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

:::: pill test worth Is it worth paying for? | 3 min
"Step by step" makes the answers longer, and suppose that this adds £35 a week to the bill for Maya's assistant. Forty customers a week ask a hard sum. Maya estimates that one in three of those who are told a wrong price would otherwise have bought something, and that a sale earns her £30.

1. What is the gain worth in a week? Work it out for 14.75 points, and for both ends of the error bar, 8 and 21.
2. Should she pay?
3. Which of her numbers deserves the most suspicion?

::: workspace
:::

::: solution Solution
| Gain | Fewer wrong prices a week | Sales saved | Worth | After paying £35 |
|---|---|---|---|---|
| 8 points | $40\times0.08=3.2$ | 1.07 | £32 | −£3 |
| 14.75 points | $40\times0.1475=5.9$ | 1.97 | £59 | £24 |
| 21 points | $40\times0.21=8.4$ | 2.8 | £84 | £49 |

**2. The decision.** Probably yes. She would expect to be £24 a week better off, and even at the low end of the error bar she loses only £3. She may also care about honest prices for their own sake.

**3. The weakest number.** It is "one in three". The gain rests on 800 answers, and that estimate rests on nothing but her judgement. The instruction pays for itself if at least $35\div(5.9\times30)=20\%$ of those customers would have bought. So the useful question is whether she believes it is more than one in five.

**Meaning.** "Is the gain real?" and "is it worth paying for?" are two questions. An error bar answers the first. The second also needs costs, values and a decision.
:::
::::

:::: pill hard clusters Whose error bar is right? | 6 min
A team tested two versions of an assistant on the same 12 questions, ten runs each. Here are the right answers out of ten.

```text
No.   1  2  3  4  5  6  7  8  9 10 11 12
Old   9  8 10  7  6  9  3  2  5  8  4  1
New   9  9 10  6  6 10 10  9  5  7  5  1
```

The report says: "72 of 120 against 87 of 120, a gain of 12.5 points, with an error bar from 1 to 24. The new version is better."

1. How did the team get its error bar?
2. Work out the difference for each question, and make an error bar from those 12 numbers: their average, plus or minus two standard errors. What changes?
3. Which error bar would you use to decide about next month's questions?

::: workspace
:::

::: solution Solution
**1. The team's error bar.** They treated the 120 answers of each version as separate: $100\times\sqrt{(0.6\times0.4+0.725\times0.275)\div120}=6.1$ points, and two of those on either side of 12.5.

**2. One number per question.** The differences are 0, 1, 0, −1, 0, 1, 7, 7, 0, −1, 1 and 0, out of ten. Their average is 1.25, which is the same 12.5 points. Their standard deviation is 2.77, so the standard error is $2.77\div\sqrt{12}=0.80$ of an answer in ten, or 8.0 points. The error bar now runs from about −3.5 to 28.5, and includes zero. With only 12 numbers it should be a little wider still.

**3. Which one?** The second. Next month brings new questions, and this test has seen only 12. Ten runs tell you a great deal about each of the 12, and nothing about a thirteenth. A bootstrap should therefore draw whole questions from the bag, each with all its runs.

**What the numbers also say.** Questions 7 and 8 make 14 of the 15 extra right answers. The useful finding may be "the new version can do one kind of question that the old one could not". Look at what the two have in common, and write more of that kind.

**The common slip.** Calling this "a test on 240 answers". It is a test on 12 questions.
:::
::::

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

::: short fig-forest fig-plan
Of five ideas, only "step by step" has an interval clear of zero. Two warnings for planning:

- **Many tries.** Test four useless tricks once each, and at least one looks 10 or more points better in 427 of 1,000 attempts. Test the winner again, on its own.
- **Power.** To detect a true gain of 10 points at $p=0.565$, with 80% power at the 5% level, you need about 386 independent answers per version. Runs of the same questions are not independent.
:::

Maya also tried three other popular tricks: saying please, offering the assistant a £20 tip, and telling it that it is an expert. Figure 1.17 shows all five ideas.

::: fig forest
**Figure 1.17** Five ideas, ten comparisons each. *Reading guide:* each row is one idea. The dot is its gain over the plain assistant, on 400 answers from each version, and the line through it is the 95% error bar. The numbers on the right are the gain and, in brackets, the two ends of the bar, in points. Grey error bars include zero, so the idea may do nothing. The green one does not. *To remember it:* look at where the bar is, not only at the dot.
:::

In real life Maya would never know the whole truth. We built this simulation, so we can look behind the curtain. "Step by step" really does help Maya's assistant, by 11.9 points on average, and that value lies inside the green error bar. The other four ideas do nothing at all. Our methods picked out the one idea that works, and raised no false alarm about the other four.

::: warning Try enough tricks, and chance will make one look good
Suppose Maya tests the plain assistant once, and then four tricks that do nothing, once each, on the same 40 questions. How often will at least one trick look 10 or more points better? In our simulation it happened in **427 of 1,000** attempts. This is a bias, like those in Section 3: if you report only the winner, its gain is too high on average. So test the winner again, on its own, before you believe it. Chapter 11 returns to this problem.
:::

### Plan a fair test

Maya's next idea might be worthless or excellent, and she does not know which. How large a test does she need? Figure 1.18 is a playground for finding out. Imagine 400 shop owners who all have the same idea and all run the same test. Because of chance, each of them sees a different gain.

:::: activity Activity 6. How large a test would you trust? | 3 min
1. **Read the three controls.** The first sets how good the idea really is, which nobody could know in real life. The second sets how many different questions are in the test. The third sets how many times each version of the assistant answers all of them. The playground uses its own examples: its *good idea* has a true gain of about 11 points, a little less than "step by step".
2. **Choose *Maya's first evening*** and press play. The idea does nothing. Read off how many of the 400 would celebrate.
3. **Choose *A good idea, tested once*.** Predict how many of the 400 will pass the shuffle test, and then press play. The second tile under the chart gives the answer.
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

::: solution What you should have seen
With an idea that does nothing, tested once on 40 questions, 75 of the 400 shop owners see a gain of 10 points or more, and would celebrate. Only 1 of the 400 passes the shuffle test. With a limit of 0.05 you might expect about 10, counting gains only. The test is over-cautious here, because on so few answers it moves in jumps, and because it ignores that both versions answered the same questions. The same caution makes it miss some good ideas. With an idea that really adds about 11 points, a single run convinces the shuffle test for only 41 of the 400. With ten runs, 375 of the 400 can show it. A small test misleads you in both directions: it makes useless ideas look good, and it hides good ones.

For step 5, here is one reasonable answer. With 100 questions and three runs of each version, 316 of the 400 shop owners can show that the good idea works. That is about four in five, a target many researchers use when they plan a study.
:::

:::: pill deep power How many answers do you need? A formula for planning | 1 min
The share of tests that detect a real gain is called the *power*. For two versions with a success rate near $p$, a true gain of $d$ points, a two-sided 5% test and 80% power, each version needs about

$$n\approx\frac{2\,p(1-p)\,(1.96+0.84)^2}{(d/100)^2}$$

answers. With $p=0.565$ this gives 386 answers per version to detect a gain of 10 points, and 1,543 to detect 5. Halving the gain needs four times as many answers. For the good idea in Figure 1.18 the true gain is 11.2 points, and the formula asks for 308 answers. The playground agrees: 100 questions with three runs is 300 answers, and 79% of the owners detected the gain.

The formula treats all the answers as independent. Repeated runs of the same questions are not, so more questions are worth more than more runs. Chapter 7 returns to this.
::::

## 8. What the research says | 3 min

Maya is invented, but the four words are famous. Here is where they came from, and what happened when other researchers tested tricks of the same kind.

::: research Three studies worth knowing
**1. Where "take a deep breath" came from.** [Yang and colleagues](#ref-yang) at Google DeepMind asked one language model to search for better instructions for another. On a set of school maths problems, the best instruction found for the model PaLM 2-L was "Take a deep breath and work on this problem step-by-step". It scored 80.2%, against 71.8% for "Let's think step by step".

*How strong is this?* The test had 1,319 questions, so by (1.1) and (1.2) the standard error of a gain is only about 1.8 points, and 8.4 points is far more than chance usually makes. But this was the winner among a great many instructions tried, on a model that is now old. It also asks for step-by-step work, so it cannot tell us what the breath adds by itself.

**2. Tips and threats.** [Meincke and colleagues](#ref-tips) tested whether offering a tip to a model, or threatening it, improves its answers to hard questions. They found that it generally makes no significant difference overall, meaning none that could be told apart from chance, although it can change the result on a single question.

*How strong is this?* Each question was asked many times, which is the lesson of this chapter. It is a report rather than a journal article, and it covers models that were available in the spring of 2025.

**3. Most tests do not report how far chance could move them.** [Bean and colleagues](#ref-bean) reviewed 445 published tests of language models. Only 16% used uncertainty estimates or statistical tests to compare results.

*How strong is this?* Twenty-nine expert reviewers took part, and the work was published at NeurIPS, a leading AI conference. When you next see a claim that one AI beats another, look for the error bar. It is usually missing.
:::

So should *you* ask your assistant to take a deep breath? It is unlikely to do much harm, but nothing here gives you a reason to expect that the breath itself will help, and we have not found a study that tests those four words alone on a recent model. Asking for step-by-step work has better evidence behind it: [Kojima and colleagues](#ref-kojima) found large gains in 2022. Many recent assistants already work that way without being asked, and for them [the request adds little](#ref-cot). The only way to know for your own assistant and your own questions is to test it, and now you can.

::::: mycase tries How was your own case found?
The best of many tries is bound to look good.
?? Was it the only thing that was tried, or the best of several?
- The only one :: Then this trap does not apply. The other questions still do.
- The best of several :: Then it probably looks better than it is. Test it again, on its own.
- I don't know :: People often leave out what did not work, without meaning any harm. Ask in a friendly way.
=> What else was tried first?
:::::

:::: pill test slide Read this slide | 3 min
You are in a meeting, and this appears on the screen: "We tried 30 versions of our prompt on the same 100 questions. The best one scored 93%, against 82% for the original (p = 0.03). We recommend that everybody switches today."

Every number on the slide is correct. What are the three most important things to ask, and why? Try to put a number on at least one of them.

::: workspace
:::

::: solution Solution
**1. "How did the winner do in a second test, on new questions?"** It is the best of 30. If all 30 were as good as the original, and their results were independent, the probability that at least one of them shows a gap at 0.05, in either direction, would be $1-0.95^{30}=79\%$. For an apparent improvement, as on this slide, it would be $1-0.975^{30}=53\%$. The p-value on the slide would be fair for a single version, chosen in advance.

**2. "Where did the 100 questions come from?"** The same questions were used to choose the prompt and to praise it, so the 93% is probably too high. The questions may also be easier than those your own colleagues ask.

**3. "What happens when it is wrong, and is it wrong in new ways?"** An average can improve while one kind of question gets worse. For a decision that affects everybody, ask to see the 7 wrong answers beside the original's 18.

**What you might propose.** Test the winner and the original once more, on new questions, with the number of runs fixed in advance. If the gain holds, switch. It delays the decision a little, and it may save everybody from switching to something that is no better.

**The common slip.** Dismissing the result. The best of 30 may well be a real improvement. The slide does not yet show it.
:::
::::

:::: pill hard shrink Ten gains on one page | 6 min
A team tested ten ideas, each against its own fresh run of the present version. Every gain has a standard error of 2.5 points. These are the ten gains, in points.

```text
9.0   6.5   6.0   4.0   3.0
2.0   1.0   0.0  −1.0  −3.0
```

1. If none of the ideas did anything, how large would the variance of the ten gains be? How large is it?
2. A strict rule for ten tests asks for a p-value below $0.05\div10$, which is a gain of about 2.8 standard errors. Which ideas pass?
3. The best idea gained 9 points. What gain would you forecast for it in a second test?

::: workspace
:::

::: solution Solution
**1. The variance.** With no effects at all, the gains would vary by chance only, with a variance of about $2.5^2=6.25$. The variance of the ten gains is 13.7. So about $13.7-6.25=7.5$ is left for real differences between the ideas. With ten gains this is a rough figure.

**2. The strict rule.** The limit is $2.81\times2.5=7.0$ points, so only the first idea passes. The rule controls the risk of even one false alarm among the ten. It does not say that the other nine do nothing, and part 1 suggests that some of them do something.

**3. The forecast.** About $7.5\div13.7=55\%$ of the variation is real. So keep 55% of the distance from the average gain, which is 2.75 points: $2.75+0.55\times(9-2.75)=6.2$ points. This is called *shrinkage*. The best of ten is usually both good and helped by chance, and the forecast removes the part that chance probably added. By the same sum, the second idea is worth about 4.8 points and the last about −0.4.

**What to do.** Run the first two or three again on new questions. Plan the test for a gain of about 6 points and not for 9, or it will be too small.

**The common slip.** Putting 9 points in the business case. A forecast of 6 is less exciting, and it is more likely to be kept.
:::
::::

::::: bridge 8 How large a test would you trust?
Try enough ideas once each, and chance will make one of them look good. So test a winner again, by itself, before you trust it.
?? A friend tries 20 prompts, once each, and shows you the best. What do you say?
- "Use it. It beat 19 others." :: The best of 20 single tests is bound to look good, even if all 20 are equally good.
+ "Could you test that one again, by itself?" :: That is right. A gain made by chance tends to fade.
:::::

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

::::: turn monday It is Monday morning. What do you do with the idea that works? | always Go on: it is Monday morning
The weekend was only a beginning. In the evenings since then, "step by step" has had ten tests beside the plain assistant. On 400 answers from each version it gained 14.75 points. If 40 customers a week ask a hard sum, about 6 fewer of them will be told a wrong price. The error bar allows anything from 3 to 8. You gave four popular ideas the same ten tests, one idea at a time, and none of them showed a gain: the deep breath, saying please, a promised tip, and telling the assistant that it is an expert.

:::: door all 81 Switch on all five ideas together
~ If one instruction helps, five should help more.
# Five notes on the window
Your assistant is now asked to breathe, to be an expert, to say please, to expect a tip, and to work step by step, all at once.

At the end of the week a customer complains about a price. Is one of the five to blame? You tested each idea by itself, and you never tested the five together. So you have no evidence about the assistant that your customers are using now.
! Customers :: They use a version that has never been tested.
! Money :: You had a gain that you could count on, and now you cannot be sure of it.
! What you know :: A result belongs to the version that was tested, and to no other.
& You switched on five ideas together, and nobody had tested them together.
> You switched on a mixture that nobody has tested. The exercises in this stop help you to spot claims that rest on the same mistake.
::::

:::: door again 82 Switch on that one idea, and test it every month | maya
~ An assistant can change when the company behind it updates it.
# The first Monday of the month
You switch on "step by step" and nothing else. Then you write "test" on the first Monday of every month.

It is a dull job, and it takes you an hour or two. Most months you see no sign of a change. A single run would miss a small one, so twice a year you repeat all ten.
! Customers :: Of every 40 with a hard sum, about 6 fewer are told a wrong price. It could be as few as 3 or as many as 8.
! Money :: You lose fewer sales, and spend an hour or two a month on tests.
! What you know :: What works, roughly by how much, and whether there is any sign that it has stopped.
& You kept the one idea that worked, and went on testing it.
> You kept one idea, and a date in the calendar for the next test. The exercises in this stop use the same tools on other people's claims.
::::

:::: door done 83 Switch on that one idea, and stop testing
~ The test is finished, and you have a shop to run.
# Spring
For a few months all goes well. Then the company behind your assistant releases a new version. You read about it in the news.

Does "step by step" still help the new version? Perhaps it helps more, and perhaps not at all. Your 800 answers came from an assistant that no longer exists.
! Customers :: They were well served at first. Now nobody can say.
! Money :: You lost fewer sales for a while.
! What you know :: What worked in the past.
& You kept the one idea that worked, and stopped testing.
> You stopped testing, and then the assistant changed. The exercises in this stop keep your tools sharp for the next time.
::::
:::::

## 9. Exercises | 5 min

Sooner or later, somebody will show you a result like Maya's first evening. Here are two to practise on.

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

:::: pill test budget Three ideas, one budget | 3 min
A team has three ideas for improving its assistant, and can pay for 1,200 answers in all. About 60% of the present answers are right. Every version answers its own questions, drawn at random from a long list. There are two plans.

- **Plan A:** three separate tests. Each has 200 answers from the present version and 200 from the version with the idea.
- **Plan B:** one test of four versions, the present one and the three with an idea. Each version has 300 answers.

1. How large is the standard error of a gain under each plan?
2. What could go wrong under plan B that could not go wrong under plan A?
3. The best of the three ideas gains 9 points. What should the team do before it announces that number?

::: workspace
:::

::: solution Solution
**1. The standard errors.** With 60% right, one version with $n$ answers has a standard error of $\sqrt{0.6\times0.4\div n}$, and a gain has $\sqrt2$ times that.

- Plan A: $\sqrt{2\times0.24\div200}=0.049$, or 4.9 points.
- Plan B: $\sqrt{2\times0.24\div300}=0.040$, or 4.0 points.

Plan B is more precise for the same money, because one set of answers from the present version serves in all three comparisons.

**2. A shared weakness.** If the present version happens to score low in plan B, all three ideas look better than they are. In plan A, a low score by chance affects one comparison only.

**3. Test the winner again.** The team picked the best of three, and the best of several gains is usually partly chance. It should run the winner and the present version once more, on new questions, and announce the gain from that run.

**The common slip.** Announcing the 9 points because they are more than two standard errors from zero. That rule was made for one comparison, chosen before anybody saw the results.
:::
::::

:::: pill hard mix Better at everything, and worse overall | 6 min
A company compares January, with the old version, and March, with the new one.

| | Simple questions | Difficult questions | All |
|---|---|---|---|
| January, old | 270 of 300 (90%) | 50 of 100 (50%) | 320 of 400 (80%) |
| March, new | 94 of 100 (94%) | 171 of 300 (57%) | 265 of 400 (66%) |

One manager says: "It fell by 14 points. Switch it back." Another says: "It is better at both kinds of question."

1. How can both be right about the figures?
2. In a normal month, 60% of the questions are simple. Estimate the gain for a normal month, and its standard error.
3. You can pay for 200 more answers. Where would you spend them, and what would you recommend today?

::: workspace
:::

::: solution Solution
**1. The mixture.** In January three quarters of the questions were simple, and in March only one quarter. The total compares two different sets of questions, so it mostly measures how the questions changed. This is known as *Simpson's paradox*.

**2. A normal month.** Weight each kind by its normal share.

- Old: $0.6\times90+0.4\times50=74$.
- New: $0.6\times94+0.4\times57=79.2$.

The gain is 5.2 points. For the standard error, add up the four variances, each multiplied by the square of its weight:

- Simple questions: $0.6^2\times(0.9\times0.1\div300+0.94\times0.06\div100)=0.00031$.
- Difficult questions: $0.4^2\times(0.5\times0.5\div100+0.57\times0.43\div300)=0.00053$.

The square root of the sum is 0.029, or 2.9 points. The gain is 1.8 standard errors.

**3. The next 200 answers.** Almost half of the variance comes from one cell of the table: the old version on 100 difficult questions. Spend most of the money there, and give both versions the same new questions. Today, keep the new version. The evidence leans its way, and nothing supports switching back. The weighting assumes that the "difficult" questions of March were as difficult as those of January, so read a sample of both.

**The common slip.** Comparing totals from two periods without asking whether the questions were the same.
:::
::::

## 10. Summary, and what to do on Monday | 4 min

We began with a puzzle: the same four words made Maya's assistant look 15 points better one evening and 5 points worse the next morning. Behind it was a practical question: how many of her customers are told a wrong price? Here is what we found.

- An AI assistant is stochastic: it draws each answer by chance, so its score moves from run to run even when nothing has changed.
- On 40 questions, a gain typically moves by about 11 points through chance alone. A longer test moves less.
- A shuffle test tells you how often chance would make a gap as large as yours. For Maya's evening the answer was about one time in four.
- An error bar shows the range of true gains that fit your data. If it includes zero, the change may do nothing.

**So which result should Maya believe?** Neither of them alone. Her ten comparisons together show no sign that the four words help, so she takes them out. She keeps "Work through the problem step by step", which has earned its place: of every 40 customers with a hard sum, about 6 fewer are told a wrong price. The error bar says that it could be as few as 3 or as many as 8.

::: storyonly
You made some decisions of your own along the way. Here they are, beside what an experienced analyst would probably do.
:::

::: story
1. **After the first two results.** Run the same comparison again before anything else. It costs little, and it shows that the score moves by itself.
2. **When your brother asks.** Repeat both tests many times and count every result. Then you can see how far chance alone moves the score.
3. **When Tom brings good news.** Ask how it was tested, and what else was tried. The answers often tell you more than the result does.
4. **When the p-value is 0.26.** One evening gives no reason to believe in the words, and it does not prove that they fail. Look at all the evidence before you decide.
5. **When there is a new idea.** Decide on the number of runs first, spend them all on that idea, and count every one.
6. **When one idea works.** Use the version that you tested, and test it again when anything changes.
:::

::: key Use it on Monday
The next time somebody shows you that a change made an AI system better:

1. Ask how many questions it was tested on, and work out the standard error of the gain with (1.1) and then (1.2).
2. Ask for the same test to be run several more times, and look at the average. A gain made by chance tends to fade, and a real one tends to stay.
3. Ask for an error bar, and check whether it includes zero.
4. Ask how many other changes were tried first, and whether both versions were given the same questions and the same marking.
:::

::: mycase end
:::

::: widget card
:::

**Keep the tools.** The shuffle test and the error bar come together in one function, `compare`, the first in the book's free companion package. The [chapter notebook](https://colab.research.google.com/github/M2LabOrg/is-it-really-better/blob/main/chapters/01-take-a-deep-breath/chapter.ipynb) shows how to use it, and includes an optional cell for testing a real assistant with your own key. R readers have [their own notebook](https://colab.research.google.com/github/M2LabOrg/is-it-really-better/blob/main/chapters/01-take-a-deep-breath/chapter-r.ipynb).

Finally, check yourself against the learning outcomes.

::: widget quiz
:::

**Next time.** Why does an assistant sometimes pick a wrong number, when the right one is much more likely? In Chapter 2 you will build a tiny text generator of your own, and watch from the inside how chance picks each word.

::::: stop monday What to do on Monday
- Ask how many questions a claim was tested on, and how many times.
- Look for the error bar, and check whether it includes zero.
- Ask what else was tried before this one.

**In the shop.** The bunting is up, there are flowers on the counter, and the assistant gives the right price. You have reached the end of Chapter 1.
:::::

::::: endings How does your story end?
You have made your choices, and the shop has lived with them. One ending is waiting for you.

:::: ending 91 monday=again
# One year later
A customer puts a printed message on the counter. "Your assistant told me £204," she says, "and the label says £204. I don't get that everywhere."

It has not all been perfect. However you came to choose "step by step", you have tested it every month since. The assistant still gets some hard sums wrong, so you check the large orders yourself. But when another shop owner asks how you know that your instructions work, you open the notebook and show them.

! Customers :: Of every 40 with a hard sum, about 6 fewer are told a wrong price than when you began.
! Money :: You lose fewer sales, and you know where to look when something goes wrong.
! What you know :: What works, by how much, and since when. You can show the evidence to anybody.
::::

:::: ending 93 plan=many monday=done | monday=all
# One year later
A cycling club wants six bicycles at £204 each. Your assistant tells them £1,024. The right total is £1,224.

They have the message in writing, so you keep the promise and lose £200. That evening you read through your assistant's instructions. They are there because they once looked good, and you cannot say which of them help, or whether any of them do harm.

You open a new page in the notebook, and write "40 sums" at the top.

! Customers :: You cannot say whether they are told fewer wrong prices than on the day you began.
! Money :: One wrong total cost you £200. You don't know how many other sales you have lost.
! What you know :: You have some good stories, and very little evidence.
::::

:::: ending 92 else
# One year later
The shop is doing well enough. Your assistant seems to make fewer mistakes than it did, and nobody has complained this week.

Then your brother asks, "Is it still better?" You have an instruction that helped when you last tested it. But that was a year ago. The assistant behind it has changed since then, and you never looked again.

"I think so," you say. A year ago you would have been happy with that answer.

! Customers :: Some of them are probably better served than a year ago. You cannot say how many.
! Money :: You may be losing sales that you do not hear about.
! What you know :: Something looked good once. You are not sure that it still does.
::::
:::::

<!-- play -->

## 11. Your turn: write the verdict (optional) | +8 min

This last part is for readers who enjoy writing code. It is outside the time budget.

**The goal.** Maya would like a function that gives her a plain verdict. Complete `verdict` so that it returns `"more than chance usually makes"` when the new version has a positive gain **and** its p-value is below 0.05, and `"could be chance"` otherwise. It uses `score` and `shuffle_test` from Cell 3.

**How to test it.** Press play to run your version, then press the tick. The tick tries four cases, and tells you in words about the first one that is still wrong.

::: cell 5 Challenge: a plain verdict
```python
evening_old = [1] * 21 + [0] * 19
evening_new = [1] * 27 + [0] * 13

def verdict(new, old):
    gain = ...   # the score of new minus the score of old
    p = ...      # the p-value from shuffle_test
    # your rule goes here
    return "could be chance"

print(verdict(evening_new, evening_old))
```
```r
evening_old <- rep(c(1, 0), c(21, 19))
evening_new <- rep(c(1, 0), c(27, 13))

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
evening_old = [1] * 21 + [0] * 19
evening_new = [1] * 27 + [0] * 13

def verdict(new, old):
    gain = score(new) - score(old)
    p = shuffle_test(new, old)
    if gain > 0 and p < 0.05:
        return "more than chance usually makes"
    return "could be chance"

print(verdict(evening_new, evening_old))
```

```text
could be chance
```

In R:

```r
evening_old <- rep(c(1, 0), c(21, 19))
evening_new <- rep(c(1, 0), c(27, 13))

verdict <- function(new, old) {
  gain <- score(new) - score(old)
  p <- shuffle_test(new, old)
  if (gain > 0 && p < 0.05) "more than chance usually makes" else "could be chance"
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
