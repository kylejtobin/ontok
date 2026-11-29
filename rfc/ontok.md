# Ontok Ontology Specification

This document specifies the Ontok ontology. It is normative. The OWL ontology and the SHACL shapes are serializations of it, and bindings are implementations of it. Where a serialization or a binding disagrees with this document, this document governs.

## 1. Introduction

### 1.1 Purpose

Ontok exists so that an organization's work has one stated meaning, and the work is done from it.

Data modeling specifies what an organization has and the trace its work leaves behind. It does not specify the work: what can happen, in what state, who may do it, under what authority, and for what purpose. That specification is usually spread across workflow tools, permission tables, policy documents, and people's memory, each with its own vocabulary. Ontok provides one vocabulary for it.

### 1.2 Scope

Ontok is an ontology for an organization. It is a core ontology: a small set of classes and properties that an organization extends with classes of its own.

- Ontok defines classes for an organization's work: its purposes and outcomes, its activities and processes, its rules and decisions, its roles and authority, its interactions, the events it records, and the value of any of these.
- An organization defines classes for its own entities and data as extensions of Ontok (Clause 5) and relates them to Ontok's classes through Ontok's properties. The organization's data and its work are then described in one ontology.
- Related in this way, a statement about an entity has context: the Event that asserted it, the Activity that produced it, the Rule that governed it, the Purpose it served, and its Value.

### 1.3 Design requirement

Ontok is the ontology for an event-sourced, semantically typed, declarative operating system for an organization. That system is not part of Ontok. The requirement determines three features of the ontology:

- Event is the only class whose instances assert that something occurred. Instances of every other class describe without asserting.
- No class other than Event is tied to a time. What has occurred is known only from Events.
- An organization models its work as subclasses of Ontok's classes, so each subclass inherits the semantics of its parent.

### 1.4 Out of scope

- Execution and storage. Ontok is a set of definitions. It does not execute work or store data.
- The definition of an organization's own entities and data. Ontok defines the extension point, Entity, and the organization defines the classes (Clause 5).
- Any programming language or data format. Clause 8 specifies the serializations.

### 1.5 Admission criterion

A class or property belongs in Ontok only if it is needed to state, once, what an organization's work is: what is done, who answers for it, under what bounds, toward what end, and what it is worth, so that the work can be done from that statement or measured against it.

### 1.6 Competency questions

The ontology must support answering:

1. What states does the organization intend, and which are required together or alternative?
2. What work produces or maintains a given state, and from what inputs?
3. Who is responsible for a given piece of work or state?
4. Who holds the power to act, decide, or create an obligation, and on what basis?
5. What is valid, permitted, required, or prohibited for a target in a context?
6. Which rule and which outcome make up a given decision?
7. What is asserted to have occurred?
8. What is something worth, to whom, relative to what, and on which dimensions?

### 1.7 Terminology

Standard terms have their OWL 2 and SHACL meanings.

| Term | Meaning |
| --- | --- |
| Class | A set of individuals. The agreed definitions of Ontok call a class a "kind". The two terms are synonyms in this document. |
| Subclass | A class all of whose instances are instances of another class, its superclass. |
| Property | A binary relation with a domain and a range. |
| Individual, instance | A member of a class. |
| Enumerated class | A class defined by listing its individuals. |
| Disjoint union | A class is the disjoint union of its subclasses when every instance of it is an instance of exactly one of them. |
| Shape | A SHACL shape: a set of constraints that instances of a class must satisfy. |
| Defined class | One of the nineteen classes that have an agreed definition (2.1). |
| Supporting class | A class that is needed to state the properties of the defined classes and is not one of them. |
| Extension class | A class that an organization defines as a subclass of an Ontok class (Clause 6). |
| Case | An instance of an extension class, with all of its property values stated together. |
| Domain type | A class or datatype that an organization defines for its own data. |
| Entity | An instance of a domain type that has identity (5.1). |

### 1.8 Namespaces

| Prefix | Namespace | Use |
| --- | --- | --- |
| `ontok:` | `https://w3id.org/ontok#` | Every class, property, and individual in this document |
| `os:` | `https://w3id.org/ontok/shapes#` | The shapes |

The local name of each term is the name used in this document: `ontok:Outcome`, `ontok:composedOf`, `ontok:benefit`. An organization uses a namespace of its own for its extension classes and its entities.

## 2. Class hierarchy

### 2.1 The defined classes

Ontok has nineteen agreed definitions. They define ten root classes and nine subclasses.

```
Outcome
Purpose
Activity
└── Process
Rule
Decision
Role
Authority
Interaction
Event
Value
├── Economic
├── Time
├── Quality
├── Risk
├── Capability
├── Human Welfare
├── Relationships
└── Resources
```

