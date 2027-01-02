---
title: "0011. Work in the open, with documentation that builds itself"
description: "A public repository with open licences, and documentation that is built and checked on every change."
---

**Status:** Accepted, 1 January 2027

## Context

Groups and researchers need to be able to check how a comparison was made, and to reuse it. Documentation written by hand goes out of date.

## Decision

Keep the work in its own public repository.

- **Code:** MIT licence.
- **Documentation:** Creative Commons Attribution 4.0 (CC BY 4.0).
- **Data:** the licence of each source.

The documentation site is built and checked on every change. Tables of results and the list of decisions are made from the files in the repository.

## Alternatives not used

- **A private repository.** Others could not check or reuse the work.
- **Part of the hydrology model's repository.** This work uses more than one model, and others may want to take it on separately.

## Consequences

Nothing private can go in any branch, because it stays in the history. Observation data stays outside until the group agrees in writing.
