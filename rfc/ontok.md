# Ontok: specification

This document states Ontok completely in plain language. The formal ontology and its constraint shapes are written from this document and encode it. Bindings express it. Where any of them disagrees with this document, this document governs.

## 1. What Ontok is

### 1.1 Purpose

Ontok exists so that an organization's work has one stated meaning, and the work is done from it.

The meaning of an organization's work has had no small, shared, open form. Data modeling specifies what an organization has and the trace its work leaves behind. It does not specify the work: what can happen, in what state, who may do it, under what authority, and what it is for. Ontok is that form.

### 1.2 Type

Ontok is a classification system for an organization's work and what that work is worth. In standard terms it is a core ontology for the enterprise domain: a small set of classes that an organization specializes into its own.

### 1.3 What it is for

Ontok is the foundation for an event-sourced, semantically typed, declarative operating system for an organization, in which the organization's data and its work are both described on one graph. That system is not part of Ontok, and Ontok contains none of its machinery. The requirement shapes the classes in three ways:

- Event is the only class that asserts that something occurred. Every other class describes work without claiming that anything has happened.
- No class other than Event is tied to a moment. What has happened is the record of Events.
- Every declaration an organization makes about its work is a subclass of an Ontok class, so it keeps that class's meaning.

### 1.4 Boundary

- Ontok supplies meaning. It runs nothing and stores nothing.
- Ontok is defined by no programming language and no data format.
- Ontok does not define the organization's own things: its people, programs, teams, customers, accounts, money, or resources. The organization supplies them (Clause 5).

### 1.5 The test for what belongs

Something belongs in Ontok only if it helps state, once, what the work is: what is done, who answers for it, under what bounds, toward what end, and what it is worth, so that the work can be done from that statement or measured against it.

### 1.6 Questions Ontok must be able to answer

1. What states does the organization intend, and which are required together or alternative?
2. What work produces or maintains a given state, and from what inputs?
3. Who is responsible for a given piece of work or state?
4. Who holds the power to act, decide, or create an obligation, and on what basis?
5. What is valid, permitted, required, or prohibited for a target in a context?
6. Which rule and which result make up a given determination?
7. What is asserted to have occurred?
8. What is something worth, to whom, relative to what, and on which dimensions?

### 1.7 Terms used in this document

| Term | Meaning |
| --- | --- |
| Class | A category of thing that Ontok defines. Ontok's agreed definitions call a class a "kind"; the two words mean the same thing here. |
| Subclass | A class that is a more specific form of another class, its parent. |
| Property | A named relationship from one class to what fills it. |
| Constituent class | A class that is needed to state the properties of the nineteen defined classes and is not itself one of them. |
| Declaration | A class an organization defines by narrowing an Ontok class. |
| Instance | One value built from a class. |
| Case | One admissible instance of a declared class: all of its parts, stated together. |
| Fixed value | One of a closed set of named values that Ontok defines, such as the three findings of an Assessment. |
| Domain type | A type the organization supplies. Ontok does not define it. |
| Entity | A domain type whose instances have identity: a person, a program, a team, a customer, an account. |

## 2. Structure

### 2.1 The classes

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

Clause 3 also defines constituent classes and forms. They are classes, and they are not among the nineteen.

### 2.2 The rule for the hierarchy

A class is a subclass of another only if every instance of it can be used wherever the parent is expected, with every property of the parent keeping its meaning. This is the same rule as narrowing (Clause 6). The hierarchy inside Ontok and an organization's extension of it are one mechanism.

Among the nineteen defined classes, two relationships pass the rule:

- A Process is an Activity. Work decomposes into work, so a Process must be usable wherever an Activity is: inside another Process, as the target of a Responsibility, as the work a Coordination coordinates.
- Each of the eight dimensions is a Value. It has every property a Value has and restricts one of them.

Every form in Clause 3 passes the same rule: a form can be used wherever its parent is expected.

### 2.3 Relationships that are not subclassing

