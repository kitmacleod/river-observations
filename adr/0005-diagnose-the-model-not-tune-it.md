---
title: "0005. Use observations to diagnose the model, not to tune it"
description: "Differences between observations and a model are used to find causes, not to adjust the model."
---

**Status:** Accepted, 1 January 2027

## Context

A model can be adjusted to match a few observations and still be right for the wrong reasons. The [evidence](../evidence.qmd) also shows that the quality of observations varies widely with the method.

## Decision

Each reported difference gets one finding: wrong input, missing process, measurement problem, model fault, or still open. Changing a model needs its own tested decision.

Visits used to spread flow along the river can't also be used to test it.

## Consequences

Some differences will stay open for a long time. The page shows them as open.
