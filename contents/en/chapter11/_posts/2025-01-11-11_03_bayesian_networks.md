---
layout: post
title: "Lesson 11.3: Bayesian Networks & Belief Propagation"
chapter: '11'
order: 3
owner: Nguyen Le Linh
lang: en
categories:
- chapter11
lesson_type: required
---

A medical diagnosis system with 50 binary variables would require $$2^{50} \approx 10^{15}$$ entries in a raw joint probability table. **Bayesian Networks** tame this combinatorial explosion by encoding **conditional independence** in a **Directed Acyclic Graph (DAG)**, factoring the joint distribution into compact Conditional Probability Tables (CPTs).

---

## Learning Objectives

- Factor a Bayesian Network's joint distribution over parent sets $$\operatorname{Pa}(X_i)$$.
- Distinguish **Chain**, **Fork**, and **Collider** structures and explain **Explaining Away**.
- Perform exact inference on the classic *Cloudy–Sprinkler–Rain–Wet Grass* network.

## Key Ideas: Factorization & Explaining Away

- **Chain rule for DAGs:** $$P(X_1, \dots, X_n) = \prod_{i=1}^n P(X_i \mid \operatorname{Pa}(X_i))$$.
- **Explaining away:** In the collider $$S \to W \leftarrow R$$, observing Wet Grass ($$W=1$$) makes Sprinkler and Rain dependent; subsequently learning it rained ($$R=1$$) sharply drops $$P(S=1 \mid W=1, R=1)$$ from $$43.0\%$$ down to $$19.4\%$$!

![Classic Bayesian Network DAG]({{ site.baseurl }}/img/chapter_img/chapter11/bayesian_network_dag.png)

*Figure 11.3. Four-node Sprinkler Bayesian Network illustrating DAG factorization and explaining away.*

### Interactive Lab: Toggle Evidence & Watch Explaining Away

<div style="margin:1.5rem 0;">
<iframe src="{{ site.baseurl }}/public/interactive/bayesian_network_lab.html" style="width:100%;height:560px;border:1px solid #ddd;border-radius:10px;background:#fff;" loading="lazy" title="Bayesian Network Interactive Lab"></iframe>
</div>

---

## Exercises

1. **Parameter savings:** How many independent parameters does a 10-node binary chain $$X_1 \to \dots \to X_{10}$$ require versus a full joint table ($$2^{10}-1$$)?
2. **d-separation:** In Figure 11.3, are $$S$$ and $$R$$ conditionally independent given $$C$$? What about given both $$C$$ and $$W$$?
3. **Exact inference:** Write a short Python function to compute $$P(R=1 \mid W=1, S=1)$$ and compare it with $$P(R=1 \mid W=1)$$.