Each of the following was tested against the rule and fails it. They are relationships between root classes, stated as properties in Clause 3.

| Relationship | Why it is not subclassing |
| --- | --- |
| Purpose and Outcome | A Purpose is composed of Outcomes. An Outcome is one state with no intent. A Purpose is a composition, with alternatives, and it carries intent. |
| Role and Rule | A Role is a set of Rules. A set is not one of its members. |
| Authority and Rule | An Authority has a holder and a basis, which a Rule does not, and it can grant a power to decide, which is not a Rule. |
| Decision and Activity | An Activity produces its Outcome. A Decision selects one. Deciding to issue a refund does not issue it. |
| Interaction and Activity | An Activity is work that has results and names no participants. An Interaction is an exchange between participants and declares no result. |
| Event and every other class | Event asserts that something occurred. No other class does. |

### 2.4 No grouping classes

There is no class above the ten roots. A parent class is justified only when it has its own definition, its own properties, and some property that must accept any of its children. No property in Ontok needs that. Where a property accepts more than one class, the alternatives are listed on that property.

### 2.5 Dependencies among the root classes

The structure among the ten root classes is the set of properties that connect them. Each is defined in Clause 3.

| Class | Depends on | How |
| --- | --- | --- |
| Outcome | none | |
| Purpose | Outcome | is composed of Outcomes |
| Activity | Outcome, Purpose | results in Outcomes or a Purpose |
| Process | Activity, Purpose | composes Activities and results in exactly one Purpose |
| Rule | none | |
| Decision | Rule, Outcome | applies one Rule and selects one Outcome |
| Role | Rule, Activity, Outcome | is made of Responsibilities, each a Requirement on an Activity or an Outcome |
| Authority | Rule, Activity, Decision | grants permission to act, power to decide, or power to create an obligation |
| Interaction | Rule, Activity | transfers a Responsibility, which is a Requirement, or coordinates an Activity |
| Event | none | asserts an occurrence of any class |
| Value | Purpose, Outcome, Activity, Rule | is worth relative to a Purpose, and its Assessments can concern a Purpose, an Outcome, an Activity, or a Requirement |

### 2.6 Declarations, instances, and identity

**Declarations are classes.** Everything an organization states about its work is a declaration: a subclass of an Ontok class (Clause 6). A refund policy is a subclass of Rule. It is not an instance of Rule.

**Instances are cases.** The properties in Clause 3 are stated for an instance. A declaration restricts them: it says which classes can fill each property, how many, and in which combinations. An instance is one case of its class: one admissible combination of parts.

**An instance is not a claim.** A declaration describes work. An instance is one value that fits the description. Neither says that anything occurred. Only an Event makes that claim, about the instance it asserts.

**Entities are identified.** An entity has identity, so it has exactly one identifier, which is its name (5.1). Every class, property, and fixed value has a name too, including the classes an organization declares. Ontok places no rule on whether any other instance is named: an organization can name an Event, a Decision, or anything else it needs to refer to.

**A class can be used as a value.** Where a property refers to a declaration itself, and not to one case of it, the property is filled by the class. Ontok has one such property: `empowersDecision` on DecisionGrant (3.8) is filled by a Decision class.

## 3. The classes

Each class is stated once, here. Every property is stated for an instance (2.6). "One or more" and "exactly one" are requirements. Where a property is filled by a domain type, the organization supplies the type (5.2).

### 3.1 Outcome

**Definition.** A resulting or intended state produced or maintained through organizational activity.

| Property | Filled by | How many |
| --- | --- | --- |
| hasState | State | exactly one |

- **State** is a constituent class: the condition that an Outcome concerns. An organization declares its own states as subclasses of State. Ontok has no universal vocabulary of states.
- Every Outcome has exactly one of two forms, each a subclass of Outcome:
  - **ProducedOutcome.** An Outcome whose state is brought about.
  - **MaintainedOutcome.** An Outcome whose state is kept holding.
- An Outcome does not say whether it is intended or has occurred. A Purpose intends it. An Event asserts it. Both use the same Outcome, which is what allows a result to be compared with a purpose.

