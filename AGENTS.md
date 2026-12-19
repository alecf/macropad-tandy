# Agent rules

This file is the single home for agent rules in this repository. `CLAUDE.md` only imports it.

## Before every pull request

Run `/code-review` in a fresh subagent (one with no prior context from the working session) on the full diff before opening any pull request. Fix every important finding and re-run the review before opening the pull request. Note any finding you leave unfixed, with the reason, in the pull request description.