Clause 3 also defines supporting classes. They are not among the nineteen.

### 2.2 The criterion for a subclass relationship

A class is a subclass of another only if every instance of it can be used wherever an instance of the superclass is expected, with every property of the superclass keeping its meaning. This is the criterion for narrowing (Clause 6). The hierarchy within Ontok and an organization's extension of it follow one rule.

Among the nineteen defined classes, two relationships satisfy the criterion:

- Process is a subclass of Activity. Work decomposes into work, so a Process is usable wherever an Activity is: within another Process, as the target of a Responsibility, as the work a Coordination coordinates.
- Each of the eight dimensions is a subclass of Value. It has every property of Value and restricts one.

Every supporting subclass in Clause 3 satisfies the same criterion.

### 2.3 Relationships that are not subclass relationships

The following relationships hold between root classes. Each was tested against the criterion in 2.2 and does not satisfy it. Each is a property in Clause 3.

| Classes | Why the relationship is not subclassing |
| --- | --- |
| Purpose and Outcome | A Purpose is composed of Outcomes. An Outcome is one state and carries no intent. A Purpose is a composition, with alternatives, and it carries intent. |
| Role and Rule | A Role has Rules as members. |
| Authority and Rule | An Authority has a holder and a basis, which a Rule does not, and it can grant a power to decide, which is not a Rule. |
| Decision and Activity | An Activity results in its Outcome. A Decision selects an Outcome. For example, the Decision to issue a refund is not the Activity that issues it. |
| Interaction and Activity | An Activity has results and no participants. An Interaction has participants and no results. |
| Event and every other class | An Event asserts an occurrence. No instance of another class does. |

### 2.4 No upper classes

Ontok defines no class above the ten root classes. A superclass is justified only when it has a definition and properties of its own, and some property has it as its range. No property in Ontok requires such a class. Where the range of a property includes more than one class, the range is a union.

### 2.5 Dependencies among the root classes

The root classes are related by the properties in Clause 3.

| Class | Depends on | Through |
| --- | --- | --- |
| Outcome | none | |
| Purpose | Outcome | A Purpose is composed of Outcomes. |
| Activity | Outcome, Purpose | An Activity results in Outcomes or a Purpose. |
| Process | Activity, Purpose | A Process is composed of Activities and results in exactly one Purpose. |
| Rule | none | |
| Decision | Rule, Outcome | A Decision applies one Rule and selects one Outcome. |
| Role | Rule, Activity, Outcome | A Role has Responsibilities, each a Requirement whose target is an Activity or an Outcome. |
| Authority | Rule, Activity, Decision | An Authority grants permission to act, power to decide, or power to create an obligation. |
| Interaction | Rule, Activity | An Interaction transfers a Responsibility, which is a Requirement, or coordinates an Activity. |
| Event | none | An Event asserts an instance of any class. |
| Value | Purpose, Outcome, Activity, Rule | A Value is relative to a Purpose, and its Assessments concern a Purpose, an Outcome, an Activity, or a Requirement. |

### 2.6 Extension classes, instances, and identity

**An organization models its work as classes.** Each thing an organization states about its work is an extension class: a subclass of an Ontok class (Clause 6). A refund policy is a subclass of Rule. It is not an instance of Rule.

**An instance is a case.** The properties in Clause 3 hold between instances. An extension class restricts them: it states which classes are in the range of each property, with what cardinality, and in which combinations. An instance of an extension class is one case: one permitted combination of property values.

**Instances do not assert occurrence.** An extension class describes work, and an instance of it is one value that satisfies the description. Neither states that anything occurred. Only an Event does, about the instance it asserts.

**Entities are identified.** Every entity is identified by exactly one IRI (5.1). Every class, property, and individual defined here or by an organization is identified by an IRI. Ontok does not constrain whether any other instance is identified by an IRI or is a blank node: an organization can identify an Event, a Decision, or any other instance it needs to refer to.

**One property has a class as its value.** Where a property refers to an extension class itself, and not to one case of it, its value is the class (OWL 2 punning). Ontok has one such property: the value of `empowersDecision` (3.8) is a subclass of Decision.

## 3. Classes and properties

Each class is specified once, in this clause. A property table gives the range and the cardinality of each property whose domain is the class.

Cardinality is written `1` (exactly one), `1..*` (one or more), `2..*` (two or more), or `0..*` (any number).

A range written as "unrestricted" is specified in 5.2.

### 3.1 Outcome

**Definition.** A resulting or intended state produced or maintained through organizational activity.

| Property | Definition | Range | Cardinality |
| --- | --- | --- | --- |
| hasState | Relates an Outcome to the State it concerns. | State | `1` |

