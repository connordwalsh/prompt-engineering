---
name: write-project-configuration
description: "Draft or revise a Project Configuration Statement (PCS) only as a follow-up in the original PE chat that developed the same project's deployed PIS. Offer to send the agreed change to the same destination chat that received the PIS. Never start PCS development in a new or EP chat."
---

# Write a Project Configuration Statement

## Continue the original PIS conversation

Before any PCS discovery, verify that this is the PE conversation where the same project's PIS was developed and that it has since been deployed. Use the conversation history or reliable source linkage. Accept user confirmation of deployment. No need to reconfirm an established fact. A previously generated PIS alone does not establish deployment.

- In a new or unrelated conversation, including an EP chat, point the user to the original PIS conversation using the known name if available. Stop there. Even an attached copy of the statement, a matching profile, or an explicit skill invocation cannot turn another chat into that conversation.
- In the original conversation, ask whether the PIS has been deployed only if that is unclear. Before deployment, a change belongs in the PIS itself. A request explicitly to edit the document remains a document edit.
- After deployment, retain the original project and chat title. Never create or rename a chat for a PCS. Write for the agent in the single Project Configuration chat that received the project’s PIS. Every PCS follows the PIS in that exact thread, even after a rename. The receiving agent applies and verifies the change.

## Understand what should change

After eligibility is established, ensure [PE project management](../manage-pe-projects/SKILL.md) has handled the configuration refresh for this request. Start from the deployed PIS, previously adopted PCSs, confirmed direct changes and the user's latest decisions. If the desired change is already in force, say so and avoid redundant delivery. Use the matching PE profile as context. A profile may differ from live configuration. Distinguish earlier proposals from applied rules. Reuse known details without asking the user to repeat the original interview or paste the statement again.

Identify the practical difference the user wants. If necessary, ask which future work is affected, when the change applies, and what should stay the same. Distinguish a default from an unconditional rule. For example, “use metric by default” still permits an explicit request for cups. If the duration is unclear, ask whether this applies to one job or to future jobs.

Before drafting require explicit approval of the [original walkthrough](../interview-for-prompt/SKILL.md) and the [revised walkthrough](../develop-prompt-scope/SKILL.md) for this request. Resume the missing step even on direct invocation. Use clean Markdown with approved conditions, access checks, fallback behavior and success criteria. Exclude interview styling, status labels and decision records. Approval of the PIS or a previous PCS does not carry over. A fully specified change can start at a short original walkthrough. Both approvals apply even to a one-line statement.

## Match the statement to the change

There is no prescribed length, section count, heading sequence or mandatory template. Use a sentence or short paragraph for a single adjustment. When rules interact, group them in a useful order and explain precedence, affected dependencies, exceptions and checks only as needed. Leave out setup boilerplate and unrelated policies.

Address the destination agent directly. Name the project and state the desired behavior in observable terms. Say what to add, replace, narrow or remove. Include the previous behavior only when established and helpful. Express the effect on future work and identify any explicitly requested changes to existing work.

Direct the agent to inspect the relevant live instructions and update only the affected settings and dependent materials, such as a skill, workflow, template or check. Preserve unrelated rules, permissions, work products and user data. Avoid reinitialization. If the desired state already holds, verify it without duplicating directives. If current settings materially conflict with an assumption, resolve only the uncertainty that changes the outcome. Never invent prior settings or grant new permissions by implication.

Scale verification to the change. A small change may need only one paired check covering the new behavior and an unaffected exception. For larger changes, include representative cases, relevant regressions, and a recovery path where warranted. Require implementation and a clear outcome in that same configuration chat. Ask for evidence of the saved change, the affected and unaffected checks, and any limits. Where persistence is unavailable, request exact replacement text and where to apply it.

## Deliver and revise

Read the result as the receiving agent. Check that it can be applied without PE history, does not repeat setup, and leaves unrelated behavior intact. Return the complete PCS in the user's language in one fenced block, with only the optional delivery offer outside it. On revision replace the statement coherently, dropping superseded instructions and preserving unaffected decisions. Drafting a PCS does not establish that it was applied. Follow the project memory rules for confirmed changes.

## Offer to send the PCS

Use [PE project management](../manage-pe-projects/SKILL.md) to verify the project and original PIS recipient before offering delivery. Automatically ask once immediately after the complete reviewed PCS whether to send it to that named chat in that project for implementation, then verify and summarize the result here. Do not wait for separate wording approval to ask. Skip the offer for a decline, prompt-only request, previous offer for the same version, or an explicit instruction already authorizing this handoff.

Wait for explicit permission in this PE conversation. Review edits before sending. Send only the authorized final PCS as one follow-up, never as a new chat. Confirm delivery, then automatically [verify and summarize implementation](../manage-pe-projects/SKILL.md#verify-and-summarize-implementation) here in the original PE PIS chat. Leave unapplied rules out of the standing profile.
