# To do

## Formal publishing

In this order. Each step depends on the one before it.

- [ ] Add version 0.1.0 to the ontology header, and the draft status line to the RFC and README.
- [ ] Create the release snapshot under `ontology/releases/0.1.0/` and tag `v0.1.0`.
- [ ] Enable GitHub Pages and confirm each file is served with the correct content type.
- [ ] Send the w3id.org registration. The files and the request text are in `registry/w3id/`.
- [ ] Confirm every Ontok address resolves as `registry/w3id/README.md` documents.

## Python binding

- [ ] Write `bindings/python/generate.py` and its tests, from the translation rules.
- [ ] Generate the package from `ontology/ontok.ttl` and `ontology/ontok.shapes.ttl`.
- [ ] Show the binding agrees with the shapes on every example in `ontology/examples/`.
