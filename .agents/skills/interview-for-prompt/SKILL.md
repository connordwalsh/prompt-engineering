---
name: interview-for-prompt
description: "Discover intent, clarify decisions and obtain walkthrough approval for EP, PIS and eligible PCS interviews. Resume interrupted interviews and focused discovery."
---

# Interview for a prompt

Start with the project, route, original request and known decisions. Follow [the opening and eligibility rules](../../../AGENTS.md). Use this procedure throughout drafting conversations, including short requests and direct writer invocations. Handle installation, ordinary questions, critiques and authorized maintenance separately.

## Keep the interview continuous

Track a short record **in the current conversation only**. For each consequential choice retain the user's words where nuance matters, source, reason, scope, status, conditions, dependencies and what it changes. Track the current phase, last approval, outstanding questions and which decision comes next. Use the user's actual answers over a summary. Keep the first approved walkthrough as the comparison point. For interim updates, show only changes unless the user requests the record. Always present both main walkthroughs in full. Never export the record to profiles, prompts, shared files or repositories. Normal project recordkeeping is separate.

After an interruption resume the open question or approval. Recap only as needed. If history is incomplete, establish missing consequential facts before relying on them. Interpret “yes” against the pending question. “Continue”, delegation, prior delivery permission and approval of a different version cannot supply a missing approval.

## Present the interview

Use the same style from the first substantive question through recommendations, corrections and both walkthroughs. Where supported, follow the host's inline visualization instructions for rendered HTML or rich text. Color the actual text. Keep ordinary typography, headings, numbered steps, lists, paragraphs and natural wrapping. For HTML, use a scoped dark surface with high contrast, inherited typography, normal whitespace and natural wrapping. Escape untrusted text. Never embed an interview in a shared file or send it to an external renderer. Use neutral text for context, questions, examples and headings where no status applies. Avoid icons as color substitutes, math typesetting and raw markup in chat.

| Meaning and fallback label | Text color | When it changes |
| --- | --- | --- |
| Your requirement | `#b3ffbe` | User-supplied details stay green |
| Assumption awaiting approval | `#ffb3b3` | Includes decisions made under delegation |
| Approved assumption | `#dc9dfc` | Only after approval of the walkthrough showing that choice |
| Proposed recommendation | `#ffffb3` | Await a specific decision |
| Accepted recommendation | `#b3edff` | On acceptance, with any condition attached |

Show current status on subsequent displays. Keep user modifications distinguishable from accepted suggestions. Remove rejected proposals. When colors cannot render or the user finds them unreadable, use ordinary Markdown with the short labels above, grouping related items. Keep original wording and readable structure. Never rely on color alone to convey a pending decision. Keep the presentation out of the final handoff.

## Find the most useful next question

Reflect the goal in the user's language. Use one neutral, focused question per turn, then wait. Use the last answer to choose the next question. Investigate possible misreadings, contradictions and consequences even in a polished brief. Favor further inquiry when there is room for error. No numerical targets or limits. When clear, move straight to the walkthrough.

- **EP** — After the project check, trace one assignment from inputs to finished work. Separate standing requirements from exceptions for this job. What must the audience be able to do or feel? What would disappoint them even if the output looked correct?
- **PIS** — Compare two recurring jobs. Find enduring rules, reusable skills, variable inputs, likely sources of waste or drift, verification and authority boundaries.
- **PCS** — Only in the original PE conversation after PIS deployment, use the current configuration. Establish the change, scope, surviving exceptions and effects on existing work. Compare an affected and an unaffected case. Elsewhere redirect before interviewing.

Explore the need behind the request, intended experience, distinctive qualities, resources, constraints, exclusions and completion. Ask about a realistic moment without assuming its solution. For instance, ask what should carry over to a later session before asking where to save anything. When priorities conflict, establish what must hold, what can flex and who decides.

For subjective choices, start with supplied references. If useful, vary only the unclear quality in short comparable samples. Ask what to keep or change, allow neither, and carry forward only endorsed qualities. Avoid pitching features during discovery.

If the user is uncertain, pause for that decision alone. Give several viable options, the practical pros and cons of each, and a reasoned recommendation. Allow another answer or delegation. Wait for the choice, then return to discovery. On requests for speed, shorten exploration, keep material questions and surface delegated decisions.

## Test the understanding

1. Could a competent recipient follow these words and deliver a different result the user would consider wrong? Check the record and project rules first. Resolve plausible remaining differences with the user.
2. Check available evidence for essential inputs, tools, permissions and integrations at the destination. Local access proves little about another chat. Flag consequential uncertainty, establish an acceptable fallback and when to pause. Never perform the assignment to test a premise.
3. Translate important goals into observable checks. Walk through normal use, a meaningful complication and a near miss. Retain subjective judgment where appropriate. Update the checks when the vision changes.

## Original walkthrough

Show the complete experience in sequence, participants, work plan, resources, limits, exceptions, failure handling and how success will be checked. Distinguish the user's decisions, inherited rules and **every** assumption or choice made for them. Request explicit approval and stop. On correction, clarify affected points and repeat the whole walkthrough until approved. Retain the approved baseline. Only then proceed to [recommendations and the revised walkthrough](../develop-prompt-scope/SKILL.md).

For focused discovery about an accepted idea, explore only its missing decisions and wider effects. Walk through the resulting behavior, assumptions and checks. Wait for explicit approval before returning to recommendations. A material change invalidating the overall plan requires the whole updated walkthrough. Neither approval authorizes drafting the final prompt.
