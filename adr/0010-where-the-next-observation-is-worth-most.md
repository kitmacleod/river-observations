---
title: "0010. Show where the next observation is worth most"
description: "Suggest where and when a new observation would help most, with a simple score that people can understand."
---

**Status:** Accepted, 1 January 2027

## Context

[DECIDE](https://www.ceh.ac.uk/our-science/projects/decide) guides wildlife recorders to where records help most. In its [simulation study](https://nora.nerc.ac.uk/id/eprint/537516/), every way of directing recorders improved the models. The biggest gain came when just 1% of effort followed the advice. In hydrology, models have been used to [rank possible measurements](https://pubs.usgs.gov/publication/fs20113014) by how much they reduce uncertainty.

## Decision

Begin with a simple score that people can understand. A site scores higher when:

- the models disagree with each other, or have no reliable value
- it already has a long record, so that another visit keeps it going
- there is no gauge or other group nearby
- something has changed, such as abstraction stopping

Also suggest when to visit, since dry spells are when the Chess models fail. Show the reason with each suggestion. Leave out unsafe sites and those without permission.

## Alternatives not used

**A formal statistical design from the start.** It needs a model whose uncertainty is trusted, and the Chess does not have one yet.

## Consequences

Volunteers choose where to go, and regular sites matter to them. This is advice, not a rota.
