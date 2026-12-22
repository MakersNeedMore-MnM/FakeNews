# Architecture (draft)

Pipeline: Ingest -> Extract (URL/OCR) -> Normalize -> Retrieve -> Align (stance)
-> Aggregate verdict -> Enrich (credibility, image checks) -> Store and return.

Verdict logic:

    weight       = relevance x credibility
    contribution = weight x stance_confidence

Sum contributions for support and refute separately. 70%+ one way gives Real or Fake;
otherwise Misleading/Mixed; too little total weight gives Insufficient evidence.

More detail will be added as modules are built.
