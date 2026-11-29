# /// script
# requires-python = ">=3.12"
# dependencies = ["rdflib>=7.1", "pyshacl>=0.30", "owlrl>=7.1"]
# ///
"""Check that the ontology, the shapes, and the examples agree.

Run from the repository root:

    uv run ontology/check.py        # summary
    uv run ontology/check.py -v     # also list what rejected each invalid example

The check fails if any of these is false:

1. Both Turtle files parse.
2. Every class and property has a label and a definition, and every
   individual has a label.
3. The shapes use only terms the ontology declares.
4. A reasoner finds no contradiction in the ontology.
5. Every example under examples/valid is accepted by the shapes, and every
   example under examples/invalid is rejected.
6. Every constraint in the shapes is broken by at least one invalid example.
7. Every class, property, and individual in the ontology is used by at least
   one valid example.
"""

import sys
from pathlib import Path

import owlrl
from pyshacl import validate
from rdflib import OWL, RDF, RDFS, SKOS, Graph, Namespace, URIRef
from rdflib.collection import Collection
from rdflib.term import Node

HERE = Path(__file__).parent
ONTOK = Namespace("https://w3id.org/ontok#")
SH = Namespace("http://www.w3.org/ns/shacl#")
OWLRL_ERROR = URIRef("http://www.daml.org/2002/03/agents/agent-ont#ErrorMessage")

# The constraint components a validation report can name, by the shape
# predicate that states them.
COMPONENTS = {
    SH["class"]: "Class",
    SH.nodeKind: "NodeKind",
    SH.minCount: "MinCount",
    SH.maxCount: "MaxCount",
    SH["in"]: "In",
    SH.hasValue: "HasValue",
    SH.node: "Node",
    SH["or"]: "Or",
    SH.xone: "Xone",
}


def local(term: Node) -> str:
    return str(term).removeprefix(str(ONTOK))


def path_name(shapes: Graph, shape: Node) -> str:
    path = shapes.value(shape, SH.path)
    if path is None:
        return "(the instance itself)"
    if isinstance(path, URIRef):
        return local(path)
    return "(a path)"


def reportable_constraints(shapes: Graph) -> dict[tuple[Node, str], str]:
    """Every constraint a report can attribute, with a readable description.

    A report names a targeted node shape or one of its property shapes. A
    constraint nested inside sh:or, sh:xone, or sh:node is reported at the
    constraint that contains it, so it is counted there.
    """
    found: dict[tuple[Node, str], str] = {}
    for owner in sorted(set(shapes.subjects(SH.targetClass, None))):
        for shape in [owner, *shapes.objects(owner, SH.property)]:
            for predicate, component in COMPONENTS.items():
                if (shape, predicate, None) in shapes:
                    where = path_name(shapes, shape)
                    found[(shape, component)] = f"{str(owner).split('#')[-1]}: {where}: {component}"
    return found


def check_examples(ontology: Graph, shapes: Graph, verbose: bool) -> tuple[list[str], set, Graph]:
    problems: list[str] = []
    fired: set[tuple[Node, str]] = set()
    valid_data = Graph()
    for kind in ("valid", "invalid"):
        files = sorted((HERE / "examples" / kind).glob("*.ttl"))
        if not files:
            problems.append(f"no {kind} examples found")
        for file in files:
            data = Graph().parse(file)
            conforms, report, _ = validate(data, shacl_graph=shapes, ont_graph=ontology, inference=None)
            if kind == "valid":
                valid_data += data
                if not conforms:
                    problems.append(f"valid example rejected: {file.name}")
                continue
            if conforms:
                problems.append(f"invalid example accepted: {file.name}")
                continue
            reasons = set()
            for result in report.subjects(RDF.type, SH.ValidationResult):
                shape = report.value(result, SH.sourceShape)
                component = str(report.value(result, SH.sourceConstraintComponent))
                component = component.split("#")[-1].removesuffix("ConstraintComponent")
                fired.add((shape, component))
                reasons.add(f"{path_name(shapes, shape)}: {component}")
            if verbose:
                print(f"  {file.stem:58} {sorted(reasons)}")
    return problems, fired, valid_data


def main() -> int:
    verbose = "-v" in sys.argv
    problems: list[str] = []

    # 1. Both files parse.
    ontology = Graph().parse(HERE / "ontok.ttl")
    shapes = Graph().parse(HERE / "ontok.shapes.ttl")

    classes = {s for s in ontology.subjects(RDF.type, OWL.Class) if isinstance(s, URIRef)}
    properties = set(ontology.subjects(RDF.type, OWL.ObjectProperty)) | set(
        ontology.subjects(RDF.type, RDF.Property)
    )
    values = set(ontology.subjects(RDF.type, OWL.NamedIndividual))
    declared = classes | properties | values

    # 2. Labels and definitions.
    for term in sorted(declared):
        if (term, RDFS.label, None) not in ontology:
            problems.append(f"no label: {local(term)}")
    for term in sorted(classes | properties):
        if (term, SKOS.definition, None) not in ontology:
            problems.append(f"no definition: {local(term)}")

    # 3. The shapes use only declared terms.
    used = {t for triple in shapes for t in triple if str(t).startswith(str(ONTOK))}
    for term in sorted(used - declared):
        problems.append(f"shapes use an undeclared term: {local(term)}")

    # 4. A reasoner finds no contradiction.
    closure = Graph()
    closure += ontology
    owlrl.DeductiveClosure(owlrl.OWLRL_Semantics).expand(closure)
    for error in closure.subjects(RDF.type, OWLRL_ERROR):
        problems.append(f"reasoner: {closure.value(error, URIRef(str(OWLRL_ERROR).replace('ErrorMessage', 'error')))}")

    # 5. The examples.
    example_problems, fired, valid_data = check_examples(ontology, shapes, verbose)
    problems += example_problems

    # 6. Every constraint is broken by some invalid example.
    constraints = reportable_constraints(shapes)
    for key in sorted(set(constraints) - fired, key=lambda k: constraints[k]):
        problems.append(f"no invalid example breaks: {constraints[key]}")

    # 7. Every term is used by some valid example. A class that is a disjoint
    # union is used through its subclasses, and Entity and State through an
    # organization's subclasses, so those are counted when any subclass is used.
    typed = set(valid_data.objects(None, RDF.type))
    for cls in set(typed):
        typed |= set(ontology.transitive_objects(cls, RDFS.subClassOf))
        typed |= set(valid_data.transitive_objects(cls, RDFS.subClassOf))
    value_sets = {s for s in classes if (s, OWL.equivalentClass, None) in ontology}
    for cls in sorted(classes - typed - value_sets):
        problems.append(f"no valid example uses the class: {local(cls)}")
    used_properties = set(valid_data.predicates())
    for prop in sorted(properties - used_properties):
        problems.append(f"no valid example uses the property: {local(prop)}")
    used_values = set(valid_data.objects())
    for value in sorted(values - used_values):
        problems.append(f"no valid example uses the individual: {local(value)}")

    valid_count = len(list((HERE / "examples" / "valid").glob("*.ttl")))
    invalid_count = len(list((HERE / "examples" / "invalid").glob("*.ttl")))
    print(f"ontology: {len(classes)} classes, {len(properties)} properties, {len(values)} individuals")
    print(f"examples: {valid_count} valid, {invalid_count} invalid")
    print(f"constraints: {len(constraints)}, broken by an invalid example: {len(set(constraints) & fired)}")
    if problems:
        print(f"\nFAILED: {len(problems)} problem(s)")
        for problem in problems:
            print(f"  - {problem}")
        return 1
    print("\nOK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
