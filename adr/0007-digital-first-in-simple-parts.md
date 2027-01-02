---
title: "0007. Digital first, in simple parts"
description: "Build small digital parts that write files, and add a form and database only when they are needed."
---

**Status:** Accepted, 1 January 2027

## Context

Groups already collect digital records. Starting on paper would add typing and delay the comparison.

## Decision

Build the import, matching and page as a program that writes files. Add a small form and database when the page is ready for explanations. Print the form for people who prefer paper, with the same questions, so that it can be typed in.

- **Observations:** plain data files, read with a tool such as [DuckDB](https://duckdb.org/). No database server.
- **Explanations:** a Cloudflare Worker with a D1 database, [restricted to the EU](https://developers.cloudflare.com/d1/configuration/data-location/) when it is created.
- **Access:** private, by invitation, until the group agrees to more.

## Alternatives not used

- **Paper first.** Printed material is used only where it helps people take part.
- **A full database server from the start.** It is better for many editors at once, but there is more to run. Look again at about five catchments.
- **AWS in London.** Choose it if the data must be stored in the UK.
- **CaSTCo's [Open Data Hub](https://data.castco.org).** It is a good source and a possible home for results. Whether it can hold comparisons with models is not known.

## Consequences

The first two stages need no server, so they cost almost nothing and hold no personal details.
