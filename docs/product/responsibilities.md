**[North Star](north-star.md) · [Principles](principles.md) · [Language](../../rfc/language.md) · Responsibilities · [Cases](../../rfc/cases.md)**

# ONTOK Responsibilities

Ontok is one system. Every moment of its operation has four aspects, present
together. Each has one color, used in every diagram in this repository and for
nothing else.

| | Aspect | Held by | What it settles |
|---|---|---|---|
| 🟦 | **Meaning** | Ontok | What a thing is and what may compose with it |
| 🟩 | **Construction** | Pydantic | Whether a value of a declared type exists |
| 🟧 | **Record** | NATS | Where an entry sits in the order and who it is available to |
| 🟪 | **Behavior** | Event Modeling | Which slice a behavior is and what proves it |

A declaration is written once and each aspect is read from it. This document
states the record all four share, then each of the four
[slices](../../rfc/language.md#behavior) with what is fixed where the aspects
meet.

## The record

History only grows. The record holds what participants state: declarations,
requests, reports and receipts. Everything else is constructed from it.

> [!IMPORTANT]
> **Fixed for the record**
> - Every act of stating is an [Occurrence](../../rfc/language.md#occurrence) with its own identity and one permanent position. Entering it again recovers that position and its outcome.
> - Independent Occurrences can carry the same Proposition, and each has its own position.
> - A request takes its position in the order of every thing whose Condition its Change ends or originates, including each authority it exercises.
> - [Conditions](../../rfc/language.md#condition) are constructed from the record at any boundary. They are never entered.
> - Declarations are entries. A revised [Definition](../../rfc/language.md#definition) is a new entry, and every entry names the definitions it was constructed under.

One [Identity](../../rfc/language.md#identity) serves every aspect:

```mermaid
flowchart LR
    I["Identity: Occurrence + Position"] --> T["Instance of its type"]
    I --> P["Its Occurrence's place in the record"]
    I --> N["Name in a specification"]
    classDef meaning fill:#dbeafe,stroke:#2563eb,color:#111
    classDef construction fill:#dcfce7,stroke:#16a34a,color:#111
    classDef record fill:#ffedd5,stroke:#ea580c,color:#111
    classDef behavior fill:#f3e8ff,stroke:#9333ea,color:#111
    class I meaning
    class T construction
    class P record
    class N behavior
```

## The four slices

Each slice is declared on its own, with its own inputs, consequences and
[cases](../../rfc/cases.md). Work is their composition:

```mermaid
flowchart LR
    T["Translation: an outside occurrence is reported"] --> C["Conditions are established"]
    C --> V["View: a participant is given"]
    C --> A["Automation: a responsibility is outstanding"]
    V --> CH["Change: a request enters"]
    A --> CH
    CH -- "its Change binds" --> C
    CH -. "no Change" .-> D["Request stands as denied"]
    D --> V
```

### View

A participant is given the Conditions and findings bound to the Positions it
occupies. A View involves no request.

| | |
|---|---|
| 🟦 Meaning | The participant occupies Positions: a view to hold, an [Authority](../../rfc/language.md#authority) to exercise, a [Purpose](../../rfc/language.md#purpose) to serve. |
| 🟩 Construction | Every answer is built as its declared type before the participant acts on it. |
| 🟧 Record | Answers are available in order, from the place the participant last reached. |
| 🟪 Behavior | A View slice is one participant and the answers it is given. |

> [!IMPORTANT]
> **Fixed for a View**
> - The Positions a participant occupies determine what is available to it.
> - Every answer carries its record boundary and its definition versions.
> - Availability is the record's. Receipt and acceptance are Occurrences the participant enters.
> - After any failure a participant resumes from the record.

### Change

A participant states a request. Its [Change](../../rfc/language.md#change) is
constructed from the request and the record before it.

| | |
|---|---|
| 🟦 Meaning | The request is an Occurrence whose content is a complete Proposition. It identifies every thing whose Condition its Change ends or originates, including each authority it exercises. Citing Positions accept any established ground, current or ended. Ending Positions accept current Conditions. |
| 🟩 Construction | The Change is built from the request and the Conditions current for those things at its position. It exists only when every Position holds a permitted occupant. [Value](../../rfc/language.md#value) laws select its successors, which is how [Conservation](../../rfc/language.md#conservation) holds. |
| 🟧 Record | The request enters once, at one permanent position in the order those things share. |
| 🟪 Behavior | A Change slice is one kind of request and the outcomes its declaration permits. |

```mermaid
sequenceDiagram
    participant A as Request A
    participant R as Record
    participant B as Request B
    A->>R: enters once, to end the Condition of T
    B->>R: enters once, to end the Condition of T
    Note over R: A precedes B in the order of T
    Note over A,R: At the position of A the Condition of T is current, so the Change of A binds and ends it
    Note over R,B: At the position of B that Condition has ended, so B has no Change and stands as denied
```

> [!IMPORTANT]
> **Fixed for a Change**
> - Every reader constructs the same Change from the same record, or none.
> - When no Change can be constructed, the request stands as denied. Denial needs no entry.
> - A request cites the answers its own participant received. An answer given to another participant is not a ground for it.
> - A complete request can lack the grounds its Change requires. The missing constituent belongs to the Change's construction.
> - A request binds whichever Condition of a thing it identifies is current at its position.
> - Every particular of a successor comes from the request or from a Condition its Change cites or ends.
> - Each independently changing aspect of a thing has one origin. The first request to originate it does. A later one finds it originated and stands as denied.
> - Whatever must remain current through the decision occupies an Ending Position and is renewed by the Change.
> - Requests whose Changes can end or originate nothing in common never wait on each other.
> - A Condition past its declared deadline is not a permitted occupant of an Ending Position.
> - Trying again is a new request, stated after being given the new Conditions.

### Automation

A declaration binds a participant to a required response when a Condition is
established.

| | |
|---|---|
| 🟦 Meaning | The responsibility is itself a current Condition, and so is every intended effect. |
| 🟩 Construction | The response is a request whose Change ends that responsibility. |
| 🟧 Record | The bound participant keeps being given the responsibility while it is current. |
| 🟪 Behavior | An Automation slice is one established Condition, the participant it binds and the response that discharges it. |

> [!IMPORTANT]
> **Fixed for an Automation**
> - A responsibility or intended effect is outstanding exactly while its Condition is current.
> - A responsibility and the effect it concerns are separate Conditions. The response discharges the responsibility. Only the report of Performance ends the effect.
> - A responsibility exists to establish a Condition. When any Occurrence establishes that Condition, the responsibility is superseded and ends.
> - A performer acting outside the record makes recognizing an effect's Identity and performing the act one indivisible step, so a repeated delivery recovers the original outcome.
> - Uncertainty about [Performance](../../rfc/language.md#performance) leaves the effect's Condition current. Definitive failure ends it and establishes the successor right.

### Translation

An occurrence outside the organization enters through a report attributed to
the participant that witnessed it. It needs no internal change to begin.

| | |
|---|---|
| 🟦 Meaning | The occurrence keeps its own identity, independent of every report of it. |
| 🟩 Construction | A report is built from the witness, the occurrence it identifies and its circumstances. |
| 🟧 Record | Each report is its own entry. |
| 🟪 Behavior | A Translation slice is one kind of outside occurrence and the Conditions its report establishes. |

> [!IMPORTANT]
> **Fixed for a Translation**
> - Several reports can concern one occurrence. The number of reports never determines the number of occurrences.
> - Reports that identify different occurrences remain distinct until a participant reconciles them.

## Time

> [!IMPORTANT]
> **Fixed for [Time](../../rfc/language.md#time)**
> - Occurrence, effectiveness, entry and availability each keep their own time.
> - A deadline expires its Condition at the declared time.
> - The report that a deadline passed is a later entry holding both times, and it can bind a participant.

## What proves it

Each slice has its own specification form. Specifications run through the same
construction and the same record as the organization's work, and a slice is
finished when its specifications run. The cases are in
[`rfc/cases.md`](../../rfc/cases.md).

| Slice | Given | Then |
|---|---|---|
| View | Entries | These answers |
| Change | Entries and a request | This Change, or this request standing as denied |
| Automation | An established Condition | This outstanding responsibility and the response that ends it |
| Translation | Reports | This one occurrence |

## Who holds what

| | Holder | Assignment |
|---|---|---|
| 🟦 | Ontok | Meaning, identity, permissible composition and the laws of change |
| 🟩 | Pydantic | A value exists only from permitted occupants. Each Change and its successors are constructed from the record on every read, under the Value laws. |
| 🟧 | NATS | One permanent position per Occurrence of stating. One order per set of things whose Conditions can be ended or originated together. Durable history, availability and replay. |
| 🟪 | Event Modeling | The four slices, their composition into workflows and their specification forms |
| | Each performer | Indivisible recognition and performance of an effect |
| | Ontok as software | Derives places and bindings from the declarations. Decides nothing. |
