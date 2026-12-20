# Ontok · The seven primitives

**Draft · Normative specification**

Ontok gives an organization a shared language for knowledge and work. This document defines the forms that make a proposition addressable before anyone uses it. A question, an answer and a claim of truth have different consequences even when they concern the same content.

## 1. The forms

| Form | Meaning |
| --- | --- |
| Entity | A subject whose identity persists through changes in its characteristics and relationships. |
| Value | Content whose identity is determined by its defining kind and canonical content. |
| Occurrence | A particular happening with an identity independent of any observation, description or report of it. |
| Kind | A classification defining the characteristics and relationships shared by its instances. |
| Relationship | A Kind of Proposition whose named Positions specify a connection among subjects. |
| Position | A named place within a Relationship specifying how a participant contributes to its meaning and which Kind may occupy it. |
| Proposition | Complete content capable of being true or false independently of whether anyone asserts, believes or desires it. |

A Kind identifies what its instances share. A Position identifies the part a referent plays. Two Positions may accept the same Kind and still have different meanings. A Relationship defines the connection. Each complete application of that Relationship is one Proposition.

## 2. Composition and narrowing

### 2.1 The defining Relationship

A defining Relationship declares one or more Positions. Each Position has one owner and accepts one Kind. A Proposition supplies exactly one referent of the accepted Kind at every declared Position and supplies no additional Positions. The same referent may occupy several Positions.

A Relationship can itself be the Kind accepted by a Position. A report concerning an approval can thereby require an approval as its subject. A payment involving the same people cannot fill that Position. Reusing a Proposition as a referent does not assert its truth.

Nesting is finite. A Proposition cannot contain itself directly or through other Propositions. Several Propositions can share the same nested Proposition. Cycles between the entities described by propositions are independent of cycles in the construction of content.

### 2.2 A question by narrowing

A narrower Relationship inherits its parent's entire signature and fixes at least one previously open Position to an admissible referent. It does not add, remove, retype or rebind Positions. At least one Position remains open. Each narrowing has one parent. A chain of narrowings leads to exactly one defining Relationship.

A pattern is a use of a Relationship with open Positions. The defining Relationship leaves all of them open. Fixing the request to R7 leaves the approver open. Supplying every occupant gives a Proposition. An incomplete Proposition is never a question.

An answer is a complete Proposition of the defining Relationship agreeing with every fixed Position in the chain. Return the occupants of the requested open Positions. Evaluate membership by these bindings even if the Proposition was described before the narrower Relationship was defined. An explicit classification under a narrower Relationship must agree with its bindings. Applying several compatible classifications cannot change identity.

A match identifies candidate content. It supplies no evidence by itself that the content is true. No match in an exchange means only that the exchange contains no matching Proposition.

## 3. Identity

The addresses of Entities, Occurrences, Kinds, Relationships and Positions are stable IRIs. Their producers must preserve their meanings and never recycle them. A changed description does not create a new Entity. Two Occurrences can have identical descriptions, and two reports can concern one Occurrence. Distinct addresses alone do not settle real-world identity.

A change to the meaning or signature of a Relationship, a Position, or the equality rules of a Kind requires a new address. Labels and order have no such effect. A new narrowing leaves the parent's meaning intact.

### 3.1 Canonical interchange addresses

Use the following addresses for Values and Propositions on interchange. Local aliases must be resolved before interchange. The IRI prefix `https://w3id.org/ontok/id/` is reserved for these addresses.

Let H be the 64 lowercase hexadecimal digits of SHA-256 over the UTF-8 encoding of its argument, without a byte-order mark. Use absolute expanded IRI strings exactly as given, without escaping, case folding or Unicode normalization during hashing. In the formulas, + concatenates strings and SPACE is one U+0020. An IRI cannot contain a literal space, so the first space unambiguously separates the two inputs. All punctuation in quotation marks is literal.

**Value.** The defining Kind determines how to obtain the canonical lexical content. Use that exact string, including any spaces.

```text
"https://w3id.org/ontok/id/v/" + H(kindIRI + SPACE + content)
```

**Proposition.** Resolve the occupants first, from the inside out. Let depth be one plus the greatest depth of any Proposition occupying a Position, or one when none do. Write it in decimal without leading zeros. Use the defining Relationship R, regardless of the narrowings the Proposition satisfies.

