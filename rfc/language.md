**[North Star](../docs/product/north-star.md) · [Principles](../docs/product/principles.md) · Language · [Responsibilities](../docs/product/responsibilities.md) · [Cases](cases.md)**

# The Ontok Language

Ontok is a language in which an organization declares what it deals with, what
it knows and what can happen. The declaration is the system. Knowledge, validity
and coordinated work all follow from it.

This specification states meaning only.
[Responsibilities](../docs/product/responsibilities.md) names what carries it,
and the [cases](cases.md) check it.

## What it rests on

- A thing persists while its conditions change.
- A thing can have many independent conditions at once.
- Every condition originates in one occurrence and can be ended only once.
- An occurrence exists independently of its descriptions.
- History only grows. Changes that can invalidate one another share one order.
- Knowledge can be used without being used up.
- A participant acts on what it has been given.
- Everything determined by a declaration is inherited from it.

## The language

### Seven forms

Entity, Value, Occurrence, Kind, Relationship, Position, Proposition.

### Kind

What instances share and the laws governing their construction.

### Thing

An Entity whose identity persists through change.

### Value

Content identified by its Kind and canonical form. Each Kind carries
its own laws of comparison and calculation.

### Relationship

A Kind of Proposition with named Positions. Each Position
accepts one Kind and identifies how its occupant contributes to the meaning of
the whole.

### Proposition

A Relationship with every Position filled exactly once. Its
identity follows from its defining Relationship and named occupants. The same
statement made twice is one Proposition.

### Definition

A Relationship can be defined by composing others through shared
occupants and exposing selected Positions. Alternative constructions can
establish the same conclusion. A definition is itself an immutable Proposition
that can be questioned, referenced and composed.

### Condition

A Proposition describing a thing in a particular state, its
particulars and the occurrence that established it. A thing has one current
condition for each independently changing aspect of its identity. Returning to
a previous state establishes a new condition.

### Occurrence

A particular happening with its own identity. Its description
identifies the participants, particulars and conditions involved. Two
occurrences can have identical descriptions. Multiple reports can concern one
occurrence.

### Change

An occurrence whose inputs participate through two kinds of Position.

- **Citing** identifies what the occurrence relies upon without ending it.
- **Ending** identifies the current conditions the occurrence replaces.

```mermaid
flowchart LR
    C["Cited condition"] -. "relied upon, stays current" .-> O(["Occurrence"])
    E["Ended condition"] -- "replaced" --> O
    O --> S["Successor condition"]
```

Successor conditions are constructed entirely from the occurrence and its
occupants. The thing, its identity and every inherited particular are supplied
once.

A change can end several conditions and establish several successors across
multiple things. Together they constitute one indivisible occurrence.

### Conservation

An obligation or resource originates once. Its successors
inherit or partition its available quantity. Every increase or decrease requires
a declared source or disposition. An exhausted quantity produces no outstanding
remainder.

### Identity

Every successor and intended effect is identified by its producing
Occurrence and named Position. Independent attempts to perform the same effect
retain its identity.

## How the organization works in it

### Stating and entering

A constructed Proposition is a statement. An entry
records who entered it, when and where in the order. A statement can concern
something actual, possible, desired or disputed.

### Knowing

A Question leaves Positions open. Its answers supply their
occupants. A finding preserves the complete construction that establishes it,
including its evidence, definition versions and record boundary.

### Holding a view

Asserting, accepting, requesting, requiring and permitting
are Relationships between participants and content. Taking, changing or
communicating a stance is an Occurrence. The content retains its identity
throughout.

### Informing

An answer can be given to a participant. Its availability,
receipt and acceptance are distinct occurrences. People, software and agents are
informed through the same declarations.

### Authority

Authority is a condition established by a grant. Continuing
authority is exercised by ending its current condition and renewing it through
the exercise. Single-use authority is exhausted by exercise. Revocation ends
authority without renewing it. The organization declares its origins of
authority once.

### Purpose

A desired condition and an achieved condition share one definition.
A responsibility identifies who must establish the condition. Permission
determines which changes are available to accomplish it.

### Action

A participant's request enters history. It identifies every thing whose
condition its change ends or originates, including each authority it exercises,
and its change binds the conditions of those things that are current at its
position. The request constitutes an
effective change exactly when its declared construction binds the necessary
authority, prerequisites and current conditions at its position in the order.
The change ends those conditions and establishes their successors indivisibly.
Otherwise, the request stands as denied.

### Coordination

Conditions that must remain current through the same decision
share an authoritative order. The first occurrence ending a condition excludes
every competing construction requiring that condition. A change establishes all
its successors together or none of them.

### Performance

An effective action establishes its intended effects.
Performance is independently established. Each performer honors an effect's
identity across attempts. Uncertainty preserves the outstanding effect.
Definitive failure can establish a successor right once the original effect can
no longer occur.

### Time

Occurrence, effectiveness, entry and availability retain their
respective times. A declared deadline expires its condition at the declared
time. The passage of a declared deadline can itself establish an
occurrence requiring action.

### History

Every finding concerns a fixed boundary of the record. Later
entries cannot change what was established at that boundary. Absence can be
established only within a closed scope. Absence concerning reality requires
evidence of completeness.

### Finiteness

Every construction has finite grounds. Recursive definitions
range over finitely many possible results or strictly diminishing inputs that
terminate at a declared base case. A finding that depends directly or indirectly
on the absence of its own consequences can do so only at a strictly earlier
closed record boundary.

## Behavior

Every behavior is one of four slices.

- **View.** A participant is given answers established from the record.
- **Change.** A participant requests a change whose effectiveness and
  consequences follow from its declared construction.
- **Automation.** A participant is bound to a required response when a specified
  condition is established. That responsibility remains outstanding until
  discharged or superseded.
- **Translation.** An external occurrence enters through an attributed report
  preserving its identity, meaning and circumstances.

A slice is one independently specifiable behavior. Its declaration determines
its inputs, participants, permissible outcomes and evidence of completion.

A workflow is the composition of slices toward a purpose. Their shared occupants
determine their dependencies. Their ending Positions determine their
coordination. Independent changes can proceed concurrently.

A specification declares the circumstances supplied to a slice, what is
requested or observed, and the consequences that must follow or remain
impossible.

Definitions, slices, workflows and specifications are themselves organizational
knowledge expressed in Ontok.

## The result

An organization declares its things, their conditions, the occurrences between
them, who may act, who must act and what those actions establish.

From that one declaration:

- What it knows follows from its history and the grounds it admits.
- What it can do follows from its current conditions and authority.
- What it must do follows from its outstanding purposes and responsibilities.
- What can happen together follows from the conditions those occurrences share.
- What happens next follows from the participants bound to the resulting conditions.
- What it achieved follows from the correspondence between intended and established conditions.
- Why it happened remains recoverable from the construction that made it possible.
