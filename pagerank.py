import os
import random
import re
import sys

DAMPING = 0.85
SAMPLES = 10000


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python pagerank.py corpus")
    corpus = crawl(sys.argv[1])
    ranks = sample_pagerank(corpus, DAMPING, SAMPLES)
    print(f"PageRank Results from Sampling (n = {SAMPLES})")
    for page in sorted(ranks):
        print(f"  {page}: {ranks[page]:.4f}")
    ranks = iterate_pagerank(corpus, DAMPING)
    print(f"PageRank Results from Iteration")
    for page in sorted(ranks):
        print(f"  {page}: {ranks[page]:.4f}")


def crawl(directory):
    """
    Parse a directory of HTML pages and check for links to other pages.
    Return a dictionary where each key is a page, and values are
    a list of all other pages in the corpus that are linked to by the page.
    """
    pages = dict()

    # Extract all links from HTML files
    for filename in os.listdir(directory):
        if not filename.endswith(".html"):
            continue
        with open(os.path.join(directory, filename)) as f:
            contents = f.read()
            links = re.findall(r"<a\s+(?:[^>]*?)href=\"([^\"]*)\"", contents)
            pages[filename] = set(links) - {filename}

    # Only include links to other pages in the corpus
    for filename in pages:
        pages[filename] = set(
            link for link in pages[filename]
            if link in pages
        )

    return pages


def transition_model(corpus, page, damping_factor):
    """
    Return a probability distribution over which page to visit next,
    given a current page.

    With probability `damping_factor`, choose a link at random
    linked to by `page`. With probability `1 - damping_factor`, choose
    a link at random chosen from all pages in the corpus.
    """
    res = dict()
    cant_pages = len(corpus)
    cant_links_page = len(corpus[page])

    for actual in corpus:
        if (cant_links_page == 0):
            res[actual] = 1/cant_pages
        else:
            res[actual] = (1-damping_factor)/cant_pages
    for link in corpus[page]:
        res[link] += damping_factor/cant_links_page
    return res


def sample_pagerank(corpus, damping_factor, n):
    """
    Return PageRank values for each page by sampling `n` pages
    according to transition model, starting with a page at random.

    Return a dictionary where keys are page names, and values are
    their estimated PageRank value (a value between 0 and 1). All
    PageRank values should sum to 1.
    """
    visits = dict()
    for page in corpus:
        visits[page] = 0

    page = random.choice(list(corpus.keys()))
    visits[page] = 1
    i = 1
    while (i < n):
        next_page_probabilities = transition_model(corpus, page, damping_factor)
        page = random.choices(
            population=list(next_page_probabilities.keys()),
            weights=list(next_page_probabilities.values()),
            k=1
        )[0]
        visits[page] += 1
        i += 1

    res = dict()
    for page in visits:
        res[page] = visits[page]/n
    return res


def iterate_pagerank(corpus, damping_factor):
    """
    Return PageRank values for each page by iteratively updating
    PageRank values until convergence.

    Return a dictionary where keys are page names, and values are
    their estimated PageRank value (a value between 0 and 1). All
    PageRank values should sum to 1.
    """
    ranks = dict()
    for page in corpus:
        ranks[page] = 1/len(corpus)

    stabilized = False
    while (not stabilized):
        stabilized = True
        for page in ranks:
            new_rank = calculate_rank(corpus, damping_factor, ranks, page)
            if (abs(new_rank-ranks[page]) > 0.001):
                stabilized = False
            ranks[page] = new_rank
    return ranks


def calculate_rank(corpus, damping_factor, ranks, actual_page):
    cant_pages = len(corpus)
    links = dict()
    for page in corpus:
        if (len(corpus[page]) == 0):
            links[page] = cant_pages
        elif actual_page in corpus[page]:
            links[page] = len(corpus[page])
    new_rank = ((1-damping_factor)/cant_pages)
    for page in links:
        new_rank += damping_factor*ranks[page]/links[page]
    return new_rank


if __name__ == "__main__":
    main()