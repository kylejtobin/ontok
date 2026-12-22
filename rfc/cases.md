**[North Star](../docs/product/north-star.md) · [Principles](../docs/product/principles.md) · [Language](language.md) · [Responsibilities](../docs/product/responsibilities.md) · Cases**

# The Ontok Cases

Each case is a situation with a forced answer. The cases check the
[language](language.md). They are never where it is worked out.

An implementation conforms only by demonstrating these outcomes through
execution, without independently encoding the business rules. Each case is run
in every order its entries can arrive in.

## Forms

Every case takes the form of what it checks.

| Form | Given | Then |
|---|---|---|
| Definition | Declarations | Admitted, or rejected before any behavior |
| View | Entries | These answers |
| Change | Entries and a request | This change, or this request standing as denied |
| Automation | An established condition | This outstanding responsibility and the response that ends it |
| Translation | Reports | This one occurrence |

## The refund

**Form: View and Translation.**

A valid approval is defined once: an approval of the same request, by a person
holding the applicable authority at the time of approval, before release.

For request R7, authority is effective from 08:00 until 12:00. Approval occurs
at 09:00. Release occurs at 10:00. The report of the approval becomes available
at 11:00. A separate requirement says proof must be available before release.
The evidence is declared complete for the proof-at-release question only.

| Question | Forced answer | Distinction protected |
|---|---|---|
| Could the reviewer at 10:00 establish approval? | Undetermined at that boundary. | What is known at a boundary differs from what occurred. |
| Was the approval actually prior? | Yes, at the 11:00 boundary. | Occurrence time and effective time survive late reporting. |
| Was proof available before release? | No. That separate requirement was violated. | The release is still recorded accurately as a release. |
| Would an approval of R8 count? | No. | A matching Kind does not establish the same occupant. |
| What changes on a second report of the approval? | Two reports, one approval. Reports identifying different approvals stay distinct until reconciled. | The number of reports does not determine the number of occurrences. |
| What if the deadline is revised? | One definition is entered anew. Every use is established again under it, and each earlier finding is reproduced under the definition it named. | One meaning, shared, with a reproducible history. |

## The double release

**Form: Change.**

Entitlement E is outstanding and two participants are each given it. Each holds
its own authority to release it, and each enters a release of E.

| Given | Requests in order | Forced outcome |
|---|---|---|
| E is outstanding | Release A, then release B | A's change binds and E is released. At B's position E is no longer outstanding, so B stands as denied. |
| E is outstanding | Release B, then release A | B's change binds and E is released. At A's position E is no longer outstanding, so A stands as denied. |
| Either outcome above | Either request entered again | Its position and its original outcome are recovered. |

Exactly one transfer is ever intended, in every order and after any number of
repeated deliveries.

Entitlements E and F are outstanding. One participant releases both under one
continuing delegation.

| Given | Requests in order | Forced outcome |
|---|---|---|
| E and F are outstanding, the authority is current | Release of E, then release of F | Both bind. The two share the delegation's order, and the release of F binds the authority the release of E renewed. |

## The single origin

**Form: Change.**

No entitlement exists yet for request R7. Two participants each enter an
issuance of it.

| Given | Requests in order | Forced outcome |
|---|---|---|
| R7's entitlement has no origin | Issuance A, then issuance B | A originates the entitlement. B finds it originated and stands as denied. |
| R7's entitlement has no origin | Issuance B, then issuance A | B originates the entitlement. A finds it originated and stands as denied. |

One entitlement exists, in every order.

## The $60 and $40 invoice

**Form: Change.**

An obligation stands as owing $100. Each payment ends the obligation's current
condition.

| Given | Request | Forced outcome |
|---|---|---|
| Owing $100 | Payment of $60 | The change binds. Successor: owing $40. |
| Owing $40 | Payment of $40 | The change binds. Successor: settled, with no outstanding remainder. |
| Either payment bound | That payment delivered again, or reported a second time | One payment. The amount settled does not increase. |
| Owing $100 | Two independent payments of $50 with identical content | Two occurrences. Both bind and the obligation is settled. |
| Owing $100 | Payment of $110 | No such change can be constructed. The request stands as denied and the obligation is still owing $100. |

The two payments settle the obligation in either order. Replaying the record
establishes the same conditions.

## The failed refund

**Form: Automation.**

A customer holds an outstanding right to a refund. A refund ends that right's
current condition.

| Given | Forced outcome |
|---|---|
| The requester holds no authority to refund | The request stands as denied. No effect is intended. The right is still outstanding. |
| The refund binds and its performance definitively fails | The report ends the intended effect and establishes the successor right. |
| The refund binds, is performed, and the acknowledgment is lost | The effect is still outstanding. The repeated delivery recovers the original outcome from the performer. One transfer occurred. |
| The refund binds and its performance is established before the performer's response is recorded | The responsibility to respond is superseded and ends. Nothing remains outstanding. |
| The refund binds and the outcome of performance is unknown | The effect is still outstanding. A second refund request stands as denied, because the right is no longer outstanding. |

## The revoked delegation

**Form: Change.**

A participant holds a delegated authority. One request exercises it and another
revokes it. Each identifies the delegation.

| Given | Requests in order | Forced outcome |
|---|---|---|
| The authority is current | Revocation, then exercise | The revocation ends the authority. The exercise stands as denied. |
| The authority is current | Exercise, then revocation | The exercise binds and renews the authority. The revocation ends the renewed authority. Every later exercise stands as denied. |

The exercise that bound stays in history after the revocation.

## The unbounded definition

**Form: Definition.**

| Given | Forced outcome |
|---|---|
| An amount defined as any existing amount plus $1 | Rejected as a definition, before any evaluation. Each step produces a new Value without end. |
| A total defined over a fixed set of payments | Admitted. It terminates at its declared base case. |

## Historical reproducibility

**Form: View.**

| Given | Forced outcome |
|---|---|
| Any finding, then further entries and revised definitions | The finding is established again, unchanged, at its original boundary and under the definitions it named. |

## Minimality

Each of the seven forms keeps apart two things that a case above requires to be
kept apart. Removing the form removes the distinction. Reintroducing its
meaning under another name counts as restoring it.

| Form | Without it | Case |
|---|---|---|
| Entity | Owing $100 and owing $40 are not conditions of one obligation. | The invoice |
| Value | $60 and $40 do not amount to $100 by their content alone. | The invoice |
| Occurrence | Two reports of an approval are two approvals. | The refund |
| Kind | A payment can stand where an approval is required. | The refund |
| Relationship | Valid approval cannot be defined once and used in a question, a requirement and a finding. | The refund |
| Position | An approval of R8 counts for R7, because nothing says which request it is an approval of. | The refund |
| Proposition | A statement that is required and the same statement asserted are two unrelated things. | The refund |

## The event model

**Form: Definition.**

This case is the acceptance criterion for behavior. It is demonstrated by
declaring one organization's work in Ontok. It holds when all of the following
are constructed from the seven forms alone:

- every View, Change, Automation and Translation in that work, each as a
  Relationship with named Positions
- every dependency between them, following only from the occupants they share
- the workflow, in which every order of occurrences the declarations permit is a
  correct one
- for each rule fixed in the [language](language.md) and in
  [Responsibilities](../docs/product/responsibilities.md), one construction that
  is rejected for breaking it

An element that needs an eighth form is a defect in the language. A gap in the
organization's own declarations is a defect in that model and is corrected
there.