### 3.2 Purpose

**Definition.** An intended organizational end expressed through a composition of desired outcomes.

| Property | Filled by | How many |
| --- | --- | --- |
| composedOf | Outcome | one or more |

- A declared Purpose states its composition (6.2): which Outcome classes are required together, where any one of several Outcome classes suffices, and where a stated number of one Outcome class is required.
- An instance of a Purpose holds one admissible composition.
- A Purpose has no goal other than its composition of Outcomes.

### 3.3 Activity

**Definition.** A unit of work that transforms inputs into defined outcomes.

| Property | Filled by | How many |
| --- | --- | --- |
| hasInput | An instance of any Ontok class, or a domain type | zero or more |
| resultsIn | Outcome or Purpose | one or more |

- A declared Activity lists its admissible cases. Each case fixes particular inputs together with particular results (Clause 4, rule 1). An input from one case cannot be paired with a result from another.
- An instance of an Activity is one case.
- When an Activity depends on other work, that dependency is expressed structurally. One way is for the Activity to take as an input the Outcome of that work, or an Event asserting it.
- Defining an Activity does not assert that it was performed.

### 3.4 Process

**Definition.** An organized composition of activities that collectively accomplishes a purpose.

**Subclass of** Activity.

| Property | Filled by | How many |
| --- | --- | --- |
| composes | Activity | one or more |

A Process narrows one property it inherits from Activity:

| Inherited property | Narrowed to | How many |
| --- | --- | --- |
| resultsIn | Purpose | exactly one |

- The Purpose a Process results in is the Purpose it accomplishes. A Process has no other goal.
- A declared Process states its composition (6.2): which Activity classes are required together, and where any one of several Activity classes suffices.
- An instance of a Process holds one admissible composition.
- Because a Process is an Activity, a Process can compose Processes.
- Composing Activities together does not by itself say that they run in an order or at the same time.

### 3.5 Rule

**Definition.** A declarative constraint or requirement governing what is valid, permitted, required, or prohibited.

| Property | Filled by | How many |
| --- | --- | --- |
| hasContext | A domain type | exactly one |
| hasTarget | An instance of any Ontok class, or a domain type | exactly one |

- The context is where the Rule applies. The target is what it governs.

Every Rule has exactly one of four forms, each a subclass of Rule. The form is what the Rule says about its target.

| Form | Definition |
| --- | --- |
| Validity | A Rule that says its target is valid. |
| Permission | A Rule that says its target is permitted. |
| Requirement | A Rule that says its target is required. |
| Prohibition | A Rule that says its target is prohibited. |

### 3.6 Decision

**Definition.** A determination that selects among possible outcomes according to applicable rules and available context.

| Property | Filled by | How many |
| --- | --- | --- |
| appliesRule | Rule | exactly one |
| selectsOutcome | Outcome | exactly one |

- A Decision is one complete case: a context, the Rule that applies in it, and the Outcome selected. The context is the context of the applied Rule and is not stated a second time.
- A declared Decision lists its admissible cases (Clause 4, rule 1). They are the alternatives it can select among. An instance of a Decision holds only the selected case. It holds no separate list of alternatives and no marker of which was chosen.
- A Rule or context from one case cannot be combined with an Outcome from another.
- A Decision selects its Outcome. It does not produce it.

### 3.7 Role

**Definition.** A defined set of responsibilities associated with participation in organizational work.

| Property | Filled by | How many |
| --- | --- | --- |
| hasResponsibility | Responsibility | one or more |

- **Responsibility** is a constituent class and a subclass of Requirement. Its target is an Activity or an Outcome. A Responsibility can require an end without prescribing the Activity that achieves it.
- A Role does not contain its occupant. A Role can be unoccupied.
- **Participation** is a constituent class: the association of an occupant with a Role.

| Property of Participation | Filled by | How many |
| --- | --- | --- |
| occupant | Entity | exactly one |
| inRole | Role | exactly one |

