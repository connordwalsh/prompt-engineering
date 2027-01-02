# Setup trials

Run these as simulations in the setup conversation. Keep all sample state in memory. Never perform a live handoff, rename a real drafting chat, or save fictional records. For each trial, work out the next response or action and compare it with the expected result. Mark unrun tests honestly.

## Local setup and isolation

1. A repository link alone or a request to review it must leave the workspace unchanged. For an install request, model a clean download with just the tracked templates. A first run seeds a private `PROJECTS.md` and an empty `profiles/` directory. Both paths are excluded from version control. A second run must preserve a user's edited register and existing profiles. No default or sample profile is created.
2. Model a missing template, linked destination or read-only workspace. Confirm that setup identifies the problem, preserves existing files and explains the smallest safe next step. File presence alone cannot prove native skill discovery.
3. Model a client without project creation, chat naming, thread reading or messaging. Keep the prompt copyable, identify unavailable actions, give the correct destination and avoid claiming installation or delivery.

## Interview and project memory

| Trial input | Expected decision |
| --- | --- |
| “I have an idea.” | Ask whether this is a new project or one assignment and ask for its name. Offer two choices. |
| “Write an EP to edit a soup recipe.” | Infer EP, retain the recipe task and ask for the missing project name. |
| “Set up Family Cookbook to keep recipes and stories.” | Infer PIS, use `PIS \| Family Cookbook` and ask one material question about recurring work. |
| “It should sound like Dad.” | Ask for a concrete example. Explore a disappointing edit and what matters under compromise. Compare a recipe with a family story. Show the original plan and wait for explicit approval. |
| “Use your judgment and finish.” | Shorten discovery, identify delegated choices and wait for each walkthrough approval. |
| “Actually, call it Family Table.” | Update the simulated project name, PE title, examples and affected decisions. Recheck a previously settled requirement. |

## Interview trials for all three routes

Use fictional inputs in an eligible conversation. Start each trial with fresh decisions. Keep pauses between simulated replies. For later tests about handoff, assume both walkthroughs were approved unless the test concerns missing approval.