```text
"https://w3id.org/ontok/id/p/" + depth + "/" + H(R)
    followed by "/" + H(positionIRI + SPACE + occupantIRI) for each Position
```

Order those components by the expanded Position IRIs in ascending Unicode code point order. Every Position occurs exactly once. The address has one fixed-width component per binding. This lets a validator check completeness, membership and order without relying on the order of RDF triples or aggregate concatenation. Depth is derived entirely from the occupants. Every step into a nested Proposition strictly decreases it.

Two producers that share the defining IRIs, referent identities and canonical lexical content obtain the same addresses independently. Merging their graphs preserves one copy of each shared statement. This guarantee assumes consistent definitions and identity assignments. A conflicting definition or two distinct contents at one address is an error. Never infer the identity of two people or happenings solely from matching descriptions.

## 4. RDF representation

The prefix `o:` denotes `https://w3id.org/ontok/core#`. Reserve it for the seven classes and four predicates below. Domain identifiers belong to their own namespaces. The primitive forms are OWL classes and Kinds. A Relationship is a Kind. Use `rdf:type` for classification and `rdfs:subClassOf` for specialization.

| Subject | Predicate | Object | Count |
| --- | --- | --- | --- |
| Value | `o:valueKind` | Defining Kind under Value | 1 |
| Value | `o:content` | Canonical string | 1 |
| Defining Relationship | `o:position` | Position owned by this Relationship | 1 or more |
| Position | `o:accepts` | Accepted Kind | 1 |
| Narrower Relationship | Inherited Position IRI | Newly fixed occupant | 1 per newly fixed Position |
| Proposition | Position IRI | Occupant | 1 per Position |

All instances use IRIs. Declare every domain class in a classification chain as a Kind or a Relationship, including intervening classes. Each chain must terminate in a primitive form. The hierarchy is acyclic. A value must instantiate its defining Kind. Declare each domain Relationship as an instance of `o:Relationship` with one direct superclass, either `o:Proposition` or another Relationship. Only Relationships can specialize Proposition.

A Relationship IRI serves as a class of Propositions and as a subject of signature declarations. A Proposition's type identifies its applied Relationship. Follow the superclass chain to recover the signature. A Proposition may also have additional compatible types. The Position IRI itself is the predicate. On a narrower Relationship it specifies a restriction. On a Proposition it supplies a referent. On any other subject its use is invalid.

Restriction matching in §2 is part of interpretation, independent of whether an RDF reasoner materializes narrower types.

### 4.1 Graph closure

These requirements apply to every triple in the exchange, including descriptions of subjects that never occupy a Position.

- Every object of `rdf:type` must be a declared Kind. This includes Relationships through their specialization of Kind.
- The only permitted predicates are `rdf:type`, `rdfs:subClassOf`, the four structural predicates `o:valueKind`, `o:content`, `o:position` and `o:accepts`, the annotations `rdfs:label`, `rdfs:comment` and `skos:definition`, and declared Positions used in an application or narrowing of their owning Relationship.

Only exact triples in the [authoritative vocabulary](../ontology/primitives.ttl) are exempt from these two requirements. Compare the subject, predicate and object by RDF term identity. No namespace, subject or asserted type grants an exemption to another triple. This includes additional statements about the ontology header and the vocabulary's own terms.

## 5. Conformance

Use SHACL Core and SHACL-SPARQL on the union of the vocabulary, domain declarations and instance data. Keep the shapes graph separate and use no extra inference. Identity checks apply to the interchange form. Producers are responsible for stable identifiers, lexical normalization and real-world co-reference.

A conforming exchange preserves the seven distinctions, the signature, each named binding and the membership of complete Propositions in narrower Relationships. The normative graphs below test these obligations independently of any application, implementation or execution model.

## 6. Conformance graphs

### 6.1 Asking who approved R7

The defining Relationship is `x:Approval`. It has two Positions, `x:request` and `x:approver`. The narrower Relationship `x:ForR7` fixes the request. It leaves the approver open. A report can require an approval, or specifically an approval for R7.

The following query returns each matching Proposition and its approver. It works on the original data, on an explicit classification under the narrower Relationship and on their union. It checks every inherited restriction. Merely defining the question creates no answers.