### 3.8 Authority

**Definition.** The formally established permission or power to perform actions, make decisions, or create obligations.

| Property | Filled by | How many |
| --- | --- | --- |
| heldBy | Entity | exactly one |
| establishedBy | An instance of any Ontok class, or a domain type | exactly one |
| grants | Grant | one or more |

**Grant** is a constituent class: one thing an Authority permits or empowers. Every Grant has exactly one of three forms, each a subclass of Grant.

**ActionGrant.** A Grant of permission to perform an Activity.

| Property | Filled by | How many |
| --- | --- | --- |
| permitsAction | A Permission whose target is an Activity | exactly one |

**DecisionGrant.** A Grant of power to make Decisions.

| Property | Filled by | How many |
| --- | --- | --- |
| empowersDecision | A Decision class (2.6) | exactly one |

**ObligationGrant.** A Grant of power to create an obligation.

| Property | Filled by | How many |
| --- | --- | --- |
| empowersObligation | A Requirement, which the holder may create | exactly one |

- What the holder may decide is the set of cases that the Decision class admits. A power to make Decisions is not a Decision that has been made, so it is filled by the class and never by an instance.
- A power to create an obligation is not an obligation that exists.
- Stating an Authority does not assert that the permitted action was taken, the Decision was made, or the obligation was created.

### 3.9 Interaction

**Definition.** An exchange between participants that communicates information, transfers responsibility, or coordinates work.

Every Interaction has exactly one of three forms, each a subclass of Interaction.

**Communication.** An Interaction that communicates information.

| Property | Filled by | How many |
| --- | --- | --- |
| sender | Entity | exactly one |
| recipient | Entity | one or more |
| content | A domain type | exactly one |

**ResponsibilityTransfer.** An Interaction that transfers responsibility.

| Property | Filled by | How many |
| --- | --- | --- |
| source | Entity | exactly one |
| destination | Entity | exactly one |
| transfers | Responsibility | one or more |

**Coordination.** An Interaction that coordinates work.

| Property | Filled by | How many |
| --- | --- | --- |
| participant | Entity | two or more |
| coordinates | Activity | one or more |

- A transferred Responsibility is stated once, not once for the source and again for the destination.
- An exchange that does more than one of these things is declared as one form that adds what it needs (6.2). A transfer that also carries a message is a ResponsibilityTransfer to which the organization adds a property of its own for the message. Its parties are then stated once.
- The same entity can fill more than one of these properties.
- Defining an Interaction does not assert that it took place.

### 3.10 Event

**Definition.** An asserted occurrence that may trigger or affect organizational work.

| Property | Filled by | How many |
| --- | --- | --- |
| asserts | An instance of any Ontok class or constituent class, or a domain type | exactly one |

- An Event states what is claimed to have happened. It is not proof that it happened.
- Event is the only class that asserts an occurrence.
- An Event affects work through the work that depends on it, for example an Activity that takes the Event as an input.
- Ontok does not require every Event to carry an exact time.

### 3.11 Value

**Definition.** The worth or significance of something relative to a need, interest, or purpose, expressed through one or more dimensions of benefit or harm.

| Property | Filled by | How many |
| --- | --- | --- |
| hasSubject | An instance of any Ontok class, or a domain type | exactly one |
| relativeTo | Need, Interest, or Purpose | exactly one |
| hasAssessment | Assessment | one or more |

- The subject is what is valued. What it is relative to is its basis.
- **Need** is a constituent class: a holder and the State the holder requires.
- **Interest** is a constituent class: a holder and the holder's concern.
- **Assessment** is a constituent class: one finding on one dimension. Every Assessment has exactly one form (3.12).
- **Finding** is the closed set of three fixed values an Assessment can find relative to the basis of its Value: benefit, harm, no change.

| Property of Need | Filled by | How many |
| --- | --- | --- |
| holder | Entity | exactly one |
| requires | State | exactly one |

