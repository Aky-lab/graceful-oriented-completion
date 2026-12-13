# Graceful completion of trees by a sublinear number of leaves

[Manuscript](paper.pdf) · [LaTeX](paper.tex) · [Changelog](CHANGELOG.md)

**Public preprint v1.2.** Akram Younso, project director and contact person. [Contact](mailto:AkramYounso@protonmail.com).

For each sufficiently large order the theorem gives one sublinear leaf budget for all trees of that order. Both endpoints of any specified oriented edge can receive the extreme labels in the prescribed order. At a fixed final order, any chosen connected subtree of the required size containing that edge can be retained while the other vertices are reattached as leaves.

The exact-budget theorem also allows a forbidden set of hosts of size up to r⁶/(10000 n⁵) away from the endpoints for every budget r between a sublinear threshold and a small linear bound. The proof chooses the parents of the added leaves. It supplies no explicit rate and does not settle the graceful tree conjecture. AI agents developed the argument and tests. The manuscript has no formal proof or independent peer review.

## Replay

Run from the repository root with Python 3.11 or later, standard library only. Keep assertions enabled.

~~~sh
python -B verify_range_relaxed.py
python -B verify_oriented_leaf.py
python -B verify_moves.py
python -B verify_margins.py
tectonic paper.tex
~~~

Tectonic may need network access for its TeX bundle on the first run. The typeset PDF is included. The finite computations are checks on the argument, not a proof of its asymptotic estimates.

* The first script checks 243,356 offset triples, 72 resource budgets and 118,098 Poisson event patterns.
* The second checks reflected blocks, sample margins, two length windows and 20,504 injections. Of 16,734 matching successes, 5,032 reuse a high position and 8,004 prescribe an internal edge. The test parameters deliberately enlarge the windows to make enumeration possible at small orders.
* The third checks 400,633 choices of labeled tree, retained connected subtree and destination parents through order six. It tests the leaf moves independently of gracefulness. The helper module supplies tree decoding, rooted shapes and a matching algorithm.

## Research support

We welcome access to frontier models and computing resources for formal verification, explicit bounds and further work on the graceful tree conjecture. Please contact Akram Younso above.


The manuscript and TeX source use [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
