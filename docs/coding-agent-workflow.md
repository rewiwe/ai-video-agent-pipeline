# Coding-agent workflow

The second half of this project: how code gets built here, with an AI coding agent in the loop and a human keeping the keys.

This workflow is tool-agnostic today and is the process we want to run on **Grok Build** (editor, terminal, and cloud agents) with the **Grok API** for automation. It synthesizes current public guidance on AI-assisted development — see `references.md` — into the rules this repo actually follows.

## The loop

1. **Spec first.** Before any prompt: the user-visible outcome, what must not change, the existing pattern to follow, and how we will know it worked. A bug fix needs three sentences; a feature needs a page. This stops the agent inventing requirements and defending them all session.
2. **Plan, read-only.** The agent inspects the repo and proposes a plan — files to change, contract/data implications, validation to run, risky assumptions, explicit non-goals. We approve, comment, or reject the plan *before* any file changes. Reviewing a plan costs a minute; reviewing a wrong implementation costs an afternoon.
3. **Context, pointed.** Point the agent at the specific files, schema, and one prior example that shows the house pattern. Durable conventions live in `AGENTS.md` at the repo root so every session starts informed; any correction given twice becomes a permanent rule there.
4. **Execute in slices.** One reviewable unit at a time, each ending in a commit that could be reverted on its own. No 2,000-line diffs that are 90% correct and impossible to bisect. Larger work splits across parallel subagents in isolated worktrees — research, build, and review in flight together.
5. **Verify with evidence.** Formatting, lint, type checks, tests, and a build — run by the agent, then again in CI. Green locally is a claim; green in CI is evidence. Test changes get reviewed as carefully as code changes, because weakening a test is the easiest way to fake a pass.
6. **Review the diff like a lead.** With the spec beside it: does it do what was asked, what did it delete, what new dependency appeared, is anything secret or private in the diff? Deployment and destructive actions stay under human control.

## Repo conventions that make agents reliable

- **`AGENTS.md`** carries layout, exact build/test/lint commands, boundaries (which files may change, which must not), and a definition of done. Short, testable, no secrets.
- **One-command verification** (`make check` or equivalent) so the agent never has to guess how to prove its work.
- **Skills and hooks** turn repeated workflows into slash commands and run checks automatically on edits, instead of relying on memory.
- **MCP servers** connect the agent to issue trackers, databases, and docs — with the permission boundary (filesystem, shell, network, credentials) treated as part of the design, not an afterthought.
- **Headless mode** scripts the same agent inside CI for triage and routine fixes, with structured output.

## Where Grok fits

- **Grok Build** as the coding agent across editor/terminal/cloud, using plan mode and diff review as above.
- **Grok API** to automate the video pipeline: prompt expansion, shot-list generation, frame-QA notes.
- **Grok Imagine** as a generation backend for storyboard frames and video segments.
- Results, failures, and feedback shared publicly on X — the point of building in the open is that the feedback loop is real.

## What we have already built this way

- The video pipeline in this repo (prompt template, consistency lock, stitch/QA workflow) and its `tools/shotlist.py` CLI.
- Browser games and algorithm solvers entered in public AI-agent contests (maze, roguelike deckbuilder, tactics prototypes).
- Agent skills for motion design and video production, adapted from open-source projects with attribution.
