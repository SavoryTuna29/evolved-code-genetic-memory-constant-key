# G25 refresh for paper 13 (standard web search, 2026-12-03, after batches 25, 29 and 30 were scored)

## Evolved sender–receiver codes
- **Skyrms (2009, Phil Trans R Soc B):** the evolution of signalling systems with multiple senders and receivers,
  i.e. evolutionary game theory of signalling.
- **Dagan, Hupkes & Bruni (2020, arXiv 2001.03361):** co-evolution of language and agents in referential games.
  Genotypic evolution helped across their metrics.
- **Neuro-evolved sender/receiver signalling:** arXiv 2103.16882 (GECCO 2021); Sci Rep 2016 (srep34615), in which a
  3-bit channel supported indexical communication.
- **Our difference:** a parent-to-offspring code inside a cultural ratchet, compared with a hand-designed code at
  matched bandwidth, with a functional transfer readout.

## Measuring whether messages are used
- **Lowe et al. (2019, AAMAS):** reward gains can mislead. Positive signalling is not positive listening, so
  ablations and causal-influence measures are needed.
- **Recent work** recommends counterfactual message swaps (messages taken from other senders or examples) over
  destructive ablations, because swaps show that a receiver uses sender-specific content.
- **Our batch 30 is such a swap:** the child decodes a random adult's bits. The bit statistics are kept; the match
  between sender lineage and receiver is removed.

No published result was found that already answers our question: an evolved vs a fixed parent-to-offspring code at
matched narrow bandwidth, with a sender-swap control.