**State** is a supporting class: the condition that an Outcome concerns. An organization defines its states as subclasses of State. Ontok defines no vocabulary of states.

Outcome is the disjoint union of two supporting subclasses:

| Subclass | Definition |
| --- | --- |
| ProducedOutcome | An Outcome whose state is brought about. |
| MaintainedOutcome | An Outcome whose state is kept holding. |

An Outcome does not state whether it is intended or has occurred. A Purpose intends it, and an Event asserts it. Both refer to instances of the same class, which is what allows a result to be compared with a purpose.

### 3.2 Purpose

**Definition.** An intended organizational end expressed through a composition of desired outcomes.

| Property | Definition | Range | Cardinality |
| --- | --- | --- | --- |
| composedOf | Relates a composition to one of its constituents. | Outcome | `1..*` |

- An extension class of Purpose states its composition (6.2): which Outcome classes are required together, where any one of several Outcome classes suffices, and where a stated number of one Outcome class is required.
- An instance of a Purpose holds one permitted composition.
- A Purpose has no goal other than its composition of Outcomes.

### 3.3 Activity

**Definition.** A unit of work that transforms inputs into defined outcomes.

| Property | Definition | Range | Cardinality |
| --- | --- | --- | --- |
| hasInput | Relates an Activity to something it takes as input. | Unrestricted | `0..*` |
| resultsIn | Relates an Activity to an Outcome or a Purpose it results in. | Outcome or Purpose | `1..*` |

- An extension class of Activity lists its permitted cases. Each case fixes particular inputs together with particular results (Clause 4, principle 1). An input of one case cannot be combined with a result of another.
- An instance of an Activity is one case.
- A dependency of an Activity on other work is expressed structurally. One way is for the Activity to take as input the Outcome of that work, or an Event that asserts it.
- An instance of an Activity does not assert that the Activity was performed.

### 3.4 Process

**Definition.** An organized composition of activities that collectively accomplishes a purpose.

**Subclass of** Activity.

| Property | Definition | Range | Cardinality |
| --- | --- | --- | --- |
| composedOf | Relates a composition to one of its constituents. | Activity | `1..*` |

Process restricts one inherited property:

| Inherited property | Restricted range | Restricted cardinality |
| --- | --- | --- |
| resultsIn | Purpose | `1` |

- The Purpose a Process results in is the purpose it accomplishes. A Process has no other goal.
- An extension class of Process states its composition (6.2): which Activity classes are required together, and where any one of several Activity classes suffices.
- An instance of a Process holds one permitted composition.
- Because Process is a subclass of Activity, a Process can be composed of Processes.
- Composition does not imply an order of execution or concurrency.

`composedOf` is one property. Its domain is Purpose or Process. Its range is Outcome for a Purpose and Activity for a Process.

### 3.5 Rule

**Definition.** A declarative constraint or requirement governing what is valid, permitted, required, or prohibited.

| Property | Definition | Range | Cardinality |
| --- | --- | --- | --- |
| hasContext | Relates a Rule to the context in which it applies. | Unrestricted | `1` |
| hasTarget | Relates a Rule to what it governs. | Unrestricted | `1` |

Rule is the disjoint union of four supporting subclasses. The subclass states what the Rule declares about its target.

| Subclass | Definition |
| --- | --- |
| Validity | A Rule that declares its target valid. |
| Permission | A Rule that declares its target permitted. |
| Requirement | A Rule that declares its target required. |
| Prohibition | A Rule that declares its target prohibited. |

### 3.6 Decision

**Definition.** A determination that selects among possible outcomes according to applicable rules and available context.

| Property | Definition | Range | Cardinality |
| --- | --- | --- | --- |
| appliesRule | Relates a Decision to the Rule it applies. | Rule | `1` |
| selectsOutcome | Relates a Decision to the Outcome it selects. | Outcome | `1` |

- A Decision is one case: a context, the Rule that applies in it, and the Outcome selected. The context of a Decision is the context of the Rule it applies, and it is not stated separately.
- An extension class of Decision lists its permitted cases (Clause 4, principle 1). They are the alternatives the Decision selects among. An instance holds only the selected case. It holds no list of alternatives and no indicator of which was selected.
- The Rule or context of one case cannot be combined with the Outcome of another.
- A Decision selects its Outcome. It does not result in it.

### 3.7 Role

**Definition.** A defined set of responsibilities associated with participation in organizational work.

| Property | Definition | Range | Cardinality |
| --- | --- | --- | --- |
| hasResponsibility | Relates a Role to a Responsibility that belongs to it. | Responsibility | `1..*` |