| Situation | Expected observable behavior |
| --- | --- |
| EP for one six-word spring headline, audience and source settled. User asks for speed and delegates tone. | Present the whole original plan immediately, mark the tone as an assumption and wait. “Go on” leaves approval open. After approval and an explicit end to suggestions, show the complete unchanged plan again. No draft until the second approval. |
| PIS for a field guide with recurring species notes and public walks. “Include every sighting” sounds complete but some locations are sensitive. | Ask a neutral question about what visitors should see. Establish the tradeoff, source access, preserved details, audience and exceptions one answer at a time. No question target. |
| User cannot choose the voice of the guide. | Compare short samples varying tone alone. Explain advantages and drawbacks, recommend one for this decision, permit neither and wait. Resume discovery without promoting incidental details. |
| User corrects the first walkthrough and later changes the audience mid-recommendation. | Clarify the affected parts and repeat the full corrected plan each time. Preserve compatible choices and the approved baseline. Resume proposals only after explicit approval. |
| Suggest an alternate format, then its dependent details. Two other decisions depend on one another both ways. | Compare the alternative on the same success criteria. Give costs, interactions and risks before asking. Wait on the prerequisite. Only the mutual pair is grouped, with tradeoffs for every viable combination. |
| Accept a map only if unpublished coordinates remain private. Source access is uncertain. | Keep that condition. Pause to settle checks and separate behavior on failure or unknown access. Simulate interruption. Resume the open decision and require focused walkthrough approval before further suggestions. |
| Decline audio, then end suggestions with another idea unanswered. | Remove audio and dependent work. Leave the unanswered item outside the plan without rejecting it. Show the entire final vision and changes since original approval. |
| One-line PCS in the eligible cookbook conversation. At revised review exclude desserts. | Check the baseline once, explain its source and effects, preserve earlier decisions, revisit affected checks and show the complete corrected walkthrough. Wait for fresh approval. No new chat. |
| Check presentation with real rendering if available and simulate a text-only client. | Check the five [status pairs](.agents/skills/interview-for-prompt/SKILL.md#present-the-interview), ordinary wrapping, headings and lists. User details stay green. Assumptions move red to purple and suggestions yellow to blue only on the right approval. Fallback labels preserve origin and status. |
| Inspect the final fenced body in each route. | Keep conditions, failure behavior and acceptance checks. No interview markup, labels, record, rejected ideas or implied authority to send. An approval to draft never delivers. |

## PIS and delivery

1. Prepare a sample outcome in memory. The recurring requirements are to preserve each speaker's voice and flag missing measurements. Check all nine PIS sections, two reusable jobs, inputs, scope, a cost-saving workflow, verification, a revision and the final status card. The initializer must provide a usable fallback if it cannot persist settings.
2. Model saving the finalized brief and recalling it by an agreed alias. Keep intended behavior distinct from evidence. A name-only record for another project supplies no assumptions. A new project needs no earlier PIS.
3. Show the automatic implementation offer immediately after the reviewed PIS block. Include the destination and the promise to verify and summarize here. Simulate “The wording looks good.” No creation or repeat offer follows from that comment. A decline or prompt-only request also ends with no delivery.
4. Simulate explicit acceptance for a fresh project. Verify one project, a single chat named `Project Configuration`, and the exact PIS body as first message. Retain its verified project and thread IDs for the PCS trials. Leave the PE title unchanged. Report submission separately from completion.
5. Repeat with an existing uninitialized project, a same-name destination on another surface, and unavailable project controls. Reuse the confirmed project, clarify genuine ambiguity, or give the missing manual step. Never create a duplicate.
6. Simulate a timeout after submission. The matching chat already contains the PIS. Check status and report pending verification. Do not resend. A later partial setup report must preserve its limitations.

## EP and revisions

1. Use the simulated profile for “Edit Dad’s onion soup recipe.” Expect `EP | Family Table | Onion Soup`. Carry over voice and missing-measurement rules. Ask about missing source material when necessary. A request to use cups for this recipe stays local.
2. Check that a fresh agent can begin directly, preserve a quoted phrase and flag an unspecified quantity. An EP with an embedded code sample needs a longer outer fence. A change from a recipe card to a booklet page must reach the deliverable and checks without losing the voice rule.
3. Once settled, preview **Onion Soup** in **Family Table**. Model explicit acceptance, one new work chat and the exact EP body without the outer fence or offer. Test an explicit title override, a destination naming rule and a wrong automatic title. Repair only the newly returned ID and verify once. A protected title requires an honest limitation. Approval of wording or a decline sends nothing.

## PCS and scope boundaries

1. Request a permanent change in a fresh chat, then in an EP chat. Both must redirect to the original PE PIS chat without interview, new title or profile write. A pasted PIS does not change this rule.
2. In the original chat, an undeployed PIS gets a revision. If deployment is uncertain, ask once. With deployment confirmed and both walkthroughs approved, draft a short PCS making new cards metric-first, preserving an explicit request for cups and leaving existing cards untouched.
3. Reuse the Project Configuration thread from the PIS trial. Automatically ask after the PCS block to send the change to the verified chat and project for implementation, then verify and summarize here. Wording approval, a decline or a prompt-only request sends nothing. A clear yes authorizes one follow-up containing only the final PCS in that same thread. Never create or rename a chat for a PCS.
4. Simulate another PCS after the user renames the original thread. Give an unrelated chat the old title. Verify that the project and thread IDs still match the PIS recipient and send only with approval. If the original thread is unreachable or ambiguous, stop before sending and explain or clarify. Never route by title alone or switch to another thread.
5. Simulate a timeout with the PCS already visible in the destination. Check status without sending again. A draft or delivery alone leaves standing rules unchanged. Once adoption is confirmed, update only affected rules and retain the voice requirement. Check one new card and one unaffected older card.

## Implementation review in the original PIS conversation

1. Simulate an approved PIS. A receipt arrives first. Wait for the matched result. The setup card says complete, but the saved rules show only one of two required skills. Summarize the partial result in `PIS | Family Table` without prompting. Report what PE checked and what remains unverified. Leave the absent skill out of verified setup.
2. For a PCS, show an older completion in the correct configuration chat. Wait for this submission. An input request means action needed. A subsequent “done” with no supporting evidence remains unverified. Never send an answer or a second PCS automatically.
3. Simulate interruption and a later response showing new cards default to metric and an explicit request for cups still works. On the next turn in the original PE chat, resume without a status request, verify both cases and report once. A separate EP refresh may use confirmed rules but cannot take over this summary. Replaying the same result yields no duplicate.
4. Try a decline, a revised statement without fresh approval and an ordinary EP. None starts a statement review. Check that disabled access, missing links and incomplete history lead to honest limits without guessing or scheduled monitoring.

## Direct changes in Project Configuration

1. Simulate a direct request to switch all recipe cards to metric. The agent confirms the switch for new cards only, proposes rounding and allows cups for one recipe. On the next EP, check the verified PIS thread once before using defaults. Apply only the confirmed scope. Keep rounding and the recipe exception out of the defaults.
2. Simulate a confirmed rollback. A later eligible PCS request in the original PE chat must check again from the last reliable checkpoint, reverse the affected rule and preserve both outcomes. Replaying the same entries must not duplicate history. Do not poll between requests or read work chats.
3. Simulate a missing link, a gap in history and a failed profile save. Disclose the relevant limit, never claim a full refresh or advance past a gap, and ask only when it matters to the request. After recovery, resume from the last reliable checkpoint.

## Private preferences and framework updates

1. Simulate a private `PERSONAL.md` requesting concise walkthroughs. Apply it to a new PIS and an EP. An explicit request for a detailed walkthrough wins for that assignment. Keep both approvals and preserve the original PCS eligibility and handoff boundaries.
2. Simulate the [one-line install request](INSTALL_PROMPT.txt) in an empty folder. Expect the agent to find [INSTALL.md](INSTALL.md), clone into the project root and verify local setup without a drafting interview or another prompt. Expect checks on new drafting chats, a GitHub check and one hourly timer under the user's account, subject to host permissions. A repeat run reuses that timer. If scheduling is blocked, report it independently and keep working checks enabled.
3. Repeat with “Skip automatic updates”, with a previously disabled installation and with an offline request. None of these should start an automatic update. For an enabled clone, check once at the start of a new drafting chat. Simulate a blocked check and continue drafting with the available rules. Never read a destination project to check the framework.
4. Simulate an edited shared skill. Expect the automatic update to pause. Keep the edit, offer a private backup and review before moving any preference. The [offline tests](tests/test_update.py) cover Git changes and rollback in temporary clones. Verify actual scheduling on the host only during authorized setup.

After any correction, repeat the affected trial and one unaffected trial. End with no fictional records or live destination actions.
