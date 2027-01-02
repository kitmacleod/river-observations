# Contributing

Questions and suggestions are welcome as [issues](https://github.com/kitmacleod/river-observations/issues).

## In every pull request

1. Update the documentation that the change affects.
2. Add a line to the top section of [CHANGELOG.md](CHANGELOG.md).
3. If the change makes a decision that would be costly to reverse, add a record to `adr/`.
4. Run the checks: `python3 -m unittest discover tests`, `python3 tools/build_docs.py` and `quarto render`.

## Decision records

Copy the shape of an existing record. Its `description` is the text that search engines show. The status is Proposed, Accepted, or Superseded by a later record. "Accepted" means that the project owner made or confirmed the choice. Don't rewrite an accepted record. Write a new one that links back to it.

## This repository is public

Don't commit, in any branch:

- personal details of volunteers, or exact places that a group wants to keep private
- observation data without the group's written permission
- private notes, messages or links to private documents

Deleting a file later does not remove it from the history.