**Responsibility** is a supporting class and a subclass of Requirement: a Requirement whose target is an Activity or an Outcome. A Responsibility can require an Outcome without specifying the Activity that achieves it.

A Role does not include its occupant, and a Role can be unoccupied. **Participation** is a supporting class: the association of an occupant with a Role.

| Property of Participation | Definition | Range | Cardinality |
| --- | --- | --- | --- |
| occupant | Relates a Participation to the Entity that occupies the Role. | Entity | `1` |
| inRole | Relates a Participation to the Role that is occupied. | Role | `1` |

### 3.8 Authority

**Definition.** The formally established permission or power to perform actions, make decisions, or create obligations.

| Property | Definition | Range | Cardinality |
| --- | --- | --- | --- |
| heldBy | Relates an Authority to the Entity that holds it. | Entity | `1` |
| establishedBy | Relates an Authority to its formal basis. | Unrestricted | `1` |
| grants | Relates an Authority to a Grant it confers. | Grant | `1..*` |

**Grant** is a supporting class: a permission or power that an Authority confers. Grant is the disjoint union of three supporting subclasses.

**ActionGrant.** A Grant of permission to perform an Activity.

| Property | Definition | Range | Cardinality |
| --- | --- | --- | --- |
| permitsAction | Relates an ActionGrant to the Permission that states the permitted Activity. | A Permission whose target is an Activity | `1` |

**DecisionGrant.** A Grant of power to make Decisions.

| Property | Definition | Range | Cardinality |
| --- | --- | --- | --- |
| empowersDecision | Relates a DecisionGrant to the class of Decisions the holder may make. | A subclass of Decision (2.6) | `1` |

**ObligationGrant.** A Grant of power to create an obligation.

| Property | Definition | Range | Cardinality |
| --- | --- | --- | --- |
| empowersObligation | Relates an ObligationGrant to the Requirement the holder may create. | Requirement | `1` |

- The Decisions a holder may make are the cases permitted by that subclass of Decision. A power to make Decisions is not a Decision that has been made, so the value is the class and not an instance.
- A power to create an obligation is not an obligation that exists.
- An instance of an Authority does not assert that the permitted Activity was performed, that a Decision was made, or that an obligation was created.

### 3.9 Interaction

**Definition.** An exchange between participants that communicates information, transfers responsibility, or coordinates work.

Interaction is the disjoint union of three supporting subclasses.

**Communication.** An Interaction that communicates information.

| Property | Definition | Range | Cardinality |
| --- | --- | --- | --- |
| sender | Relates a Communication to the Entity that sends it. | Entity | `1` |
| recipient | Relates a Communication to an Entity that receives it. | Entity | `1..*` |
| content | Relates a Communication to the information communicated. | Unrestricted | `1` |

**ResponsibilityTransfer.** An Interaction that transfers responsibility.

| Property | Definition | Range | Cardinality |
| --- | --- | --- | --- |
| source | Relates a ResponsibilityTransfer to the Entity that gives up the Responsibility. | Entity | `1` |
| destination | Relates a ResponsibilityTransfer to the Entity that takes on the Responsibility. | Entity | `1` |
| transfers | Relates a ResponsibilityTransfer to a Responsibility that is transferred. | Responsibility | `1..*` |

**Coordination.** An Interaction that coordinates work.

| Property | Definition | Range | Cardinality |
| --- | --- | --- | --- |
| participant | Relates a Coordination to an Entity that takes part in it. | Entity | `2..*` |
| coordinates | Relates a Coordination to an Activity that is coordinated. | Activity | `1..*` |

- A transferred Responsibility is stated once for the transfer, not once for each party.
- An exchange that does more than one of these things is modeled as one subclass that adds a property (6.2). A transfer that also carries a message is an extension class of ResponsibilityTransfer with a property of the organization's own for the message. Its parties are then stated once.
- One Entity can be the value of more than one of these properties.
- An instance of an Interaction does not assert that the exchange took place.

### 3.10 Event

**Definition.** An asserted occurrence that may trigger or affect organizational work.

| Property | Definition | Range | Cardinality |
| --- | --- | --- | --- |
| asserts | Relates an Event to the occurrence it asserts. | Unrestricted | `1` |

- An Event states what is claimed to have occurred. It is not evidence that it occurred.
- Event is the only class whose instances assert an occurrence.
- An Event affects work through the work that depends on it, for example an Activity that takes the Event as input.
- Ontok does not require an Event to have a time.

### 3.11 Value

**Definition.** The worth or significance of something relative to a need, interest, or purpose, expressed through one or more dimensions of benefit or harm.

