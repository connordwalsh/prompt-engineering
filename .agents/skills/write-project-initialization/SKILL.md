---
name: write-project-initialization
description: "Write or revise a PIS and offer authorized deployment for first-time setup. Use a PCS for a standing change to an initialized project."
---

# Write a Project Initialization Statement

Before drafting require explicit approval of the [original walkthrough](../interview-for-prompt/SKILL.md) and the [revised walkthrough](../develop-prompt-scope/SKILL.md) for this request. Resume the missing step even on direct invocation. Use clean Markdown with approved conditions, access checks, fallback behavior and success criteria. Exclude interview styling, status labels and decision records.

Write one executable setup prompt addressed to the agent in the destination project's “Project Configuration” chat. Use the resolved project name and current standing decisions. Begin with an instruction to initialize it. The statement is the deliverable here. The receiving agent performs setup there.

## Fill the nine sections

Use the following structure by default, with a focused paragraph under each heading. Supply concrete project details and approved assumptions. Leave routine execution to the initializer within the agreed limits. If a missing decision changes the approved vision, reopen that decision and renew the affected approvals.

1. **Project purpose.** Define who the project serves, the recurring need and the intended change.
2. **Project configuration.** Require the setup agent to inspect existing resources, preserve compatible directives, and actually create or refine focused project-local skills and workflows. Use AGENTS.md or the available equivalent. Where native installation is unavailable, supply reusable procedures and placement instructions. Keep setup and registration statuses distinct.
3. **Agent role and behavior.** Specify expertise, collaboration, communication, judgment and how to handle disagreement.
4. **Core capabilities.** Name concrete recurring jobs that warrant a skill. Give each a trigger, minimum inputs, bounded steps, expected output, checks, and stop or escalation criteria. Reuse compatible skills and consolidate overlaps. Delegate the detailed definitions to the initializer.
5. **Operational workflow.** Tell the receiving agent to use this one “Project Configuration” chat for the initial PIS, every subsequent Project Configuration Statement (PCS) and direct configuration requests. Apply and verify the requested changes without repeating setup. For both direct changes and PCSs, report the resulting standing rules, scope, exceptions and any parts left pending or unchanged in that chat. Each ordinary work chat starts with one Engineered Prompt. Instruct the agent to act directly on the assignment under the shared rules. Describe a typical task, handoffs, exceptions, revisions and completion. Keep Prompt Engineering's opening choice confined to its own workspace.
6. **Resources and context.** Identify inputs, access, alternatives, what persists, and what stays in one task. Make enduring guidance available independently of chat history.
7. **Scope and autonomy.** Specify responsibilities, exclusions, decisions the agent can make and actions requiring permission.
8. **Deliverables and quality.** Describe recurring outputs, formats, standards, and observable evidence of success in work chats. Keep example assignments illustrative.
9. **Initialization and verification.** Require the agent to implement the PIS and report completion, partial success or blockers in this same configuration chat with specific saved locations, effective rules, checks and evidence for each outcome. Direct the agent to configure the project and test a representative incoming prompt, a complication, and a revision without executing live assignments. Require corrections, retests, how to start, and honest limitations. If persistence is unavailable, return complete installable materials and placement instructions. Include the visual report requirements below.

## Include these requirements in the PIS itself

In sections 4–6, turn cost control into concrete workflow decisions. Load only the skills and context needed for each job. Reuse current verified work, automate repeated deterministic checks where useful, and validate scope and outputs at handoffs. Bound retries, revisit the cause of repeated failures, and stop unnecessary work once acceptance checks pass. Avoid needless searches, reprocessing, agent calls, and duplicated context. Respect spending limits and keep necessary testing. Do not promise a savings amount.

In section 9, instruct the initializer to finish with a visible, compact status window. Specify a dark rounded card, project name, truthful overall outcome, status icon, date if known, and one row per actual setup action and required check. Align short text badges on the right. Use green for verified successes, amber for partial, blocked or uninstalled items, red for failures and neutral for skipped or untested items. Distinguish configured from verified, simulated from live, and prepared from installed. Give evidence for claims and next steps for gaps. Use a rendered panel where supported, otherwise a self-contained HTML report, or an equivalent Markdown table in text-only chats. Keep it readable without color. Include the requirements in words, without depending on a screenshot, this file, or example outcomes.

## Deliver the statement

Use the user's language. On revision, update all affected sections and preserve other decisions. Review the result, then follow the PE project register procedure to save the finalized standing expectations before sending the complete prompt in a single copyable fenced block. Drafting ends here. Never perform setup or example assignments in PE.

## Offer implementation with the reviewed PIS

For a first deployment, automatically ask once immediately after the complete reviewed PIS whether to create the named project, start its **Project Configuration** chat with this PIS for implementation, then verify and summarize the result here. Do not wait for separate wording approval to ask. Tailor the offer to existing resources and available controls. Skip it after a decline, a prompt-only request, a prior offer for this version, an explicit deployment instruction or confirmed prior deployment.

Use [PE project management](../manage-pe-projects/SKILL.md) to check the destination and carry out only the steps explicitly requested or accepted. Approval of the wording alone leaves the statement unsent. On edits, review the revised version and ensure authorization covers it. Keep the offer and any PE notes out of the PIS. After confirmed delivery, automatically [verify and summarize implementation](../manage-pe-projects/SKILL.md#verify-and-summarize-implementation) in this original PE PIS chat. Keep submission and verified results separate.
