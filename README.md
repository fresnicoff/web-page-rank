# 🌐 CS50AI Project 2: PageRank

An Artificial Intelligence project that computes web page relevance scores using Google's original **PageRank algorithm**. Built as part of [CS50's Introduction to Artificial Intelligence with Python](https://cs50.harvard.edu/ai/).


## 📌 Overview

This project implements two distinct approaches to rank web pages based on their link topology:

1. **Sampling (Random Surfer Model):** Simulates a user navigating web pages by randomly clicking links or jumping to new pages according to a Markov Chain probability distribution.
2. **Iterative Algorithm:** Recursively updates PageRank values using exact linear algebra equations until values converge within a tight tolerance ($\epsilon < 0.001$).


## 📁 Project Structure

```text
📦 web-page-rank
┣ 📂 corpus0/          # HTML sample corpus (4 web pages)
┣ 📂 corpus1/          # HTML sample corpus (7 web pages)
┣ 📂 corpus2/          # HTML sample corpus (8 web pages)
┣ 📜 pagerank.py       # Core PageRank algorithms & web crawler
┣ 📜 LICENSE
┗ 📜 README.md         # Project documentation
```


## 🧠 AI & Algorithmic Concepts

PageRank measures the importance of web pages by treating links as votes. A page has a higher rank if many high-ranking pages link to it.

### 1. The Damping Factor ($d$)
Both models incorporate a **damping factor** (set to $d = 0.85$), representing the probability that a surfer clicks a link on the current page, versus $1 - d = 0.15$, the probability that they choose a completely random page from the corpus.

### 2. Random Surfer Model (`sample_pagerank`)
* Generates $N = 10{,}000$ samples through a Markov Chain random walk.
* Uses **`transition_model(corpus, page, damping_factor)`** to generate probability distributions for the next step.
* Approximates page ranks by counting the frequency of visits to each page across all samples.

### 3. Iterative Algorithm (`iterate_pagerank`)
Computes exact PageRank values by applying the recursive PageRank formula until no page score changes by more than $0.001$:

$$PR(p) = \frac{1 - d}{N} + d \sum_{i \in \text{Incoming}(p)} \frac{PR(i)}{\text{NumLinks}(i)}$$

* $N$: Total number of pages in the corpus.
* $\text{Incoming}(p)$: Set of pages $i$ that link to page $p$.
* If a page has no outbound links, it is treated as linking to every page in the corpus (including itself).


## 🚀 Getting Started

### Prerequisites
* **Python 3.10+**

### Installation

1. Clone the repository:
```bash
git clone https://github.com/fresnicoff/web-page-rank.git
cd web-page-rank
```

2. (Optional) Create and activate a virtual environment:
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 🎮 Usage

Run `pagerank.py` passing the target corpus directory as a command-line argument:
```bash
python pagerank.py corpus0
```

### Example Output

```text
PageRank Results from Sampling (n = 10000)
  1.html: 0.2213
  2.html: 0.4303
  3.html: 0.2192
  4.html: 0.1292
PageRank Results from Iteration
  1.html: 0.2185
  2.html: 0.4267
  3.html: 0.2185
  4.html: 0.1304
```