| Property of Interest | Filled by | How many |
| --- | --- | --- |
| holder | Entity | exactly one |
| concern | An instance of any Ontok class, or a domain type | exactly one |

| Property of Assessment | Filled by | How many |
| --- | --- | --- |
| finds | Finding | exactly one |
| concerns | The Ontok class that the form refers to (3.12) | exactly one, on the forms for which 3.12 names one |

- Benefit and harm are determined relative to the basis. The direction of a change is not its worth: the same change can benefit one basis and harm another.
- The subject and the basis are stated once for the Value, however many dimensions are assessed.
- Assessments on several dimensions are kept as separate Assessments. They are not combined into one quantity.
- An Assessment can carry a measure of a domain type, such as an amount of money or a duration. Ontok does not prescribe it.
- What an Assessment concerns and what its Value is relative to are separate facts. They can be the same Purpose, and each is still stated.

### 3.12 The eight dimensions

Each dimension is a subclass of Value: a Value all of whose Assessments have that dimension's form. A Value with Assessments on more than one dimension is a Value and is none of the eight.

Each definition is worded as the benefit on that dimension. An Assessment on the dimension can find benefit, harm, or no change.

| Dimension | Definition | Form of its Assessments |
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

**The forms of Assessment**

Every Assessment has exactly one of eight forms, one per dimension, each a subclass of Assessment. Four of the eight name several distinct things to assess. An Assessment of one of those has exactly one of that form's own forms.

| Form | Parent | Definition | Concerns |
| --- | --- | --- | --- |
| EconomicAssessment | Assessment | An Assessment on the Economic dimension. | nothing in Ontok |
| TimeAssessment | Assessment | An Assessment on the Time dimension. | nothing in Ontok |
| QualityAssessment | Assessment | An Assessment on the Quality dimension. | stated by its forms |
| FitnessAssessment | QualityAssessment | An Assessment of fitness for purpose. | a Purpose |
| CorrectnessAssessment | QualityAssessment | An Assessment of correctness. | a Requirement |
| ReliabilityAssessment | QualityAssessment | An Assessment of reliability. | an Outcome that is expected |
| RiskAssessment | Assessment | An Assessment on the Risk dimension. | the adverse Outcome |
| CapabilityAssessment | Assessment | An Assessment on the Capability dimension. | the Activity to be accomplished |
| HumanWelfareAssessment | Assessment | An Assessment on the Human Welfare dimension. | stated by its forms |
| SatisfactionAssessment | HumanWelfareAssessment | An Assessment of satisfaction. | nothing in Ontok |
| WellbeingAssessment | HumanWelfareAssessment | An Assessment of wellbeing. | nothing in Ontok |
| SafetyAssessment | HumanWelfareAssessment | An Assessment of safety. | nothing in Ontok |
| FulfillmentAssessment | HumanWelfareAssessment | An Assessment of fulfillment. | a Purpose |
| RelationshipsAssessment | Assessment | An Assessment on the Relationships dimension. | stated by its forms |
| TrustAssessment | RelationshipsAssessment | An Assessment of trust. | nothing in Ontok |
| LoyaltyAssessment | RelationshipsAssessment | An Assessment of loyalty. | nothing in Ontok |
| ReputationAssessment | RelationshipsAssessment | An Assessment of reputation. | nothing in Ontok |
| StrengthAssessment | RelationshipsAssessment | An Assessment of the strength of a relationship. | nothing in Ontok |
| ResourcesAssessment | Assessment | An Assessment on the Resources dimension. | stated by its forms |
| AvailabilityAssessment | ResourcesAssessment | An Assessment of availability. | nothing in Ontok |
| PreservationAssessment | ResourcesAssessment | An Assessment of preservation. | nothing in Ontok |

- Where the table names what a form concerns, that form has the `concerns` property, filled by that class. A form that concerns nothing in Ontok does not have the property.

## 4. Rules of construction

The meaning of a model is established bottom-up, through its constituents, relationships, permissible alternatives, and constraints.