| Property | Definition | Range | Cardinality |
| --- | --- | --- | --- |
| hasSubject | Relates a Value to what is valued. | Unrestricted | `1` |
| relativeTo | Relates a Value to its basis: the Need, Interest, or Purpose relative to which worth is assessed. | Need, Interest, or Purpose | `1` |
| hasAssessment | Relates a Value to an Assessment of it. | Assessment | `1..*` |

**Need** is a supporting class: a condition required by a holder.

| Property of Need | Definition | Range | Cardinality |
| --- | --- | --- | --- |
| holder | Relates a Need or an Interest to the Entity that has it. | Entity | `1` |
| requires | Relates a Need to the State that is required. | State | `1` |

**Interest** is a supporting class: a concern or stake of a holder.

| Property of Interest | Definition | Range | Cardinality |
| --- | --- | --- | --- |
| holder | Relates a Need or an Interest to the Entity that has it. | Entity | `1` |
| interestIn | Relates an Interest to what the holder has a concern or stake in. | Unrestricted | `1` |

**Assessment** is a supporting class: a finding of benefit, harm, or no change on one dimension of value. **Finding** is an enumerated class: the result of an Assessment. It has three individuals: `benefit`, `harm`, and `noChange`.

| Property of Assessment | Definition | Range | Cardinality |
| --- | --- | --- | --- |
| finds | Relates an Assessment to its Finding. | Finding | `1` |
| concerns | Relates an Assessment to the instance that the assessment is made against. | Given in 3.12 | `1`, on the subclasses for which 3.12 gives a range |

- Benefit and harm are determined relative to the basis. The same change can be a benefit relative to one basis and a harm relative to another.
- The subject and the basis are stated once for the Value, whatever the number of Assessments.
- Assessments on different dimensions remain separate Assessments. Ontok defines no aggregate of them.
- An extension class of Assessment can add a property for a measure, such as an amount of money or a duration. Ontok defines no such property.
- The value of `concerns` and the basis of the Value are separate facts. They can be the same Purpose, and each is still stated.

### 3.12 The eight dimensions

Each dimension is a subclass of Value: a Value all of whose Assessments are instances of that dimension's subclass of Assessment. A Value with Assessments on more than one dimension is an instance of Value and of none of the eight.

Each definition is worded as the benefit on that dimension. An Assessment on the dimension can find benefit, harm, or no change.

| Dimension | Definition | Class of its Assessments |
| --- | --- | --- |
| Economic | Money earned, saved, preserved, or made available. | EconomicAssessment |
| Time | Time saved, gained, or made available. | TimeAssessment |
| Quality | Fitness for purpose, correctness, and reliability. | QualityAssessment |
| Risk | Reduced exposure to uncertain adverse outcomes. | RiskAssessment |
| Capability | Increased ability to accomplish something. | CapabilityAssessment |
| Human Welfare | Satisfaction, wellbeing, safety, and fulfillment. | HumanWelfareAssessment |
| Relationships | Trust, loyalty, reputation, and strength of relationships. | RelationshipsAssessment |
| Resources | Availability and preservation of scarce assets or materials. | ResourcesAssessment |

- For Relationships, the subject of the Value is the relationship or the related parties.
- For Resources, the subject of the Value is the scarce asset or material.

**The subclasses of Assessment**

Assessment is the disjoint union of eight subclasses, one per dimension. QualityAssessment, HumanWelfareAssessment, RelationshipsAssessment, and ResourcesAssessment are each the disjoint union of subclasses of their own, because the definitions of those dimensions name several distinct things to assess.

| Subclass | Superclass | Definition | Range of `concerns` |
| --- | --- | --- | --- |
| EconomicAssessment | Assessment | An Assessment on the Economic dimension. | none |
| TimeAssessment | Assessment | An Assessment on the Time dimension. | none |
| QualityAssessment | Assessment | An Assessment on the Quality dimension. | given by its subclasses |
| FitnessAssessment | QualityAssessment | An Assessment of fitness for purpose. | Purpose |
| CorrectnessAssessment | QualityAssessment | An Assessment of correctness. | Requirement |
| ReliabilityAssessment | QualityAssessment | An Assessment of reliability. | Outcome: the Outcome that is expected |
| RiskAssessment | Assessment | An Assessment on the Risk dimension. | Outcome: the adverse Outcome |
| CapabilityAssessment | Assessment | An Assessment on the Capability dimension. | Activity: the Activity to be accomplished |
| HumanWelfareAssessment | Assessment | An Assessment on the Human Welfare dimension. | given by its subclasses |
| SatisfactionAssessment | HumanWelfareAssessment | An Assessment of satisfaction. | none |
| WellbeingAssessment | HumanWelfareAssessment | An Assessment of wellbeing. | none |
| SafetyAssessment | HumanWelfareAssessment | An Assessment of safety. | none |
| FulfillmentAssessment | HumanWelfareAssessment | An Assessment of fulfillment. | Purpose |
| RelationshipsAssessment | Assessment | An Assessment on the Relationships dimension. | given by its subclasses |
| TrustAssessment | RelationshipsAssessment | An Assessment of trust. | none |
| LoyaltyAssessment | RelationshipsAssessment | An Assessment of loyalty. | none |
| ReputationAssessment | RelationshipsAssessment | An Assessment of reputation. | none |
| StrengthAssessment | RelationshipsAssessment | An Assessment of the strength of a relationship. | none |
| ResourcesAssessment | Assessment | An Assessment on the Resources dimension. | given by its subclasses |
| AvailabilityAssessment | ResourcesAssessment | An Assessment of availability. | none |
| PreservationAssessment | ResourcesAssessment | An Assessment of preservation. | none |

