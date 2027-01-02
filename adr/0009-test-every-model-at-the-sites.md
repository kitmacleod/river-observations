---
title: "0009. Test every model at the sites before showing it"
description: "Use the best or most appropriate model for each place, and show it only if it passes a test at the sites."
---

**Status:** Accepted, 1 January 2027. The choice of model may change, as the best or most appropriate one is used.

## Context

A model that does well at a gauge may do badly a few kilometres away. In the [first test](../models.qmd), a good overall score also hid large errors in dry weather. No single model can be expected to be best on every river.

## Decision

Use the best or most appropriate model for each place, and test it at the sites before showing it.

On the Chess, the first to try is the modelled flow at the gauge, spread along the river using half of the volunteer visits at each site. Test it on the other half. Other models can be put through the same test.

Show a model at a site only if it beats scaling by catchment area.

## Alternatives not used

- **Use one national model everywhere.** It is ready now, but a model fitted to the gauge did better on the Chess.
- **Build a detailed groundwater model.** It may be the right answer for the Chalk, but it is a separate project.

## Consequences

- This test needs measured flow, so it won't work for groups that only test water quality. For them, start with sites near a gauge. Count how many there are before choosing the next catchment.
- Changing the model for a river needs the test results, but not a new decision record.