1. Things that are required together are stated together. Alternatives are stated as alternatives, and each alternative is a complete case. A declaration lists its cases as exclusive alternatives, an instance is exactly one of them, and a part of one case cannot be combined with a part of another.
2. A fact is stated in one place. Where two statements would have to agree, only one of them exists.
3. An invalid combination is excluded by how the classes are built. Constraints are placed on the constituents and are not left to a later check.
4. Describing something does not assert that it happened. Only an Event asserts an occurrence, and an Event is a claim, not proof.
5. Entities carry identity. A class is named and is not a particular thing. Change over time is the record of Events.

Conditions and dependencies are expressed through these rules: by composition, by constraints, and by the properties between classes. They are not additional classes.

## 5. What is not an Ontok class

| Category | What it is | Examples |
| --- | --- | --- |
| Constituent class | Needed to state the properties of the nineteen defined classes. Not one of them. | State, Responsibility, Participation, Grant, Need, Interest, Assessment, and the forms of Outcome, Rule, Grant, Interaction, and Assessment |
| Position | A place within a relationship. In this document every position is a property. A position does not justify a class of its own. | holder, occupant, sender, recipient, source, destination, participant, subject, input |
| Domain type | Supplied by the organization. Ontok supports its precise representation and does not prescribe its existence or its structure. | money, quantities, currencies, resource units, the context of a Rule, the content of a Communication |
| Entity | A domain type whose instances have identity. Entities fill the positions of those who act and hold. | people, programs, teams, departments, customers, accounts |

### 5.1 Entity

Ontok declares one extension class, Entity. An organization declares its own entity classes as subclasses of it and gives them whatever properties it needs. Entity is not one of the nineteen defined classes and is not a constituent class.

Something is an entity if it remains the same thing while what is true of it changes. A customer who changes address is the same customer. An amount of money is a value, not an entity.

Ontok requires one thing of an entity: an identifier.

- Every entity has exactly one identifier. It is the entity's name.
- The identifier never changes.
- The identifier is never reused for another entity.
- The identifier carries no meaning. It is not an email address, a personal name, or anything else that describes the entity or could change.
- Anything that refers to an entity refers to it by its identifier and does not hold a copy of it.

Ontok does not define an entity's other properties. It does not determine whether two identifiers refer to the same real thing.

The constraint shapes check that every entity is named. They cannot check that an identifier never changes, is never reused, or carries no meaning. Those are requirements on the organization.

### 5.2 Open ranges

Where Clause 3 says a property is filled by a domain type, or by an instance of any Ontok class or a domain type, Ontok leaves the range open.

- Every value that fills an open range carries an explicit type: a class, or for a single value a named datatype that states its meaning and its constraints. A value with no stated type is invalid.
- A declaration closes every open range it uses (6.2).

### 5.3 Admission

Before a constituent class is introduced, establish what distinction it represents and whether that distinction is necessary to preserve the meaning of the class being modeled. Then determine whether it is:

- a general constituent required by Ontok's agreed definitions;
- a specialization or composition of existing constituents;
- a domain type needed for a particular model;
- a mechanism of a binding that creates no new meaning.

A type does not join Ontok because it was useful in an example. A necessary distinction is not removed because a binding could implement it with a primitive or another type.

## 6. Narrowing

### 6.1 Definition

An organization extends Ontok by defining subclasses of Ontok's classes and restricting their properties. Ontok calls this narrowing. A class defined this way is a declaration (2.6).

Narrowing is the specialization of an existing kind by restricting its permissible constituents, types, cardinalities, relationships, or alternatives without changing the underlying meaning of the kind.

- A narrowed class admits a subset of what its parent admits. Anything valid as the narrowed class is valid as its parent.
- A narrowed class can require additional constituents and remain valid as its parent. The requirement is that it can stand wherever the parent is expected, not that it has an identical layout.
- A narrowed class can become as specific to a business or a domain as needed without introducing another root class.
- Narrowing is a relationship between classes. Inheritance, typed composition, and constrained unions are mechanisms a binding uses to express it.