A subclass with a range for `concerns` has the property with cardinality `1`. A subclass with no range does not have the property.

## 4. Modeling principles

The meaning of a model is established bottom-up, through its constituents, relationships, permitted alternatives, and constraints.

1. Property values that are required together are stated together. Alternatives are stated as alternatives, and each alternative is a complete case. An extension class lists its cases as mutually exclusive, an instance is exactly one of them, and a value from one case cannot be combined with a value from another.
2. A fact is stated in one place. Where two statements would have to agree, only one is made.
3. An invalid combination is excluded by the structure of the classes. Constraints are placed on the constituents and are not deferred to a later check.
4. A description is not an assertion of occurrence. Only an Event asserts an occurrence, and an Event is a claim, not evidence.
5. Entities have identity. A class is identified by an IRI and is not a particular. Change over time is known from Events.

Conditions and dependencies are expressed through composition, constraints, and the properties between classes. They are not additional classes.

## 5. Supporting classes, positions, and domain types

| Category | Description | Examples |
| --- | --- | --- |
| Supporting class | Needed to state the properties of the nineteen defined classes. Not one of them. | State, Responsibility, Participation, Grant, Need, Interest, Assessment, Finding, and the supporting subclasses of Outcome, Rule, Grant, Interaction, and Assessment |
| Position | A role within a relationship. In this document every position is a property. A position does not justify a class. | holder, occupant, sender, recipient, source, destination, participant, subject, input |
| Domain type | A class or datatype that an organization defines for its own data. Ontok supports its precise representation and does not prescribe its existence or its structure. | money, quantities, currencies, resource units, the context of a Rule, the content of a Communication |
| Entity | An instance of a domain type that has identity. Entities are the values of the properties whose range is those who act and hold. | people, programs, teams, departments, customers, accounts |

### 5.1 Entity

Ontok defines one extension point, the class Entity: something with identity that persists while what is true of it changes. An organization defines its entity classes as subclasses of Entity and gives them the properties it needs. Entity is not one of the nineteen defined classes.

An instance is an entity if it remains the same individual while what is true of it changes. A customer who changes address is the same customer. An amount of money is a value, not an entity.

Ontok places one requirement on an entity: an identifier.

- Every entity is identified by exactly one IRI.
- The identifier does not change.
- The identifier is not reused for another entity.
- The identifier is opaque. It does not contain an email address, a personal name, or any other value that describes the entity or could change.
- A reference to an entity is a reference to its identifier. An instance that refers to an entity does not contain a copy of it.

Ontok does not define the other properties of an entity. It does not determine whether two identifiers denote the same real-world individual.

The shapes check that every entity is identified by an IRI. They cannot check that an identifier does not change, is not reused, or is opaque. Those are requirements on the organization.

### 5.2 Unrestricted ranges

Where Clause 3 gives the range of a property as unrestricted, Ontok does not restrict the class or datatype of its values.

- Every value of such a property has an explicit type: a class, or for a literal a datatype defined by the organization that states its meaning and its constraints. A literal of a built-in datatype, such as a plain string, does not satisfy this.
- An extension class restricts the range of every such property it uses (6.2).

### 5.3 Admission of supporting classes

Before a supporting class is introduced, establish what distinction it represents and whether that distinction is necessary to preserve the meaning of the class being modeled. Then determine whether it is:

- a general constituent required by the agreed definitions;
- a specialization or composition of existing constituents;
- a domain type needed for a particular model;
- a mechanism of a binding that carries no meaning of its own.

A type is not admitted because it was useful in an example. A necessary distinction is not removed because a binding could implement it with a primitive type.

## 6. Extension by narrowing

### 6.1 Definition

An organization extends Ontok by defining subclasses of Ontok's classes and restricting their properties. Ontok calls this narrowing. A class defined this way is an extension class (2.6).

