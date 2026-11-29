# AGENTS.md

## What is Ontok?

Ontok exists so that an organization's work has one stated meaning, and the work is done from it.

It is a core ontology for an organization, published as an OWL 2 ontology with SHACL shapes. An organization extends it with classes for its own work and data, so that both are described in one ontology that people, software, and agents interpret the same way.

`rfc/ontok.md` is normative. A change is made there first, then in `ontology/ontok.ttl` and `ontology/ontok.shapes.ttl`, then in the examples. `uv run ontology/check.py` must pass.
