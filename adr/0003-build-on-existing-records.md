---
title: "0003. Build on the records citizen science already keeps"
description: "Extend a common format based on the WQX water quality standard, and keep people's own words."
---

**Status:** Accepted, 1 January 2027

## Context

Groups already have forms and habits that work. Their data come in different layouts, and most follow a pattern that suits water quality and not flow.

## Decision

Don't design a new form first. Extend a common format based on the [WQX](https://www.epa.gov/waterdata/water-quality-data) water quality standard, written in [LinkML](https://linkml.io/). Add what flow needs: method, instrument, site or cross-section, range, and river state.

Each recorded difference stores a copy of the values compared, because model results change.

Keep a person's own words unchanged, in a free text field. Any meaning drawn from them is stored separately, with who or what suggested it.

## Alternatives not used

- **A new standard.** It would ask groups to change what already works.
- **One large table of notes.** It could not be compared with anything.

## Consequences

Each group's file needs a small mapping to the common format, and a test for it.
