# Contributing to Ontok

Ontok gives an organization a shared language for knowledge and work. This branch establishes only Entity, Value, Occurrence, Kind, Relationship, Position and Proposition.

## Authority

Change [the specification](rfc/primitives.md) first. Preserve its independence from any execution framework. Carry each change into the [OWL vocabulary](ontology/primitives.ttl) and [SHACL shapes](ontology/primitives.shapes.ttl). Keep the [introduction](README.md) consistent with the scope of this draft.

Keep the seven files in this branch. Run experiments outside the tracked tree. Leave implementation code, scenarios, tooling preferences and publication machinery outside the foundation.

## Review standard

Identify the two meanings that a proposed change must distinguish. Test whether the existing primitives can already express that distinction. A useful application of a primitive does not by itself justify another primitive.

Before submitting a change, parse both Turtle files, compare the seven class definitions to the specification and validate the vocabulary together with temporary domain data. Use SHACL Core and SHACL-SPARQL without additional inference.

Verify that position order is immaterial, changing an occupant changes the proposition, and one referent can fill several positions. Test nested propositions, independent occurrences, shared values, and rejected missing, foreign, multiply filled or mistyped positions. Keep claims about truth separate from structural validation.
