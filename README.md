<p align="center"><img src="assets/cover.png" alt="Cover of Is It Really Better?" width="360"></p>

<p align="center">
  <a href="https://www.m2lab.io/books/is-it-really-better"><img alt="Read online at m2lab.io/books" src="https://img.shields.io/badge/read%20online-m2lab.io%2Fbooks-0e1b2c?style=flat-square"></a>
  <a href="https://www.m2lab.io/books/is-it-really-better"><img alt="Early access: 1 of 12 chapters" src="https://img.shields.io/badge/early%20access-1%20of%2012%20chapters-e0a640?style=flat-square"></a>
  <a href="https://www.m2lab.io/books/is-it-really-better#notify"><img alt="Get new chapters by email" src="https://img.shields.io/badge/new%20chapters-by%20email-e0a640?style=flat-square"></a>
  <br>
  <img alt="Runs in your browser and on free Colab" src="https://img.shields.io/badge/runs%20in-browser%20%7C%20free%20Colab-2ea44f?style=flat-square">
  <img alt="Made with Python" src="https://img.shields.io/badge/made%20with-Python-3776AB?style=flat-square&logo=python&logoColor=white">
  <a href="LICENSE-text"><img alt="Text licence: CC BY 4.0" src="https://img.shields.io/badge/text-CC%20BY%204.0-lightgrey?style=flat-square"></a>
  <a href="LICENSE"><img alt="Code licence: MIT" src="https://img.shields.io/badge/code-MIT-blue?style=flat-square"></a>
  <a href="https://doi.org/10.5281/zenodo.25653839"><img alt="DOI 10.5281/zenodo.25653839" src="https://zenodo.org/badge/DOI/10.5281/zenodo.25653839.svg"></a>
  <a href="https://github.com/M2LabOrg/is-it-really-better/stargazers"><img alt="GitHub stars" src="https://img.shields.io/github/stars/M2LabOrg/is-it-really-better?style=flat-square"></a>
</p>

# Is It Really Better?
### Honest statistics for evaluating LLMs and AI agents

**Michel d. S. Mesquita, PhD & CStat** · [M2Lab](https://www.m2lab.io) · Free early-access book, one new chapter a month · Read it at **[m2lab.io/books](https://www.m2lab.io/books)**

Most decisions about AI are made on single demos and first impressions: a new prompt looks better, a new model tops a leaderboard, an update feels worse. This book teaches how LLMs and AI agents really work by building and testing them on things people care about at work and at home, and gives you the skills to know, with evidence, when something is really better.

Every chapter answers a question you might actually have, teaches part of how LLMs or agents work, surprises you with a result you can rerun yourself, and leaves you with a checklist and a new function in the companion package [`isitbetter`](package/). Statistics, including design of experiments, is learned along the way, when the project needs it. Bayesian statistics is introduced in Chapter 3, and from then on you see both the frequentist and the Bayesian view of the evidence.

The book is for anyone curious about whether AI really works. On the website, each chapter is a story in short stops: make the choices yourself, or read everything in order. [How this book works](https://www.m2lab.io/books/is-it-really-better/how-this-book-works) shows you in about three minutes.

## Contents

**Part A. How an LLM answers**

1. [Does "take a deep breath" make AI smarter?](https://www.m2lab.io/books/is-it-really-better/01-take-a-deep-breath/) · notebooks: [Python](chapters/01-take-a-deep-breath/chapter.ipynb), [R](chapters/01-take-a-deep-breath/chapter-r.ipynb) · <a href="https://colab.research.google.com/github/M2LabOrg/is-it-really-better/blob/main/chapters/01-take-a-deep-breath/chapter.ipynb"><img alt="Open chapter 1 in Colab" src="https://colab.research.google.com/assets/colab-badge.svg" align="center"></a>
2. Why did it answer differently this time? *(coming soon)*
3. Which chatbot should I trust with my money questions? *(coming soon)*
4. Can you tell when AI is making it up? *(coming soon)*

**Part B. Building an assistant**

5. An agent in 40 lines: a weekend-trip planner *(coming soon)*
6. Can AI answer from my own documents? *(coming soon)*
7. Is the cheaper model good enough? *(coming soon)*

**Part C. AI that decides about people**

8. Did a human or an AI write this? *(coming soon)*
9. Would the AI shortlist your CV? *(coming soon)*
10. Can AI check AI's work? *(coming soon)*

**Part D. Trusting AI out in the world**

11. The leaderboard says it is the best. Is it? *(coming soon)*
12. It got worse after the update. Did it? *(coming soon)*

**Appendices** (they grow with each chapter): A. The statistical toolkit · B. How LLMs and agents work · C. Running the code · D. The `isitbetter` package

## Running the code (free)

1. **In the page**: every chapter on [m2lab.io/books](https://www.m2lab.io/books) has live code cells, in Python or R, that run in your browser. Nothing to install.
2. **In Google Colab**: each chapter has an *Open in Colab* button. It runs on Colab's free CPU under your own Google account.
3. **On your own machine**: `pip install -r requirements.txt` and `pip install ./package`, then open `chapters/NN-slug/chapter.ipynb` in Jupyter or VS Code. Each chapter folder also has `check.py`, which reruns every number in the chapter.

No paid API is needed on the main path: chapters use recorded runs (labelled with model and date) or simulated data (labelled as simulated). Optional cells let you rerun experiments live with your own API key or a local model.

## Feedback

Use the *Comment* link next to any section on the website, or [open an issue](https://github.com/M2LabOrg/is-it-really-better/issues). Want to know when the next chapter is out? Sign up on [m2lab.io/books](https://www.m2lab.io/books).

## How to cite

Mesquita, M. d. S. (2026). *Is It Really Better? Honest statistics for evaluating LLMs and AI agents* (early access). M2Lab. https://doi.org/10.5281/zenodo.25653839 (this DOI always points to the latest version).

## Licence

M2Lab is my independent, personal initiative, done in my own time. It is not affiliated with, endorsed by or speaking for any employer.

Text and figures: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) (see `LICENSE-text`). Code: MIT (see `LICENSE`). © 2026 Michel d. S. Mesquita, M2Lab.
