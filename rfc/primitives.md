# Ontok · The seven primitives

**Draft · Normative specification**

Ontok gives an organization a shared language for its knowledge and work. This document defines the seven forms on which that language rests. Its central requirement is that a proposition can be identified, shared and examined independently of what anyone does with it.

## 1. The forms

| Form | Meaning |
| --- | --- |
| Entity | A subject whose identity persists through changes in its characteristics and relationships. |
| Value | Content whose identity is determined by its defining kind and canonical content. |
| Occurrence | A particular happening with an identity independent of any observation, description or report of it. |
| Kind | A classification defining the characteristics and relationships shared by its instances. |
| Relationship | A defined connection among subjects with named positions and rules governing what may occupy them. |
| Position | A named place within a relationship specifying how a participant contributes to its meaning and which kind may occupy it. |
| Proposition | Complete content capable of being true or false independently of whether anyone asserts, believes or desires it. |

A Kind answers what something is. A Position answers what part it plays in a particular Relationship. Two Positions can accept the same Kind and still mean different things. A Relationship specifies the connection. A Proposition identifies one complete application of it.

These distinctions serve different purposes. They do not divide an organization's subjects into seven mutually exclusive categories.

## 2. Identity

Every referent has a stable address. An address must continue to denote the same referent and must never be reassigned. Shared references preserve identity across descriptions. Different addresses alone do not establish that two real-world subjects are different.

**Entity.** Changing a characteristic does not create another Entity. Equal characteristics do not establish common identity.

**Value.** Two Values are the same exactly when their defining Kind and canonical content are the same. The Kind defines how content is normalized. A change of notation cannot change a Value. A change of defining Kind can change the meaning of identical text.

**Occurrence.** Two descriptions can concern one Occurrence. Two Occurrences can have identical descriptions. Keep the identity of the happening independent of participants, time, description and report count. A reference alone does not establish that the happening took place.

**Kind, Relationship and Position.** Their addresses identify meanings. A label can change without changing the meaning. A change to the meaning requires a new address. A Position belongs to exactly one Relationship. Its identity includes the part it plays, even when another Position accepts the same Kind.

**Proposition.** Identity follows from the Relationship and the referent at each named Position. Ordering the Positions differently preserves the Proposition. Exchanging two distinct referents between Positions changes it. Repeating the same description under another address cannot create different content. Preserve a shared address for equivalent content within an interchange graph.

## 3. Composition

A Relationship declares one or more Positions. Each Position specifies exactly one admissible Kind. A subject may belong to multiple Kinds. An instance of a narrower Kind must satisfy the requirements of every broader Kind it specializes.

A Proposition identifies exactly one Relationship and supplies exactly one admissible referent at every declared Position. It supplies no additional Positions. One referent may occupy several Positions. An incomplete application cannot serve as a Proposition.

A Proposition can itself occupy a Position accepting its Kind. This is how several uses of the same content share that content. Referencing a Proposition in another Proposition does not assert either one. The structural graph records what is being said and which referents are involved. No edge created by this construction alone licenses a claim of truth, occurrence, permission or obligation.

## 4. RDF representation

The vocabulary namespace is `https://w3id.org/ontok/core#`. The prefix `o:` denotes that namespace. Only the seven forms and five structural predicates defined here may use it. Domain names, including Position IRIs, belong in their own namespaces. The seven forms are named OWL classes. Each is also identified as a Kind so that a Position can accept it directly. RDF class membership expresses classification. A named domain Kind is declared as an instance of `o:Kind` and specializes a form through `rdfs:subClassOf`. The class and its use as a referent share its IRI.

| Subject | Predicate | Object | Count |
| --- | --- | --- | --- |
| Value | `o:valueKind` | The Kind determining equality, under Value | 1 |
| Value | `o:content` | Canonical lexical content as an XML Schema string | 1 |
| Relationship | `o:position` | A Position belonging to this Relationship | 1 or more |
| Position | `o:accepts` | An admissible Kind | 1 |
| Proposition | `o:relationship` | The Relationship being applied | 1 |
| Proposition | Each declared Position IRI | The referent in that Position | 1 per Position |

Use IRIs for the seven forms' instances. State the Value's membership in its defining Kind. A Position IRI serves directly as the predicate on the Proposition. No separate object is needed to connect the Position to its occupant. This preserves the entire connection even when more than two parties participate.

Keep structural predicates separate from Position IRIs. In the interchange graph a Proposition carries its classification, its Relationship and its Position edges. Labels, comments and definitions may annotate it. A Position predicate may occur only on a Proposition applying its owner. Classification follows explicit RDF types and the transitive subclass hierarchy. Use the same IRI for repeated references to one referent.

## 5. Conformance

The definitions above govern every representation. The accompanying OWL vocabulary declares the terms. The SHACL shapes check the structural requirements of the RDF representation, including positions supplied by domain definitions. Use SHACL Core and SHACL-SPARQL over the union of the vocabulary, the domain declarations and the data, without extra entailment. Keep the shapes graph separate.

A conforming exchange preserves identity and all named position bindings in both directions. A consumer must be able to recover the Relationship, its complete signature and the occupant of each Position from a Proposition, and find every Proposition in which a particular referent occupies a Position.

Graph validation cannot determine real-world co-reference, verify a domain's normalization method, enforce identifier permanence across independent histories or establish truth. Producers are responsible for stable references and canonical content. A successful validation establishes structural admissibility only.
