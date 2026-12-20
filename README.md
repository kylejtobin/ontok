# Ontok

Ontok is a shared language for describing what an organization knows and the work it does. This draft specifies its foundation.

**A proposition has an address of its own.** Several parties can refer to the same content while disagreeing about it. The content survives a change in who refers to it, why they refer to it or what they believe.

## Seven primitives

| Form | Distinction |
| --- | --- |
| Entity | What remains the same individual as its characteristics change? |
| Value | What content, interpreted according to which kind? |
| Occurrence | Which particular happening are we referring to? |
| Kind | What do instances of this classification share? |
| Relationship | What kind of proposition connects these participants? |
| Position | What part does each participant play in that connection? |
| Proposition | What complete content can be considered true or false? |

## One relationship, several uses

An approval connects an approver and a request. A report can require an approval as its subject. A payment cannot fill that position simply because it also involves the same person and request.

The question “Who approved R7?” fixes the request and leaves the approver open. The following extract uses the prefixes and declarations in the [conformance graphs](rfc/primitives.md#6-conformance-graphs).

```turtle
x:Approval a o:Relationship ; rdfs:subClassOf o:Proposition ;
    o:position x:approver, x:request .
x:approver a o:Position ; o:accepts x:Person .
x:request a o:Position ; o:accepts x:Request .

x:ForR7 a o:Relationship ; rdfs:subClassOf x:Approval ;
    x:request x:R7 .
```

Every complete approval involving R7 matches, including those described before the question existed. The defining relationship and its named occupants determine each answer's address. The question leaves that address unchanged.

The graph distinguishes matching content from evidence that an approval took place. Establishing truth and governing work fall outside this draft.

[Graph closure](rfc/primitives.md#41-graph-closure) applies to the entire exchange. Every domain classification names a declared Kind, and every domain connection uses a declared Position. A bare edge from a person to a request would lose the approval's identity.

## Read and verify

- [The specification](rfc/primitives.md) defines composition, narrowing and canonical interchange addresses.
- [The OWL vocabulary](ontology/primitives.ttl) declares the seven classes and four structural predicates.
- [The SHACL shapes](ontology/primitives.shapes.ttl) validate declarations and content with SHACL Core and SHACL-SPARQL.
- [Run the conformance cases](AGENTS.md#run-the-conformance-cases) to check the embedded graphs and exact query answers.

[Apache License 2.0](LICENSE) · [Notice](NOTICE)
