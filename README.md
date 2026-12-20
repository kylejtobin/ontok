# Ontok

Ontok is a shared language for describing what an organization knows and the work it does. This draft specifies its foundation.

The central idea is that **a proposition has an address of its own**. Several parties can refer to the same content while disagreeing about it. The content survives a change in who refers to it, why they refer to it or what they believe.

## Seven primitives

| Form | Distinction |
| --- | --- |
| Entity | What retains its identity as its characteristics change? |
| Value | When do two descriptions express the same content of the same kind? |
| Occurrence | Which particular happening are we referring to? |
| Kind | What do instances of this classification share? |
| Relationship | What connection are we describing? |
| Position | What part does each participant play in that connection? |
| Proposition | What complete content can be considered true or false? |

A relationship declares its positions. A proposition fills them. Each position connects the proposition directly to its occupant, which can itself be a proposition. This produces a traversable graph while preserving the meaning of each participant's contribution.

## Read the foundation

- [The seven primitives](rfc/primitives.md) defines the meanings, identity conditions and rules for composition.
- [OWL vocabulary](ontology/primitives.ttl) publishes those definitions in RDF.
- [SHACL shapes](ontology/primitives.shapes.ttl) check the structure of declarations and propositions.

For RDF validation, combine the vocabulary, domain declarations and data in one graph. Supply the shapes separately to a processor supporting SHACL Core and SHACL-SPARQL. No inference step is required.

The broader organizational vocabulary remains outside this draft. A conforming graph can identify a proposition without deciding its truth or prescribing how anyone should act on it.

[Apache License 2.0](LICENSE) · [Notice](NOTICE)