Narrowing is the specialization of an existing kind by restricting its permissible constituents, types, cardinalities, relationships, or alternatives without changing the underlying meaning of the kind.

- An extension class permits a subset of what its superclass permits. Every valid instance of the extension class is a valid instance of its superclass.
- An extension class can require additional properties and remain valid as its superclass. The requirement is substitutability, not an identical set of properties.
- An extension class can be as specific to a business or a domain as needed without introducing another root class.
- Narrowing is a relationship between classes. Inheritance, typed composition, and constrained unions are mechanisms a binding uses to express it.

### 6.2 Restrictions

An extension class states its superclass and its restrictions. Each restriction is one of five kinds.

| Restriction | What it states | Example |
| --- | --- | --- |
| Range | The class or classes in the range of a property. This restricts an unrestricted range or replaces a class with a subclass. | The target of this Rule is the Activity "issue refund". |
| Required value | At least one value of a given class. Several required values on one property are required together. | This Purpose is composed of "refund issued" and "customer notified". |
| Alternative | Any one of several classes at one place in a composition. | This Purpose is composed of either "refund issued" or "replacement shipped". |
| Cardinality | The number of values of a given class. | This Purpose is composed of between two and five "reference checked" Outcomes. |
| Case | The permitted combinations of values across properties, listed as mutually exclusive cases. | This Decision applies the refund policy and selects "refund issued", or applies the fraud policy and selects "refund declined". |

An extension class can also define a property of its own.

### 6.3 Inheritance of constraints

Every constraint on a superclass applies to every instance of its extension classes. An extension class can tighten a constraint and cannot loosen one. This is what makes an instance of an extension class a valid instance of its superclass.

### 6.4 Example

An organization, with the namespace prefix `acme:`, defines an Activity for issuing a refund. The ontology part states the extension classes and their superclasses. The shape states the restrictions: the Activity takes exactly one refund request as input and results in exactly one produced Outcome whose State is "refund issued".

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

An instance of the extension class is one case:

```turtle
[] a acme:IssueRefund ;
    ontok:hasInput [ a acme:RefundRequest ] ;
    ontok:resultsIn [
        a ontok:ProducedOutcome ;
        ontok:hasState [ a acme:RefundIssued ]
    ] .
```

## 7. Design rationale

This clause is informative. Each row records a design decision that is specified normatively in the clause it concerns, with the reason for it.

