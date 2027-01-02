---
title: "0006. Use AI to build the system, and inside it only where tested"
description: "AI helps to design and write the software. The running system uses plain code unless a step needs judgement."
---

**Status:** Accepted, 1 January 2027

## Context

AI makes it quicker to design and write software. Inside a running system it adds cost, can expose private text, and can give different answers to the same question. Choices are judged on cost, effectiveness, privacy, and whether results are robust and can be checked.

## Decision

Use AI to design and write the software. In the running system, use plain code unless a step needs judgement.

| Step | Options | Choice |
| --- | --- | --- |
| Matching a new group's columns to the common record | By hand, or AI drafts a mapping file that a person checks | AI draft. It runs once for each group, sees column names and a few rows, and the result is tested code |
| Drawing meaning from free text | By hand, a small model on a local machine, or a hosted model | By hand until there are too many. Then test both kinds of model against the hand-coded set |
| Matching, calculating and flagging | Plain code | Plain code. It is free, private and repeatable |

## Consequences

Free text may name people, so using a hosted model needs the group's permission first.
