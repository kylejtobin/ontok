# Ontok

Ontok is a core ontology for an organization, published as an OWL 2 ontology with SHACL shapes. An organization extends it with classes for its own work and data, so that both are described in one ontology that people, software, and agents interpret the same way.

Its purpose is that an organization's work has one stated meaning, and the work is done from it.

## What it models

Ontok has ten root classes: Outcome, Purpose, Activity, Rule, Decision, Role, Authority, Interaction, Event, and Value. Every other class is a subclass of one of them or a supporting class.

An organization defines its own entities, such as customers, orders, and teams, as subclasses of `ontok:Entity`, and relates them to these classes through Ontok's properties. A statement about an entity then has context: the Event that asserted it, the Activity that produced it, the Rule that governed it, the Purpose it served, and its Value.

Data modeling usually specifies what an organization has and the trace its work leaves behind. Ontok specifies the work as well: what can happen, in what state, who may do it, under what authority, and for what purpose.

## Example

An organization, with the prefix `acme:`, defines an Activity for issuing a refund. The ontology part states the extension classes. The shape states the restrictions: exactly one refund request as input, and exactly one produced Outcome whose State is "refund issued".

```turtle
@prefix acme:  <https://acme.example/ontology#> .
@prefix ontok: <https://w3id.org/ontok#> .
@prefix owl:   <http://www.w3.org/2002/07/owl#> .
@prefix rdfs:  <http://www.w3.org/2000/01/rdf-schema#> .
@prefix sh:    <http://www.w3.org/ns/shacl#> .

acme:RefundRequest a owl:Class .
acme:RefundIssued  a owl:Class ; rdfs:subClassOf ontok:State .
acme:IssueRefund   a owl:Class ; rdfs:subClassOf ontok:Activity .

acme:IssueRefundShape
    a sh:NodeShape ;
    sh:targetClass acme:IssueRefund ;
    sh:property [
        sh:path ontok:hasInput ;
        sh:minCount 1 ;
        sh:maxCount 1 ;
        sh:class acme:RefundRequest
    ] ;
    sh:property [
        sh:path ontok:resultsIn ;
        sh:maxCount 1 ;
        sh:class ontok:ProducedOutcome ;
        sh:node [ sh:property [ sh:path ontok:hasState ; sh:class acme:RefundIssued ] ]
    ] .
```

Ontok's own shapes continue to apply to every instance of `acme:IssueRefund`, so an instance that is valid for the extension class is valid as an `ontok:Activity`.

## Design

- **Prescriptive classes.** A class describes work as it is defined, before it occurs. Event is the only class whose instances assert that something occurred.
- **Closed-world validation.** OWL has open-world semantics and does not reject invalid data. The SHACL shapes do, so an invalid extension or instance is rejected when it is validated.
- **Extension by subclassing.** An organization models its work as subclasses of Ontok's classes with restricted properties. Every valid instance of an extension class is a valid instance of its superclass.
- **Entity identity.** Every entity is identified by one IRI that does not change, is not reused, and is opaque. Other instances refer to an entity by that identifier.
- **Value.** A Value is assessed relative to a need, an interest, or a purpose, on one or more of eight dimensions. Assessments on different dimensions remain separate.

Ontok is the ontology for an event-sourced, semantically typed, declarative operating system for an organization. That system is not in this repository. Ontok does not execute work or store data.

## Relation to BFO

BFO is a top-level ontology that classifies what exists and what occurs in any domain. Ontok is a core ontology for one domain, and the two differ in three ways that matter for this use.

- **Ontok is prescriptive.** BFO is realist: a process that has not occurred has no direct representation in it. In Ontok the definition of work is the primary object.
- **Ontok is validated under closed-world semantics.** BFO is an OWL ontology and is used with open-world reasoning.
- **Ontok defines rules, authority, decisions, purposes, and value.** BFO does not. Under BFO they come from extension ontologies.

BFO defines entities, time, parthood, and identity in detail. Ontok does not: it leaves an organization's entities to the organization. The two are compatible, and Ontok's classes can be aligned under BFO.

## Repository

| Path | Contents |
| --- | --- |
| `rfc/ontok.md` | The specification. It is normative. |
| `ontology/ontok.ttl` | The ontology in OWL 2. Namespace: `https://w3id.org/ontok#`, prefix `ontok:`. |
| `ontology/ontok.shapes.ttl` | The constraints in SHACL. |
| `ontology/examples/` | Valid and invalid examples. |
| `ontology/check.py` | Checks the ontology, the shapes, and the examples against each other. |

To run the check:

```sh
uv run ontology/check.py
```

## Status

Ontok is a draft and has no released version. The namespace is not yet registered, so its IRIs do not resolve. No binding to a programming language exists yet.

Licensed under Apache 2.0.
