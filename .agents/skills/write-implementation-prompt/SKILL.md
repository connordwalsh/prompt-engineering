---
name: write-implementation-prompt
description: "Write or revise one Engineered Prompt (EP) for a destination work chat, incorporating the matched project expectations and task-specific decisions."
---

# Write the implementation prompt

Before drafting require explicit approval of the [original walkthrough](../interview-for-prompt/SKILL.md) and the [revised walkthrough](../develop-prompt-scope/SKILL.md) for this request. Resume the missing step even on direct invocation. Use clean Markdown with approved conditions, access checks, fallback behavior and success criteria. Exclude interview styling, status labels and decision records.

Before relying on defaults, ensure [PE project management](../manage-pe-projects/SKILL.md) has checked the linked configuration chat for this request or identified a gap. Reuse that result. Use the matched profile and confirmed direct changes to select only the rules, terminology, skills, boundaries and acceptance checks that affect this EP. State their practical consequences in the prompt. Do not assume a requested skill has been installed. Omit private registry references, chat titles, unrelated history and redundant setup steps. Keep task-specific exceptions limited to the assignment.

Write the first message for one ordinary work chat in the destination project. Direct the receiving agent to carry out the assignment. Leave project setup and standing changes in the project’s “Project Configuration” chat. Omit the prompt-type choice, interview history, and instructions to generate another prompt unless writing prompts is itself the assignment.

Use the user's language unless they request another. Include task-critical context even when project guidance exists. Honor the destination's applicable instructions and skills. Do not assume the agent can read the initialization transcript, invent project-specific skills, require a pasted PIS, or tell it to rerun setup. Each work chat must be able to begin with this one message.

## Build a usable handoff

- Open with an imperative that names the finished result, audience, purpose, and what to return. Specify whether the work ends with a plan, a finished artifact, or an action.
- Preserve the user's distinctive details through a concrete scenario. Translate preferences into observable qualities without inventing numerical targets. Choose headings and depth suited to the work.
- State what is required, explicitly excluded, assumed, and left to the agent. Put a limit near the step it affects. Include the agreed response to the meaningful complication.
- Embed essential facts, examples, and source details. For each necessary external input, give its identifiable name, purpose, how it will be supplied, and what to do if unavailable. Avoid assuming private access or copying credentials.
- Indicate any necessary order of work, which decisions warrant asking, and what constitutes completion. Pair major outcomes with concrete tests or review criteria. Direct the agent to verify, fix what it can, and disclose remaining limitations.

## Revise without losing decisions

Use the latest complete prompt and subsequent instructions. Replace superseded details everywhere they have consequences, including examples, inputs, fallback behavior, and tests. Preserve unaffected choices. If the old prompt is unavailable and the change depends on it, request the missing text. Do not guess at earlier projects.

Review the draft before delivery. By default return one complete prompt, including after a revision. Put it in a single fenced block with an outer fence longer than any internal fence. Put all essential context inside. Keep the EP itself free of questions about sending it. The only standard text outside the block is the optional creation offer below. Honor an explicit request for a different format or a limited edit.

## Offer to start the work

After both approvals, review and deliver the complete EP. Immediately after the block, ask once whether to start work by creating a new chat with this EP as its first message. Include the project and proposed work chat title in that question. Use the explicit work chat name, the project’s naming convention or, by default, the agreed short task name. If agreement follows a previously delivered EP, offer at that point without reprinting it. If the destination is ambiguous, combine the offer and choice of destination into one question. Skip an offer the user already answered, an explicit prompt-only request, or a specific request to start the chat that already grants permission.

An affirmative reply to the offer authorizes this version and destination. Approval of a recap or wording alone does not. Declining leaves the EP available to copy. On changes, review the revised EP and ensure any authorization covers it. Follow the PE project management skill to set and verify the work chat title automatically during handoff. Never append the offer to the message sent to the work chat.
