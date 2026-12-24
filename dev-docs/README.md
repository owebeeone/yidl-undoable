# Developer Documents

- [Specialized/cache integration](SpecializedAccessorIntegration.md): normal decorator, shipped builder, regression matrix and publication boundary.
- [Builder-cache probe](SpecializedAccessorCacheProbe.md): bounded cold/warm/fresh-process measurements.
- [Field-name collision findings](FieldNameCollisionFindings.md): seven field names that fail or return wrong data, their causes, and where each could be fixed. Nothing fixed.
- [End-user documentation specification](documentation/Specification.md) and [independent review](documentation/AdversarialReview.md).

- [Specialized accessor experiment](SpecializedAccessorExperiment.md): opt-in
  field-specific facade bodies, semantic parity and paired timing results.

- [Undoable design](UndoableDesign.md): proposed API, field policies, sparse
  storage, nested-object visibility, failure contracts, generation architecture,
  and implementation checks.
- [Current checkpoint](CurrentProgramCheckpoint.md): review object, verdicts,
  implementation boundary, and next action.
- [Experiment ledger](ExperimentLedger.md): elapsed time, measured token usage,
  estimated API-equivalent cost, and quality evidence.

Verbatim design and runtime review reports and merged remediation plans are
filed here under the `UndoableDesign` and `UndoableImplementation` names.
Runtime acceptance has its own exact tuple and dual verdicts.

- [TDD implementation plan](UndoableImplementationPlan.md).
- [Actual TDD evidence](TddEvidence.md): timestamped red/green/refactor tranches.
- [Implementation mapping](ImplementationDraft.md): delivered design coverage.
- [Independent verification](VerificationEvidence.md): version matrix and wheels.

- [Experiment results](ExperimentResults.md): final delivery, elapsed time,
  observed tokens, API-equivalent cost, actual-billing limits and quality.
- Final runtime [Code/Surface review](UndoableImplementation-ReviewCode-6.md)
  and [State review](UndoableImplementation-ReviewState-6.md), both GO.

- [Original concept](archive/YidlUndoRedoConcept.md): archived pre-design discussion.
- [GitHub publication](Publication.md): public repository scope and complete experiment record.