```sparql
PREFIX o: <https://w3id.org/ontok/core#>
PREFIX x: <https://example.org/>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>

SELECT DISTINCT ?proposition ?approver WHERE {
    x:ForR7 rdfs:subClassOf* ?root .
    ?root rdfs:subClassOf o:Proposition .
    ?proposition a/rdfs:subClassOf* ?root ; x:approver ?approver .
    FILTER NOT EXISTS {
        x:ForR7 rdfs:subClassOf* ?restriction .
        ?root o:position ?slot .
        ?restriction ?slot ?required .
        FILTER NOT EXISTS { ?proposition ?slot ?required }
    }
}
```

### 6.2 Reading the test data

The following TriG dataset is part of this specification. Its default graph holds the manifest. For each case, combine exactly its `t:input` graphs with the vocabulary and validate that union. Never combine all test graphs indiscriminately. The `t:` namespace belongs only to the manifest.

- `t:conforms true` requires a conforming graph.
- `t:reject` requires nonconformance and a validation result naming the specified SPARQL constraint or SHACL component. Additional findings do not excuse a missing expected finding.
- `t:answers true` also requires the exact set of pairs specified by `t:row` from the query above. No rows means the empty set.

The prefixes ending in a bare colon in the data stand for full canonical IRIs. They are literal test vectors, including deliberately malformed addresses in negative cases. The two producer cases and the merged case share one Value and one approval. Different ordering and additional classifications preserve their addresses. In the repeated reports case two separate happenings concern the same nested content.

