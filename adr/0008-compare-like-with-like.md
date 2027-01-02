---
title: "0008. Compare only like with like"
description: "Compare two values only if they describe the same quantity, at the same place, on the same day."
---

**Status:** Accepted, 1 January 2027

## Context

A difference between two numbers means little if they describe different places, times or quantities. Most studies of citizen data [don't state its uncertainty](https://hess.copernicus.org/articles/22/1473/2018/).

## Decision

Compare two values only if they describe the same quantity, at the same place, on the same day.

- **Place:** on the same river, with no sewage works, tributary or known losing stretch between the two points.
- **Time:** a flow measured on a visit is compared with the model's daily mean. Days when the gauge changed quickly are flagged.
- **Range:** every value carries one. Two values differ only if their ranges don't overlap.
- **No averaging** of volunteer, gauge and model values into one answer.

## Consequences

Many observations will have no comparison. The page says why, and doesn't hide them.