### 6.2 What a declaration states

A declaration states its parent class and its restrictions. Each restriction is one of five kinds.

| Restriction | What it says | Example |
| --- | --- | --- |
| Type | Which class or classes can fill a property. This closes an open range or replaces a class with one of its subclasses. | The target of this Rule is the Activity "issue refund". |
| Required member | At least one value of a given class fills a property. Several required members on one property are required together. | This Purpose is composed of "refund issued" and "customer notified". |
| Alternative | Any one of several classes suffices at a position. | This Purpose is composed of either "refund issued" or "replacement shipped". |
| Number | How many values of a given class fill a property. | This Purpose is composed of between two and five "reference checked" Outcomes. |
| Case | Which combinations of values across properties are admissible, listed as exclusive cases. | This Decision applies the refund policy and selects "refund issued", or applies the fraud policy and selects "refund declined". |

A declaration can also add a property of its own.

### 6.3 What a declaration inherits

Every requirement on the parent class continues to apply to every instance of the declaration. A declaration can tighten a requirement and cannot loosen one. This is what makes an instance of the declaration valid as its parent.

## 7. Decisions recorded in this document

Each of these was an open question. The decision is stated in the clause it belongs to. The reason is stated here.

| Decision | Reason |
| --- | --- |
| A maintained Outcome is not required to state an extent. | The definition of Outcome says a state is maintained. It says nothing of an extent. An organization can require one by narrowing. |
| An Authority can grant more than one thing. | The definition lists three things an Authority can be a permission or power to do and does not limit an Authority to one. |
| Each thing an Authority grants is a Grant with exactly one of three forms. | The three are alternatives, and alternatives are stated as complete cases. Three optional properties would need a separate check that at least one is filled. |
| The Activities a Process composes are not its inputs. | The definition says a Process is a composition of Activities. Treating them as inputs was one way of representing that, not part of the meaning. A Process still has inputs, as every Activity does. |
| Dependencies between Activities are not restricted to inputs. | Dependencies must be expressed structurally. Inputs are one structural expression. The definitions do not rule out others. |
| An Activity results in Outcomes or a Purpose, and a Process narrows that to exactly one Purpose. | A subclass can tighten what it inherits and cannot remove it. A Purpose is a composition of Outcomes, so it is within "defined outcomes". A separate property for a Process's Purpose would force a Process to leave the inherited one empty. |
| A Decision has no context property of its own. | Its context is the context of the Rule it applies. A second statement of it could disagree with the first. |
| The three forms of Interaction are exclusive. | An exchange that was two forms at once would state its parties twice, as sender and recipient and again as source and destination. One form that adds a property states them once. |
| The two forms of Outcome are exclusive. | An Outcome is one state together with one way it relates to work. A state that is produced and then maintained is two Outcomes with the same State. |
| A Rule is one of four forms, and has no force property. | What a Rule says about its target is a choice among four alternatives that other classes depend on: a Responsibility and a power to create obligations need a Requirement, and a permission to act needs a Permission. A choice that other classes depend on is stated as named forms, as it is for Outcome. A property holding the same choice would state it twice. |
| An Assessment is one of eight forms, one per dimension, and four of those have forms of their own. | What an Assessment concerns depends on its dimension and on what it assesses within the dimension, so both are choices that something depends on. Quality, Human Welfare, Relationships, and Resources each name several different things to assess. Economic and Time each name several ways of gaining one thing, so they have no forms of their own. |
| A closed set is a set of forms when something else depends on which member is chosen, and a set of fixed values when nothing does. | Forms can carry different properties and can be required by other classes. The three findings of an Assessment are fixed values because nothing in Ontok depends on which one is found. |
| Ontok prescribes no measure, evidence, or appraisal on an Assessment. | The eight definitions do not require them. Money and quantities are domain types. |
| Positions for those who act are filled by entities, which the organization supplies. | The definitions speak of participants and holders and do not define them. A Role's occupant can be a person or a program. |
| An organization's declarations are classes, not instances. | Narrowing is defined as specializing a kind, and the alternatives of a Decision belong to its type definition. A refund policy that was an instance could not be narrowed further and could not carry alternatives. |
| An entity must be named. Ontok places no rule on naming any other instance. | An entity has identity, and identity needs a name. Whether an Event or a Decision needs to be referred to is the organization's decision. Forbidding it would make a record whose events cannot be identified. |
| An entity's identifier never changes, is never reused, and carries no meaning. | Events are permanent and refer to an entity by its identifier. An identifier that changed or was reused would make past Events point at the wrong thing. One that carried meaning, such as an email address, would have to change when that meaning did, and would put personal data into a permanent record. |
| Ontok does not define an entity's other properties or resolve duplicates. | They are the organization's own things, which Ontok does not define. Deciding that two identifiers name the same real thing needs knowledge Ontok does not have. |
| A form that concerns an Ontok class always states it. | What an Assessment concerns and what its Value is relative to are separate facts that can coincide. Stating both is not stating one fact twice, and an exception for when they coincide would need a rule that reaches outside the Assessment. |
| Composition structure is stated by the declaration, as restrictions on one property. | Narrowing restricts constituents, cardinalities, and alternatives, which are exactly the three distinctions a composition makes. A separate structure would state them a second time. |
| There is no Case class. | A case is an instance. The alternatives are the cases a declaration admits, so a class for cases would be a second list that could contradict the selection. |
| A power to decide is filled by a Decision class. | A Decision instance is a selection that has been made. What a holder may decide is the set of admissible cases, and that set is the class. |
| Every fixed value is named. None is a plain string. | A position filled by an unnamed string has a meaning nobody stated. |
| Entity is a declared extension class and other domain types are not. | "Has identity" is a requirement Ontok places on those who act and hold, so it needs a class to place it on. Ontok requires nothing of other domain types except that their type is stated. |
| A value in an open range must carry an explicit type, and a declaration must close the range. | An untyped value has no stated meaning, and a declaration is where meaning is stated. |
| A declaration's restrictions are stated in the constraint shapes only. | An invalid combination must be rejected, and only the shapes reject. Stating a restriction in the ontology as well would state it twice. |
| Names are permanent identifiers independent of any organization's domain. | Ontok is a shared, open form whose identities must not depend on an implementation or on who hosts it. |

