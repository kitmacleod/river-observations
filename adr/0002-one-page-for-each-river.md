---
title: "0002. One page for each river, linked from the river model assistant"
description: "Each river gets an ordinary web page showing observations, gauge and model together."
---

**Status:** Accepted, 1 January 2027

## Context

People need to see observations, gauge and model together. A river model assistant, a separate project that helps people use river models, is the natural place to start from. It runs inside an AI service, where some people have no account.

## Decision

Build an ordinary web page for each river. The assistant links to it, and can later answer questions from the same files. The design is in [What a river page would look like](../design.qmd).

## Consequences

- The assistant and the hydrology model use different models, so every chart must name its model.
- Check the licences before combining code from the two.
