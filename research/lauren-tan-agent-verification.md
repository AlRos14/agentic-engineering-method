# Lauren Tan on building trust in agent output

Lauren Tan ([@poteto](https://github.com/poteto)), principal engineer at
SpaceXSI, presented [*All Code Is Slop (Except Mine)*](https://ai.engineer/code/2026/talks/lauren-tan)
at AI Engineer CODE on 11 November 2026. The conference publishes the
[transcript](https://ai.engineer/api/code/reading-download/transcripts/lauren-tan.md)
and [recording](https://www.youtube.com/watch?v=ZZ19zhYnDKY&t=3662s).
The links below use the clock of the full recording.

## What we took from the talk

- [01:03:09 · Design and constraints](https://www.youtube.com/watch?v=ZZ19zhYnDKY&t=3789s).
  Code already in a repository teaches future agents how to solve problems.
  A narrower interface can eliminate a recurring mistake for every caller.
- [01:06:17 · Architecture](https://www.youtube.com/watch?v=ZZ19zhYnDKY&t=3977s).
  Tan illustrates this with boundaries between desktop processes. A dependency
  check can reject an invalid import and direct the author to the supported API.
- [01:11:00 · Behavioural verification](https://www.youtube.com/watch?v=ZZ19zhYnDKY&t=4260s).
  Give an agent a repeatable way to exercise a feature, observe state changes
  and share evidence that a reviewer can independently inspect.
- [01:17:45 · Automation](https://www.youtube.com/watch?v=ZZ19zhYnDKY&t=4665s).
  Invest in reliable feedback for one change before increasing the number of
  changes an automated system attempts.

[Javi Solís’s post](https://x.com/javsolgar/status/2133109881901130228)
led us to this talk. His experiment combines T3 Code and Kanvas. Those tools,
our own risk classes and the design of Forge are separate from Tan's argument.

## Our application to the delivery pilot

Our existing [principles](../PRINCIPLES.md), [D005](../decisions/D005-review-convergence.md)
and [D006](../decisions/D006-verification-scope.md) already give deterministic
evidence priority, route gaps by cause and limit verification work.
[D007](../decisions/D007-executable-acceptance.md) makes the connection
between a criterion, a versioned check and the scheduling of independent
review explicit. It is our pilot decision. We claim no equivalent throughput
or reduction in defects from the talk.

In one review a reviewer reported that a test suite stayed green
after changing a recorded assurance level and recomputing hashes. A lower
level must fail through the same entry point CI uses for the committed
evidence. Include a positive control with valid synthetic metadata. This
tests the verifier. Only an authorised, attributable recording of the actual
exchange can establish what the provider did.

See the [observation and comparison protocol](../experiments/EXP-004-acceptance.md).
