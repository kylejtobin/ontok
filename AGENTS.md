# Contributing to Ontok

This branch defines Entity, Value, Occurrence, Kind, Relationship, Position and Proposition. Keep the foundation independent of any application or execution framework.

## Authority

Start with [the specification](rfc/primitives.md). Identify the two meanings that a proposed change must distinguish. Express the distinction through the existing forms, then give it a conformance case with an independently stated result. Carry the change into the [vocabulary](ontology/primitives.ttl), [shapes](ontology/primitives.shapes.ttl) and [introduction](README.md).

Keep the seven files. Conformance graphs, expected results and the matching query belong in the RFC. Keep temporary experiments, implementation packages and publication machinery outside the tracked tree.

## Run the conformance cases

Run the following command from the repository root with `uv`. It reads the RFC's TriG dataset and SPARQL query directly. Any processor that meets the specification can use the same data. No test may rely on declarations from another case unless it explicitly includes the shared input.

```sh
uv run --no-project --isolated --with rdflib==7.6.0 --with pyshacl==0.40.2 python - <<'PY'
from pathlib import Path
from rdflib import Dataset, Graph, Namespace, OWL, RDF, SKOS
from rdflib.namespace import SH
from pyshacl import validate

text = Path("rfc/primitives.md").read_text(encoding="utf-8")
vocab = Graph().parse("ontology/primitives.ttl")
shapes = Graph().parse("ontology/primitives.shapes.ttl")
classes = set(vocab.subjects(RDF.type, OWL.Class))
assert len(classes) == 7 and classes == set(shapes.objects(None, SH.targetClass))
for term in classes:
    name = str(term).split("#")[-1]
    assert f"| {name} | {vocab.value(term, SKOS.definition)} |" in text, name
assert validate(vocab, shacl_graph=shapes, meta_shacl=True)[0]

def block(language):
    return text.split("```" + language + "\n")[1].split("```")[0]

data = Dataset().parse(data=block("trig"), format="trig")
t = Namespace("https://example.org/test/")
m = data.default_graph
cases = set(m.subjects(t.input))
assert cases and set(shapes.objects(None, SH.sparql)) <= set(m.objects(None, t.reject))
assert cases == set(m.subjects(t.conforms)) | set(m.subjects(t.reject))
for case in sorted(cases):
    inputs = Graph() + vocab
    for name in m.objects(case, t.input):
        assert len(data.graph(name)), name
        inputs += data.graph(name)
    ok, report, message = validate(inputs, shacl_graph=shapes)
    expected = m.value(case, t.reject, any=False)
    assert (expected is None) == bool(m.value(case, t.conforms, any=False)), case
    assert ok == (expected is None), (case, message)
    if not ok:
        reasons = set(report.objects(None, SH.sourceConstraint))
        reasons.update(report.objects(None, SH.sourceConstraintComponent))
        assert expected in reasons, (case, message)
    if m.value(case, t.answers):
        rows = {(m.value(r, t.proposition), m.value(r, t.approver)) for r in m.objects(case, t.row)}
        assert set(inputs.query(block("sparql"))) == rows, case
print(f"{len(cases)} cases passed")
PY
```

Check the expected results independently when changing identity rules. In particular, two producers using the same referents must derive the same address, and asking a narrower question must never change it.
