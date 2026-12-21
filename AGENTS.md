# Working in Ontok

## Purpose

Ontok is a language for organizational knowledge and work. The
[North Star](docs/product/north-star.md) states the question it exists to
answer. Judge every change by whether it brings the language closer to
answering that question.

## Authority

The specification in [`rfc/`](rfc/) is the only place meaning is defined.
Everything else in this repository is derived from it and must agree with it.
When two artifacts disagree, the specification is right and the other is a
defect. Change meaning in the specification first, then carry it outward.

State each fact once, in the place that owns it. Link to it from everywhere
else.

## What belongs here

The language and the evidence that it holds: definitions, their
representations, and conformance cases with independently stated results.
Applications, language bindings, runtimes and tooling depend on Ontok and live
outside it. Ontok never depends on them.

## The standard for a change

- **Distinguish.** Name the two meanings the change keeps apart, and show that
  the language cannot already keep them apart.
- **Reduce.** Prefer the change that leaves the language with fewer parts and
  more reach.
- **Prove.** Every requirement has a case that conforms and a case that is
  rejected for the stated reason. A claim nobody has run is not yet true.
- **Finish.** Work is done when the specification, its representations and its
  evidence agree and no known defect remains. Done has no exceptions.

## How to work

Establish what is true by running the artifacts. Decide and commit. Report what
you verified and what you changed, and when the work is not done, say so and
state exactly what remains.
