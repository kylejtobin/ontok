# Ontok

Ontok is an open core ontology for an organization's work. An organization extends it to declare what its work is, who answers for it, under what bounds, toward what end, and what it is worth, as one model that people, software, and agents read the same way.

Its purpose is that an organization's work has one stated meaning, and the work is done from it.

## The gap it fills

Data modeling specifies what an organization has and the trace its work leaves behind. It does not specify the work itself: what can happen, in what state, who may do it, under what authority, and what it is for. That knowledge sits in workflow tools, permission tables, policy documents, and people's heads, each with its own vocabulary. Agents can now operate parts of an organization, and they have no model of the whole to act from.

## What Ontok is

- **Prescriptive.** Its classes describe work as declared, before it happens. One class, Event, asserts that something occurred. Every other class describes without claiming anything took place.
- **Small.** Ten root classes: Outcome, Purpose, Activity, Rule, Decision, Role, Authority, Interaction, Event, Value. Every other class is a specialization or a form of one of them.
- **Extended by subclassing.** An organization declares its own processes, roles, rules, and decisions as subclasses that restrict the properties of Ontok's classes. Any instance of a declaration is a valid instance of its parent.
- **Closed-world.** Constraint shapes reject an invalid declaration or instance when it is written. Nothing is left to be caught afterward.
- **Inclusive of worth.** Value is the worth of something relative to a need, an interest, or a purpose, assessed on eight dimensions that are never collapsed into one number.
- **Independent of who acts.** A Role is separate from its occupant, which can be a person, a program, or no one yet.

## What it is for

Ontok is the foundation for an event-sourced, semantically typed, declarative operating system for an organization: declarations are classes, Events are the only recorded facts, and current state is derived from the two. None of that machinery is in this repository. Ontok runs nothing. It is the model such a system executes from.

## Why not build on BFO

BFO is a top-level ontology that classifies what exists and what occurs, in any domain. Ontok does a different job at a different level.

- **BFO describes; Ontok declares.** BFO is realist: a process that has not occurred has no direct place in it. In Ontok the declaration of work is the primary object.
- **BFO is open-world.** Given an invalid combination, OWL infers new facts. Ontok requires that an invalid combination be rejected, which takes closed-world constraints.
- **BFO has no rules, authority, decisions, purposes, or value.** They are the core of an organization's work. Under BFO they arrive only through large extension ontologies built to describe data about the world.
- **Ontok can be held whole.** Ten root classes can be learned by a person and given to an agent in full.

BFO is rigorous where Ontok is silent: on entities, time, parthood, and identity. Ontok leaves an organization's entities to the organization. The two are compatible, and Ontok's classes can be aligned under BFO where that reach is needed.

## In this repository

| File | What it is |
| --- | --- |
| `rfc/ontok.md` | The specification. It defines every class, property, and constraint, and it governs the other files. |
| `ontology/ontok.ttl` | The ontology in OWL, in the namespace `https://w3id.org/ontok#`. |
| `ontology/ontok.shapes.ttl` | The constraints in SHACL. |

The specification, ontology, and shapes are complete. No language binding and no running system exist yet.

Licensed under Apache 2.0.