```trig
@prefix o: <https://w3id.org/ontok/core#> .
@prefix x: <https://example.org/> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix dct: <http://purl.org/dc/terms/> .
@prefix t: <https://example.org/test/> .
@prefix s: <https://w3id.org/ontok/core/shapes#> .
@prefix sh: <http://www.w3.org/ns/shacl#> .

# Canonical addresses and deliberately altered test inputs
@prefix a7: <https://w3id.org/ontok/id/p/1/c767ec0346ac0c4d7dedef3f497031c48a2ef51b487f74f06ed6a14d6aca7e70/6607c0e503884776364879274b147ad31b80f1629a84420ad1e0a04de92c33ec/f8e46f9001f1399391837f7de5cc44add5f4f2bde4a02a24eb894059a302c529> .
@prefix a8: <https://w3id.org/ontok/id/p/1/c767ec0346ac0c4d7dedef3f497031c48a2ef51b487f74f06ed6a14d6aca7e70/727581ccdca2ae1f85a4a71ec03a1fb51b53c15e9d3121836b05db0190a15daa/b4e9cd19becaccf520dc35d06b8af857fd751b0911c9fb7b211848b3cbd1acbc> .
@prefix r7: <https://w3id.org/ontok/id/p/2/f1ac959a1da89b384925b97d5ac50f9c35bc98313d1e0bb3b8fddf2c28ccd30f/9dea5ac0997bd8bef669f103d18738af630f79163d39f9b8245432fbcdcf35f6> .
@prefix r8: <https://w3id.org/ontok/id/p/2/f1ac959a1da89b384925b97d5ac50f9c35bc98313d1e0bb3b8fddf2c28ccd30f/8b839bcb47b1ad6c882a45ce6b73418bf06440d8d1dd1184615183dd0e33309e> .
@prefix cash: <https://w3id.org/ontok/id/v/6ecf67ef59deaf31df478acbc879955932e1a65f8d118d03d7fd5f6b65bf3fd5> .
@prefix units: <https://w3id.org/ontok/id/v/cb37be1d2689e6599781c0a93d35a09021d5b9c41cb095aa893b21a2cc0249b5> .
@prefix pay: <https://w3id.org/ontok/id/p/1/c8646667a274433d37b5b93ebd35c2cf82809caa26c7c82fc1e709a7c032b851/ce9d5d1a0e03b5989120c92f81558bc4a6d9e8294bde8f7344c979f9e4650cf7/3489a396a9ba8e76e9f9d3e33024a4512c8ad372f222bf417b60dc46eb53bcf4> .
@prefix rp: <https://w3id.org/ontok/id/p/2/f1ac959a1da89b384925b97d5ac50f9c35bc98313d1e0bb3b8fddf2c28ccd30f/95f0ec0241a9f6619233fb091654293eef613cbdccedd23b5ac5a430905ba613> .
@prefix deep: <https://w3id.org/ontok/id/p/3/880b004b284b4268e37a979bbbc31679e9d1a39e33833bf4e441a7f13a31700a/ed750c4d6ec6760d2abd58aa5d71840205b93f7c03fd2a84e815931b2921d7f6> .
@prefix unicode: <https://w3id.org/ontok/id/v/afdd4bdbdf7b55e61e88cb3350d863358a233b538e99bda942fb641de8bf8e30> .
@prefix tooDeep: <https://w3id.org/ontok/id/p/2/c767ec0346ac0c4d7dedef3f497031c48a2ef51b487f74f06ed6a14d6aca7e70/6607c0e503884776364879274b147ad31b80f1629a84420ad1e0a04de92c33ec/f8e46f9001f1399391837f7de5cc44add5f4f2bde4a02a24eb894059a302c529> .
@prefix unsorted: <https://w3id.org/ontok/id/p/1/c767ec0346ac0c4d7dedef3f497031c48a2ef51b487f74f06ed6a14d6aca7e70/f8e46f9001f1399391837f7de5cc44add5f4f2bde4a02a24eb894059a302c529/6607c0e503884776364879274b147ad31b80f1629a84420ad1e0a04de92c33ec> .
@prefix extra: <https://w3id.org/ontok/id/p/1/c767ec0346ac0c4d7dedef3f497031c48a2ef51b487f74f06ed6a14d6aca7e70/6607c0e503884776364879274b147ad31b80f1629a84420ad1e0a04de92c33ec/f8e46f9001f1399391837f7de5cc44add5f4f2bde4a02a24eb894059a302c529/c8dee78f8c7b466c881847accc196998bad00e2b96c5ef913dfbe454d3807c96> .
@prefix ab: <https://w3id.org/ontok/id/p/1/952778619f777faa2b3d8df18ee665f826000872fd7ae9892577d7a121700c5b/35eeefb3ab948db3b5111f6c19703c73a01af91247aa570a7068b2d947d8b247/0861305116c756db55fd2a61d2133194b018aadc0ec998fe2f5ad0a73b73fb22> .
@prefix ba: <https://w3id.org/ontok/id/p/1/952778619f777faa2b3d8df18ee665f826000872fd7ae9892577d7a121700c5b/e44f07110fa3422d83c1eefa25c01caf10e9b08c6bc363a877b5eb02ae6e39cf/34b388612f1a1edabf5c6fac1a3c4e9bc96c6693ad9afe11815edaf6d9013f05> .
@prefix aa: <https://w3id.org/ontok/id/p/1/952778619f777faa2b3d8df18ee665f826000872fd7ae9892577d7a121700c5b/35eeefb3ab948db3b5111f6c19703c73a01af91247aa570a7068b2d947d8b247/34b388612f1a1edabf5c6fac1a3c4e9bc96c6693ad9afe11815edaf6d9013f05> .
@prefix first: <https://w3id.org/ontok/id/p/2/d2f30cbf9010d7e3c7d9232c5783ee0e3ab70ed7c5ff7495a77b3bea075ad6aa/8d9cc41d164895cd9e8a9b7dd34a455d08c02ce0515749e8ad109e84daf2b7fe/7c48a1d7a5238aeb92b79e4b77e12d5b58556d83ff379eefd4ee997acd50c164/2096b5024dea88a748640dcacafbc51d1e4cce66be968d50079f1cdc6401a878> .
@prefix second: <https://w3id.org/ontok/id/p/2/d2f30cbf9010d7e3c7d9232c5783ee0e3ab70ed7c5ff7495a77b3bea075ad6aa/8d9cc41d164895cd9e8a9b7dd34a455d08c02ce0515749e8ad109e84daf2b7fe/ea87647d9d701231fe97d20592a4652fa7b76353f2ed4473b011172e41103cad/2096b5024dea88a748640dcacafbc51d1e4cce66be968d50079f1cdc6401a878> .

# Independent expectations
t:complete t:input t:signature, t:one ;
    t:conforms true .
t:orderIndependent t:input t:signature, t:ordered ;
    t:conforms true .
t:narrowingWithoutAnswers t:input t:signature, t:question ;
    t:conforms true ; t:answers true .
t:openQuestion t:input t:signature, t:question, t:one, t:two ;
    t:conforms true ; t:answers true ; t:row [ t:proposition a7: ; t:approver x:A ] .
t:explicitAnswer t:input t:signature, t:question, t:classified, t:two ;
    t:conforms true ; t:answers true ; t:row [ t:proposition a7: ; t:approver x:A ] .
t:firstProducer t:input t:signature, t:one, t:money, t:firstValue, t:payment ;
    t:conforms true .
t:secondProducer t:input t:signature, t:question, t:classified, t:money, t:otherValue, t:payment ;
    t:conforms true ; t:answers true ; t:row [ t:proposition a7: ; t:approver x:A ] .
t:merged t:input t:signature, t:one, t:money, t:firstValue, t:payment, t:question, t:classified, t:otherValue ;
    t:conforms true ; t:answers true ; t:row [ t:proposition a7: ; t:approver x:A ] .
t:reportOfApproval t:input t:signature, t:one, t:reports, t:nested ;
    t:conforms true .
t:reportOfMatchedApproval t:input t:signature, t:one, t:question, t:onlyR7, t:nested ;
    t:conforms true .
t:nestedAgain t:input t:signature, t:one, t:reports, t:nested, t:reference, t:deep ;
    t:conforms true .
t:paymentInReport t:input t:signature, t:money, t:firstValue, t:payment, t:reports, t:paymentInReport ;
    t:reject s:Admissible .
t:wrongRequestInReport t:input t:signature, t:two, t:question, t:onlyR7, t:wrongRequestInReport ;
    t:reject s:Admissible .
t:wrongNarrowing t:input t:signature, t:two, t:question, t:wrongNarrowing ;
    t:reject s:Restriction .
t:partialProposition t:input t:signature, t:partialProposition ;
    t:reject s:Complete .
t:unboundNarrowing t:input t:signature, t:unboundNarrowing ;
    t:reject s:Narrowing .
t:closedNarrowing t:input t:signature, t:closedNarrowing ;
    t:reject s:Narrowing .
t:widening t:input t:signature, t:question, t:widening ;
    t:reject s:OwnSignature .
t:badRestriction t:input t:signature, t:badRestriction ;
    t:reject s:Admissible .
t:extraRestriction t:input t:signature, t:question, t:extraRestriction ;
    t:reject s:SignatureOnly .
t:bareProposition t:input t:bareProposition ;
    t:reject s:OneRoot .
t:addedRole t:input t:signature, t:one, t:addedRole ;
    t:reject s:Closed .
t:twoFillers t:input t:signature, t:one, t:twoFillers ;
    t:reject s:OneOccupant .
t:wrongKind t:input t:signature, t:wrongKind ;
    t:reject s:Admissible .
t:orphanRole t:input t:signature, t:orphanRole ;
    t:reject s:Owner .
t:emptySignature t:input t:emptySignature ;
    t:reject s:OwnSignature .
t:sharedOwner t:input t:signature, t:sharedOwner ;
    t:reject sh:MaxCountConstraintComponent .
t:missingOwner t:input t:missingOwner ;
    t:reject sh:MinCountConstraintComponent .
t:unknownCore t:input t:unknownCore ;
    t:reject s:ReservedTerm .
t:retiredPredicate t:input t:signature, t:one, t:retiredPredicate ;
    t:reject s:ReservedTerm .
t:undeclaredLeaf t:input t:signature, t:one, t:undeclaredLeaf ;
    t:reject sh:ClassConstraintComponent .
t:undeclaredBridge t:input t:signature, t:one, t:undeclaredBridge ;
    t:reject sh:ClassConstraintComponent .
t:nonRelationship t:input t:nonRelationship ;
    t:reject s:PropositionKind .
t:kindCycle t:input t:signature, t:kindCycle ;
    t:reject s:KindCycle .
t:unsignedKind t:input t:unsignedKind ;
    t:reject s:GroundedKind .
t:anonymousEntity t:input t:anonymousEntity ;
    t:reject sh:NodeKindConstraintComponent .
t:anonymousOccurrence t:input t:anonymousOccurrence ;
    t:reject sh:NodeKindConstraintComponent .
t:oneAddress t:input t:signature, t:one, t:oneAddress ;
    t:reject s:AddressForm .
t:forgedValue t:input t:money, t:forgedValue ;
    t:reject s:ValueAddress .
t:wrongValueKind t:input t:money, t:wrongValueKind ;
    t:reject s:DefiningKind .
t:otherUnit t:input t:money, t:firstValue, t:otherUnit ;
    t:conforms true .
t:typedString t:input t:money, t:typedString ;
    t:reject sh:DatatypeConstraintComponent .
t:alteredContent t:input t:money, t:alteredContent ;
    t:reject s:ValueAddress .
t:unicodeValue t:input t:unicodeValue ;
    t:conforms true .
t:selfReference t:input t:reference, t:selfReference ;
    t:reject s:Acyclic .
t:indirectCycle t:input t:reference, t:indirectCycle ;
    t:reject s:Acyclic .
t:wrongDepth t:input t:signature, t:wrongDepth ;
    t:reject s:Depth .
t:reorderedTokens t:input t:signature, t:reorderedTokens ;
    t:reject s:ComponentOrder .
t:extraToken t:input t:signature, t:extraToken ;
    t:reject s:ComponentCount .
t:differentOccupant t:input t:signature, t:differentOccupant ;
    t:reject s:Component .
t:swapped t:input t:signature, t:exchange, t:swapped ;
    t:conforms true .
t:sharedReferent t:input t:signature, t:exchange, t:sharedReferent ;
    t:conforms true .
t:repeatedReports t:input t:signature, t:one, t:trace, t:restrict, t:byB, t:repeatedReports ;
    t:conforms true .
t:inheritedConflict t:input t:signature, t:one, t:two, t:trace, t:restrict, t:byB, t:inheritedConflict ;
    t:reject s:Rebinding .
t:mismatchedChain t:input t:signature, t:one, t:two, t:trace, t:restrict, t:byB, t:mismatchedChain ;
    t:reject s:Restriction .
t:multipleRoots t:input t:signature, t:one, t:exchange, t:multipleRoots ;
    t:reject s:OneRoot .
t:foreignPosition t:input t:signature, t:one, t:reports, t:foreignPosition ;
    t:reject s:Owner .
t:unknownProperty t:input t:signature, t:unknownProperty ;
    t:reject s:ReservedTerm .
t:unknownExtraKind t:input t:signature, t:one, t:unknownExtraKind ;
    t:reject s:DeclaredType .
t:undeclaredType t:input t:signature, t:undeclaredType ;
    t:reject s:DeclaredType .
t:bareTriple t:input t:signature, t:bareTriple ;
    t:reject s:ClosedGraph .
t:selfDeclaredOntology t:input t:signature, t:selfDeclaredOntology ;
    t:reject s:ClosedGraph .
t:arbitraryOWLType t:input t:arbitraryOWLType ;
    t:reject s:DeclaredType .
t:coreTermPredicate t:input t:coreTermPredicate ;
    t:reject s:ClosedGraph .
t:headerPredicate t:input t:headerPredicate ;
    t:reject s:ClosedGraph .
t:reservedRole t:input t:reservedRole ;
    t:reject s:DomainName .
t:reservedAddress t:input t:reservedAddress ;
    t:reject s:ReservedAddress .
t:missingAcceptedKind t:input t:missingAcceptedKind ;
    t:reject sh:MinCountConstraintComponent .
t:duplicateClassification t:input t:signature, t:one, t:question, t:duplicateClassification ;
    t:conforms true ; t:answers true ; t:row [ t:proposition a7: ; t:approver x:A ] .
t:missingItemKind t:input t:missingItemKind ;
    t:reject sh:ClassConstraintComponent .
t:twoValueKinds t:input t:money, t:firstValue, t:twoValueKinds ;
    t:reject sh:MaxCountConstraintComponent .
t:noMatch t:input t:signature, t:two, t:question ;
    t:conforms true ; t:answers true .

# Named input graphs

t:signature {
    x:Person a o:Kind ; rdfs:subClassOf o:Entity .
    x:Employee a o:Kind ; rdfs:subClassOf x:Person .
    x:Request a o:Kind ; rdfs:subClassOf o:Entity .
    x:A a x:Employee .
    x:B a x:Person .
    x:R7 a x:Request .
    x:R8 a x:Request .
    x:Approval a o:Relationship ; rdfs:subClassOf o:Proposition ;
        o:position x:approver, x:request .
    x:approver a o:Position ; o:accepts x:Person .
    x:request a o:Position ; o:accepts x:Request .
}

t:question {
    x:ForR7 a o:Relationship ; rdfs:subClassOf x:Approval ; x:request x:R7 .
}

t:one {
    a7: a x:Approval ; x:approver x:A ; x:request x:R7 .
}

t:two {
    a8: a x:Approval ; x:approver x:B ; x:request x:R8 .
}

t:ordered {
    a7: x:request x:R7 ; x:approver x:A ; a x:Approval .
}

t:classified {
    a7: a x:ForR7 ; x:request x:R7 ; x:approver x:A .
}

t:reports {
    x:Report a o:Relationship ; rdfs:subClassOf o:Proposition ; o:position x:about .
    x:about a o:Position ; o:accepts x:Approval .
}

t:onlyR7 {
    x:Report a o:Relationship ; rdfs:subClassOf o:Proposition ; o:position x:about .
    x:about a o:Position ; o:accepts x:ForR7 .
}

t:nested {
    r7: a x:Report ; x:about a7: .
}

t:money {
    x:USD a o:Kind ; rdfs:subClassOf o:Value .
}

t:firstValue {
    cash: a x:USD ; o:valueKind x:USD ; o:content "100" .
}

t:otherValue {
    cash: o:content "100" ; o:valueKind x:USD ; a x:USD .
}

t:payment {
    x:Pays a o:Relationship ; rdfs:subClassOf o:Proposition ; o:position x:party, x:amount .
    x:party a o:Position ; o:accepts x:Person .
    x:amount a o:Position ; o:accepts x:USD .
    pay: a x:Pays ; x:party x:A ; x:amount cash: .
}

t:reference {
    x:Reference a o:Relationship ; rdfs:subClassOf o:Proposition ; o:position x:ref .
    x:ref a o:Position ; o:accepts o:Proposition .
}

t:deep {
    deep: a x:Reference ; x:ref r7: .
}

t:paymentInReport {
    rp: a x:Report ; x:about pay: .
}

t:wrongRequestInReport {
    r8: a x:Report ; x:about a8: .
}

t:wrongNarrowing {
    a8: a x:ForR7 .
}

t:partialProposition {
    a7: a x:Approval ; x:request x:R7 .
}

t:unboundNarrowing {
    x:Empty a o:Relationship ; rdfs:subClassOf x:Approval .
}

t:closedNarrowing {
    x:Full a o:Relationship ; rdfs:subClassOf x:Approval ; x:request x:R7 ; x:approver x:A .
}

t:widening {
    x:ForR7 o:position x:extra . x:extra a o:Position ; o:accepts o:Entity .
}

t:badRestriction {
    x:Wrong a o:Relationship ; rdfs:subClassOf x:Approval ; x:request x:B .
}

t:extraRestriction {
    x:ForR7 x:other x:A .
}

t:bareProposition {
    a7: a o:Proposition .
}

t:addedRole {
    a7: x:extra x:B .
}

t:twoFillers {
    a7: x:approver x:B .
}

t:wrongKind {
    a7: a x:Approval ; x:approver x:R8 ; x:request x:R7 .
}

t:orphanRole {
    x:R7 x:approver x:A .
}

t:emptySignature {
    x:Empty a o:Relationship ; rdfs:subClassOf o:Proposition .
}

t:sharedOwner {
    x:Also a o:Relationship ; rdfs:subClassOf o:Proposition ; o:position x:request .
}

t:missingOwner {
    x:lost a o:Position ; o:accepts o:Entity .
}

t:unknownCore {
    x:Z a o:Enttiy .
}

t:retiredPredicate {
    a7: o:relationship x:Approval .
}

t:undeclaredLeaf {
    x:Unlisted rdfs:subClassOf x:Person . x:A a x:Unlisted .
}

t:undeclaredBridge {
    x:Contractor a o:Kind ; rdfs:subClassOf x:Unlisted . x:Unlisted rdfs:subClassOf x:Person . x:A a x:Contractor .
}

t:nonRelationship {
    x:Bogus a o:Kind ; rdfs:subClassOf o:Proposition .
}

t:kindCycle {
    x:Person rdfs:subClassOf x:Employee .
}

t:unsignedKind {
    x:Unknown a o:Kind .
}

t:anonymousEntity {
    [] a o:Entity .
}

t:anonymousOccurrence {
    [] a o:Occurrence .
}

t:oneAddress {
    x:Another a x:Approval ; x:approver x:A ; x:request x:R7 .
}

t:forgedValue {
    x:Local a x:USD ; o:valueKind x:USD ; o:content "100" .
}

t:wrongValueKind {
    cash: a x:USD ; o:valueKind o:Entity ; o:content "100" .
}

t:otherUnit {
    x:Units a o:Kind ; rdfs:subClassOf o:Value . units: a x:Units ; o:valueKind x:Units ; o:content "100" .
}

t:typedString {
    cash: a x:USD ; o:valueKind x:USD ; o:content 100 .
}

t:alteredContent {
    cash: a x:USD ; o:valueKind x:USD ; o:content "101" .
}

t:unicodeValue {
    x:Text a o:Kind ; rdfs:subClassOf o:Value . unicode: a x:Text ; o:valueKind x:Text ; o:content "A / café 北" .
}

t:selfReference {
    a7: a x:Reference ; x:ref a7: .
}

t:indirectCycle {
    a7: a x:Reference ; x:ref r7: . r7: a x:Reference ; x:ref a7: .
}

t:wrongDepth {
    tooDeep: a x:Approval ; x:approver x:A ; x:request x:R7 .
}

t:reorderedTokens {
    unsorted: a x:Approval ; x:approver x:A ; x:request x:R7 .
}

t:extraToken {
    extra: a x:Approval ; x:approver x:A ; x:request x:R7 .
}

t:differentOccupant {
    a7: a x:Approval ; x:approver x:B ; x:request x:R7 .
}

t:exchange {
    x:Link a o:Relationship ; rdfs:subClassOf o:Proposition ; o:position x:left, x:right .
    x:left a o:Position ; o:accepts x:Person .
    x:right a o:Position ; o:accepts x:Person .
}

t:swapped {
    ab: a x:Link ; x:left x:A ; x:right x:B . ba: a x:Link ; x:left x:B ; x:right x:A .
}

t:sharedReferent {
    aa: a x:Link ; x:left x:A ; x:right x:A .
}

t:trace {
    x:Trace a o:Relationship ; rdfs:subClassOf o:Proposition ; o:position x:who, x:what, x:which .
    x:who a o:Position ; o:accepts x:Person .
    x:what a o:Position ; o:accepts x:Approval .
    x:which a o:Position ; o:accepts o:Occurrence .
    x:E1 a o:Occurrence . x:E2 a o:Occurrence .
}

t:restrict {
    x:ForApproval a o:Relationship ; rdfs:subClassOf x:Trace ; x:what a7: .
}

t:byB {
    x:ByB a o:Relationship ; rdfs:subClassOf x:ForApproval ; x:who x:B .
}

t:repeatedReports {
    first: a x:ByB ; x:who x:B ; x:what a7: ; x:which x:E1 . second: a x:Trace ; x:who x:B ; x:what a7: ; x:which x:E2 .
}

t:inheritedConflict {
    x:ByB x:what a8: .
}

t:mismatchedChain {
    first: a x:ByB ; x:who x:B ; x:what a8: ; x:which x:E1 .
}

t:multipleRoots {
    a7: a x:Link .
}

t:foreignPosition {
    a7: x:about a7: .
}

t:unknownProperty {
    x:Y o:madeUp x:B .
}

t:unknownExtraKind {
    x:A a x:Undeclared .
}

t:undeclaredType {
    x:Z a x:Nothing .
}

t:bareTriple {
    x:A x:approved x:R7 .
}

t:selfDeclaredOntology {
    x:A a owl:Ontology ; x:approved x:R7 .
}

t:arbitraryOWLType {
    x:Z a owl:Class .
}

t:coreTermPredicate {
    o:valueKind rdfs:range o:Entity .
}

t:headerPredicate {
    <https://w3id.org/ontok/core> dct:title "Ontok · The seven primitives" .
}

t:reservedRole {
    o:content a o:Position ; o:accepts o:Entity . x:R a o:Relationship ; rdfs:subClassOf o:Proposition ; o:position o:content .
}

t:reservedAddress {
    <https://w3id.org/ontok/id/p/malformed> a o:Entity .
}

t:missingAcceptedKind {
    x:Incomplete a o:Relationship ; rdfs:subClassOf o:Proposition ; o:position x:q . x:q a o:Position .
}

t:duplicateClassification {
    a7: a x:ForR7, x:Approval .
}

t:missingItemKind {
    x:missing a o:Position ; o:accepts x:Unknown . x:N a o:Relationship ; rdfs:subClassOf o:Proposition ; o:position x:missing .
}

t:twoValueKinds {
    cash: o:valueKind o:Value .
}
```