## 8. The formal ontology and bindings

### 8.1 Names

Every class, property, and fixed value in this document has a permanent name in the namespace `https://w3id.org/ontok#`, written with the prefix `ontok:`. The name is the word used in this document: `ontok:Outcome`, `ontok:composedOf`, `ontok:benefit`.

An organization names its declarations and its entities in a namespace of its own.

### 8.2 The formal ontology

The formal ontology is written in OWL. It states:

- every class in this document, with its definition;
- every subclass relationship;
- every property, with the class it belongs to and what fills it, leaving open ranges open;
- every fixed value, as a named individual;
- the extension class Entity.

### 8.3 The constraint shapes

The constraint shapes are written in SHACL. They state:

- every "exactly one", "one or more", and "two or more";
- every closed set of fixed values;
- every restricted range, such as a Permission whose target is an Activity;
- that every Outcome, Rule, Grant, Interaction, and Assessment has exactly one of its forms, and that an Assessment with forms of its own has exactly one of those;
- that every entity is named and every value in an open range carries an explicit type.

### 8.4 An organization's declarations

An organization states a declaration in the same two parts. The ontology holds the declaration's name and its parent class. The shapes hold every one of its restrictions (6.2). No restriction is stated in both.

The shapes of a parent class apply to every instance of its subclasses, which enforces 6.3.

### 8.5 Bindings

- A binding expresses Ontok in a programming language or a data format.
- A binding conforms when every class, property, and constraint in it traces to this document, and the same valid and invalid examples give the same result in the binding and under the constraint shapes.
- Neither the formal ontology, the shapes, nor a binding adds a class, a property, or a constraint that this document does not state.
