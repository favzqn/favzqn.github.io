---
title: "Axiomara"
kind: 'Interactive math tool'
description: "Interactive Discrete Mathematics Simulator with D3.js visualizations and KaTeX math"
image: "axiomara.png"
tech: ["TypeScript", "React", "D3.js", "KaTeX", "Tailwind CSS", "Zustand"]
live: "https://favzqn.github.io/axiomara"
github: "https://github.com/favzqn/axiomara"
featured: false
priority: 24
role: 'Side project'
metrics:
  - { value: '11', label: 'interactive math modules' }
  - { value: '201', label: 'automated tests' }
  - { value: '0', label: 'backend servers' }
---

<video src="/projects/axiomara-brag.mp4" poster="/projects/axiomara-brag.jpg" controls muted playsinline preload="metadata" width="1920" height="1080"></video>

## The Problem

Discrete mathematics is abstract and hard to visualize. Students struggle with set theory, logic, and proofs because they can't see what's happening. Textbooks show static diagrams. Nothing is interactive.

## What I Built

A virtual math laboratory where abstract concepts become interactive experiences. Users manipulate sets, build logic expressions, and see the results in real-time.

**11 modules:**
- **Set Theory**: Union, intersection, difference, complement, power set, Cartesian product with interactive Venn diagrams
- **Logic**: Propositions, operators, truth tables with step-by-step evaluation and expression trees
- **Boolean Algebra**: Simplification, De Morgan's laws, Karnaugh maps, logic circuits
- **Combinatorics**: Permutations, combinations, stars and bars, animated Pascal's triangle
- **Relations**: Matrix representation, digraphs, reflexive/symmetric/transitive checks
- **Functions**: Mapping diagrams, injective/surjective/bijective detection, composition
- **Induction**: Step-by-step proof viewer with domino-chain animation
- **Pigeonhole**: Basic and generalized principle with problem generator
- **Inclusion-Exclusion**: Two- and three-set formulas, derangement calculator
- **Recurrences**: Characteristic equations, Fibonacci, Tower of Hanoi solver
- **Graph Algorithms**: Dijkstra, Prim, Kruskal, BFS, DFS with step-by-step visualizers

```mermaid
mindmap
  root((Discrete math lab))
    Set theory
      Union and intersection
      Venn diagrams
      Power set and Cartesian product
    Logic
      Truth tables step by step
      Expression trees
    Boolean algebra
      De Morgan laws
      Karnaugh maps
    Combinatorics
      Pascal triangle
      Stars and bars
    Relations
      Matrix and digraphs
      Property checks
    Functions
      Mapping diagrams
      Bijective detection
    Proofs
      Induction with domino animation
      Pigeonhole problems
    Counting
      Inclusion-exclusion
      Derangements
    Sequences
      Recurrence solver
      Tower of Hanoi
    Graphs
      Dijkstra and Prim
      BFS and DFS
```

## Technical Decisions

![Set theory module with interactive Venn diagram](/projects/axiomara-sets.png)

![Logic module with truth table evaluation](/projects/axiomara-logic.png)

![Graph algorithms module](/projects/axiomara-graph.png)



- **D3.js**: Interactive visualizations that update in real-time
- **KaTeX**: Fast math rendering for notation
- **TypeScript**: Type safety for complex mathematical operations
- **No backend**: Everything runs in the browser
- **Test suite**: 132 Vitest unit tests plus 69 Playwright E2E runs in CI

## Result

Live at favzqn.github.io/axiomara. Used by students to <mark>explore discrete math concepts interactively</mark>.

**Shows:** D3.js visualizations, KaTeX rendering, interactive education UI, zero-backend TypeScript
