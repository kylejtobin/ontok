# Ontok

Ontok is a classification system for an organization's work and what that work is worth. It is a core ontology for the enterprise domain: it defines nineteen kinds, and an organization classifies its own work by defining more specific kinds from them.

It is intended as the foundation for an event-sourced, semantically typed, declarative operating system for an organization. None of that machinery is here. Ontok is only the classification.

## The nineteen kinds and how they are classified

A kind indented under another is a more specific form of it.

- **Outcome.** A resulting or intended state produced or maintained through organizational activity.
- **Purpose.** An intended organizational end expressed through a composition of desired outcomes.
- **Activity.** A unit of work that transforms inputs into defined outcomes.
  - **Process.** An organized composition of activities that collectively accomplishes a purpose.
- **Rule.** A declarative constraint or requirement governing what is valid, permitted, required, or prohibited.
- **Role.** A defined set of responsibilities associated with participation in organizational work.
- **Authority.** The formally established permission or power to perform actions, make decisions, or create obligations.
- **Decision.** A determination that selects among possible outcomes according to applicable rules and available context.
- **Event.** An asserted occurrence that may trigger or affect organizational work.
- **Interaction.** An exchange between participants that communicates information, transfers responsibility, or coordinates work.
- **Value.** The worth or significance of something relative to a need, interest, or purpose, expressed through one or more dimensions of benefit or harm.
  - **Economic.** Money earned, saved, preserved, or made available.
  - **Time.** Time saved, gained, or made available.
  - **Quality.** Fitness for purpose, correctness, and reliability.
  - **Risk.** Reduced exposure to uncertain adverse outcomes.
  - **Capability.** Increased ability to accomplish something.
  - **Human Welfare.** Satisfaction, wellbeing, safety, and fulfillment.
  - **Relationships.** Trust, loyalty, reputation, and strength of relationships.
  - **Resources.** Availability and preservation of scarce assets or materials.

## How the kinds relate to each other

The kinds are connected by properties. Each property runs from one kind to another.

| From | Property | To |
| --- | --- | --- |
| Purpose | composedOf | one or more Outcomes |
| Activity | resultsIn | an Outcome or a Purpose |
| Process | composes | one or more Activities |
| Process | accomplishes | exactly one Purpose |
| Role | hasResponsibility | one or more Responsibilities, each a Rule whose force is required |
| Authority | grants | permission to perform work (a Rule), power to make Decisions, or power to create an obligation (a Rule) |
| Decision | appliesRule | exactly one Rule |
| Decision | selectsOutcome | exactly one Outcome |
| Event | asserts | an occurrence, such as an Outcome or an Interaction |
| Interaction | transfers | a Responsibility, from one participant to another |
| Interaction | coordinates | an Activity, among participants |
| Value | relativeTo | a Need, an Interest, or a Purpose |

Event is the only kind that asserts that something occurred. An Outcome is the same kind whether a Purpose intends it or an Event asserts it.

## How an organization defines its own kinds

An organization subclasses one of the nineteen kinds and restricts its properties. Ontok calls this narrowing. For example, a refund approval is a Decision in which the Rule is the organization's refund policy and the Outcome is either "refund issued" or "refund declined".

Narrowing is the specialization of an existing kind by restricting its permissible constituents, types, cardinalities, relationships, or alternatives without changing the underlying meaning of the kind.

Anything valid as the narrowed kind is also valid as the kind it came from. A refund approval is still a Decision, in the same way that a Process is still an Activity and Economic is still a Value.
