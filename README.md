# Ontok

Ontok is a classification system for an organization's work and what that work is worth. It defines nineteen kinds, and an organization classifies its own work by defining more specific kinds from them.

It is intended as the foundation for an event-sourced, semantically typed, declarative operating system for an organization. Ontok itself is only the classification.

## The ten kinds that describe an organization's work

| Kind | Definition |
| --- | --- |
| Purpose | An intended organizational end expressed through a composition of desired outcomes. |
| Activity | A unit of work that transforms inputs into defined outcomes. |
| Process | An organized composition of activities that collectively accomplishes a purpose. |
| Role | A defined set of responsibilities associated with participation in organizational work. |
| Authority | The formally established permission or power to perform actions, make decisions, or create obligations. |
| Rule | A declarative constraint or requirement governing what is valid, permitted, required, or prohibited. |
| Decision | A determination that selects among possible outcomes according to applicable rules and available context. |
| Event | An asserted occurrence that may trigger or affect organizational work. |
| Interaction | An exchange between participants that communicates information, transfers responsibility, or coordinates work. |
| Outcome | A resulting or intended state produced or maintained through organizational activity. |

## The nine kinds that describe what the work is worth

Value is the general kind. The other eight are the dimensions on which value is assessed, and each is a more specific form of Value.

| Kind | Definition |
| --- | --- |
| Value | The worth or significance of something relative to a need, interest, or purpose, expressed through one or more dimensions of benefit or harm. |
| Economic | Money earned, saved, preserved, or made available. |
| Time | Time saved, gained, or made available. |
| Quality | Fitness for purpose, correctness, and reliability. |
| Risk | Reduced exposure to uncertain adverse outcomes. |
| Capability | Increased ability to accomplish something. |
| Human Welfare | Satisfaction, wellbeing, safety, and fulfillment. |
| Relationships | Trust, loyalty, reputation, and strength of relationships. |
| Resources | Availability and preservation of scarce assets or materials. |

## How an organization classifies its own work with these kinds

An organization does not use the nineteen kinds as they stand. It defines its own, more specific kinds from them. For example, a refund approval is a more specific Decision, and a customer support agent is a more specific Role.

This is called narrowing. Narrowing is the specialization of an existing kind by restricting its permissible constituents, types, cardinalities, relationships, or alternatives without changing the underlying meaning of the kind.

Anything valid as the narrowed kind is also valid as the kind it came from. A refund approval is still a Decision, so anything that works with Decisions works with it.