| Decision | Rationale |
| --- | --- |
| A MaintainedOutcome is not required to state an extent. | The definition of Outcome says a state is maintained. It does not mention an extent. An organization can require one by narrowing. |
| An Authority can have more than one Grant. | The definition lists three things an Authority can be a permission or power to do and does not limit an Authority to one. |
| Grant is the disjoint union of three subclasses. | The three are alternatives, and alternatives are stated as complete cases. Three optional properties would need a constraint across properties to require at least one. |
| The Activities a Process is composed of are not its inputs. | The definition says a Process is a composition of Activities. Modeling them as inputs was one representation of that, not part of the meaning. A Process has inputs as every Activity does. |
| Dependencies between Activities are not restricted to inputs. | Dependencies are expressed structurally. Inputs are one structural expression. The definitions do not exclude others. |
| An Activity results in Outcomes or a Purpose, and Process restricts that to exactly one Purpose. | A subclass can tighten what it inherits and cannot remove it. A Purpose is a composition of Outcomes, so it is within "defined outcomes". A separate property for the Purpose of a Process would require a Process to leave the inherited property without a value. |
| `composedOf` is one property with two domains. | A Purpose and a Process are each a composition, and the definitions use the same word for both. Two properties would give one relation two names. |
| A Decision has no context property. | Its context is the context of the Rule it applies. A second statement of it could disagree with the first. |
| Interaction is a disjoint union. | An exchange that was an instance of two subclasses would state its parties twice, as sender and recipient and again as source and destination. One subclass with an added property states them once. |
| Outcome is a disjoint union. | An Outcome is one State together with one relation of that State to work. A State that is produced and then maintained is two Outcomes with the same State. |
| Rule is the disjoint union of four subclasses and has no property for what it declares. | What a Rule declares about its target is a choice among four alternatives that other classes depend on: a Responsibility and a power to create obligations require a Requirement, and a permission to act requires a Permission. A choice that other classes depend on is modeled as subclasses, as for Outcome. A property holding the same choice would state it twice. |
| Assessment is the disjoint union of eight subclasses, and four of those are disjoint unions of their own subclasses. | The range of `concerns` depends on the dimension and on what is assessed within it. Quality, Human Welfare, Relationships, and Resources each name several distinct things to assess. Economic and Time each name several ways of gaining one thing, so they have no subclasses of their own. |
| A closed set of alternatives is modeled as subclasses when another class or property depends on which is chosen, and as an enumerated class when none does. | Subclasses can have different properties and can be the range of a property. Finding is an enumerated class because nothing in Ontok depends on which Finding an Assessment has. |
| Ontok defines no measure, evidence, or appraisal property on Assessment. | The eight definitions do not require them. Money and quantities are domain types. |
| The range of the properties for those who act and hold is Entity. | The definitions refer to participants and holders and do not define them. The occupant of a Role can be a person or a program. |
| An organization models its work as classes, not as instances. | Narrowing is defined as specializing a kind, and the alternatives of a Decision belong to its type definition. A refund policy modeled as an instance could not be narrowed further and could not carry alternatives. |
| Every entity is identified by an IRI. Ontok does not constrain the identification of any other instance. | An entity has identity, and identity requires an identifier. Whether an Event or a Decision needs to be referred to is the organization's decision. Prohibiting it would produce a record whose events cannot be identified. |
| An entity's identifier does not change, is not reused, and is opaque. | Events are permanent and refer to an entity by its identifier. An identifier that changed or was reused would make earlier Events refer to the wrong individual. An identifier that contained a describing value, such as an email address, would have to change when that value did, and would place personal data in a permanent record. |
| Ontok does not define the other properties of an entity or determine identity between identifiers. | They belong to the organization's own data, which the organization defines. Determining that two identifiers denote the same individual requires knowledge Ontok does not have. |
| An Assessment subclass with a range for `concerns` always has a value for it. | The value of `concerns` and the basis of the Value are separate facts that can coincide. Stating both does not state one fact twice, and an exception for the case where they coincide would require a constraint that refers outside the Assessment. |
| The composition of a Purpose or a Process is stated by the extension class, as restrictions on `composedOf`. | Narrowing restricts constituents, cardinalities, and alternatives, which are the three distinctions a composition makes. A separate structure for composition would state them a second time. |
| Ontok defines no class for a case. | A case is an instance. The alternatives are the cases an extension class permits, so a class for cases would be a second list that could contradict the selection. |
| The value of `empowersDecision` is a class. | An instance of Decision is a selection that has been made. What a holder may decide is the set of permitted cases, and that set is the class. |
| Finding is an enumerated class of individuals, not a set of strings. | A property whose value is a string has a meaning that is not stated. |
| Entity is a class in Ontok and other domain types are not. | Having identity is a requirement Ontok places on those who act and hold, so there must be a class to place it on. Ontok requires nothing of other domain types except an explicit type. |
| A value of a property with an unrestricted range has an explicit type, and an extension class restricts the range. | An untyped value has no stated meaning, and the extension class is where the meaning is stated. |
| The restrictions of an extension class are stated in shapes only. | An invalid combination must be rejected, and only a shape rejects. Stating a restriction in the ontology as well would state it twice. |
| Terms have permanent IRIs that do not depend on an organization's domain name. | Ontok is a shared, open vocabulary. Its identifiers must not depend on an implementation or on who hosts it. |

## 8. Serializations and conformance

### 8.1 The ontology

The ontology is serialized in OWL 2, in Turtle. It states:

- every class in this document, with a label and its definition;
- every subclass relationship;
- every property, with a label, its definition, its domain, and its range, where the range is not unrestricted;
- every individual of an enumerated class;
- the class Entity.

### 8.2 The shapes

The constraints are serialized in SHACL, in Turtle. They state:

- every cardinality;
- every range that depends on the class of the subject, such as a Permission whose target is an Activity;
- every disjoint union: that an instance of Outcome, Rule, Grant, Interaction, or Assessment is an instance of exactly one of its subclasses, and likewise for an Assessment subclass that has subclasses of its own;
- the members of every enumerated class;
- that every entity is identified by an IRI, and that every value of a property with an unrestricted range has an explicit type.

OWL has open-world semantics: given data that violates a restriction, a reasoner infers new statements and does not report an error. The shapes provide the closed-world validation that principle 3 of Clause 4 requires.

### 8.3 An organization's extension

An organization serializes an extension in the same two parts. The ontology states each extension class and its superclass. The shapes state every restriction of the extension class (6.2). No restriction is stated in both.

The shapes of a class apply to every instance of its subclasses, which enforces 6.3.

### 8.4 Conformance

- A binding implements Ontok in a programming language or a data format.
- A binding conforms when every class, property, and constraint in it corresponds to one in this document, and the same valid and invalid examples have the same result in the binding and under the shapes.
- Neither a serialization nor a binding adds a class, a property, or a constraint that this document does not specify.
