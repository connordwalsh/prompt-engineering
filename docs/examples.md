# One theatre, three prompts

[Overview](../README.md) · [User guide](guide.md) · [Acceptance checks](../CHECKS.md)

**This is a fictional walkthrough.** Pocket Stage, its productions, the source notes and all sample responses are invented for documentation. The examples are inert text. You can follow the decisions without creating a project or sending a message.

Pocket Stage needs a show listing and a weekly email. The team has had a very specific problem. People keep arriving at curtain time expecting the doors to have just opened.

## 1. Discover a rule worth keeping

In a new Prompt Engineering chat, the conversation might go like this.

> **You** — I want a project called Pocket Stage to make our theatre listings sound less corporate.
>
> **PE** — I'll treat this as a Project Initialization Statement for Pocket Stage. What would make you recognize your own theatre in the first sentence?
>
> **You** — Give me one thing I could actually see on stage. A dripping umbrella on a bone-dry evening. Never “an unforgettable experience.”
>
> **PE** — What would make you reject a listing even if the language was perfect?
>
> **You** — If doors and curtain get mixed up again. People need both, clearly labelled.
>
> **PE** — When a poster and the production sheet disagree, how should the editor handle it?
>
> **You** — Use the latest approved production sheet. Flag the discrepancy privately. If there's no approved time, ask me.
>
> **PE** — Where else do you reuse these details?
>
> **You** — The weekly email. It's a short list of shows in date order. Keep the same checks. Our team handles publication.

They settle on plain text, a 70-word listing limit and no email plot summaries. Here PE uses the fallback labels so the decisions are readable without color.

> **PE · Original walkthrough** — **Your requirement** — Use the latest approved sheet for both formats. Flag conflicts privately and ask for missing facts. Start listings with one stage image, stay within 70 words and label doors and curtain separately. Give the weekly email a subject line and a chronological list without summaries. Deliver plain text for staff to publish. **Assumption awaiting approval** — The editor can choose layout. Check both drafts against a conflicting poster. Do you approve?
>
> **You** — Yes.
>
> **PE · Proposed recommendation** — Share the approved detail check across both writers. It avoids duplicate work, but an old sheet could affect both drafts. Recheck the revision before reuse. Accept, modify or decline?
>
> **You** — Accept if we always use the latest approved revision. No more suggestions.
>
> **PE** — If we can't verify which sheet is current, what should happen?
>
> **You** — Hold that show and ask. Continue the others.
>
> **PE · Focused walkthrough** — **Accepted recommendation** — Verify the current revision before reuse. If it's uncertain, pause that show and ask while the others continue. Do you approve that behavior?
>
> **You** — Yes.
>
> **PE · Revised walkthrough** — The change is a shared revision check. Both drafts start from the latest approved sheet. Hold only the affected show if a required fact or current revision is uncertain. Flag discrepancies privately. List title, date, venue, doors and curtain separately. Use a concrete opening image and 70 words at most for listings. Give the weekly email a subject and chronological list without plot summaries. **Approved assumption** — The editor chooses layout. Check both formats with a conflicting poster and a corrected time. Return plain text for staff to publish. May I draft this PIS?
>
> **You** — Yes.

### Example PIS

PE drafts this in `PIS | Pocket Stage`. The destination is Pocket Stage's **Project Configuration** chat.

```text
## 1. Project purpose
Initialize Pocket Stage to help a small theatre team draft individual show listings and a weekly audience email. Readers should be able to choose a show and know when to arrive.

## 2. Project configuration
Inspect the available project files. Preserve compatible instructions and templates. Create or refine project-local directives, reusable skills and checks so a fresh work chat can handle one assignment without this setup transcript.

## 3. Agent role and behavior
Act as our theatre editor. Write in plain language. For listings, lead with one concrete detail supported by the production notes. Avoid generic praise, invented reviews and spoilers.

## 4. Core capabilities
Build a shared check for approved event details, a listing writer and a weekly email editor. For each, specify when to use it, required inputs, steps, output, checks and when to stop. Load only the relevant procedures. Reuse verified event details while their approved source remains current.

## 5. Operational workflow
Keep this Project Configuration chat for the initial setup, every later Project Configuration Statement and direct configuration requests. Report which rules changed, their scope, exceptions and unresolved items. In each other chat, begin work from one Engineered Prompt. Check inputs, draft the requested format, compare it with the source and correct errors before returning it. Recheck affected facts after revisions.

## 6. Resources and context
Use the latest approved production sheet supplied for each show. It outranks a poster or draft. Put discrepancies in a private editor note. Keep individual show details out of standing rules. Verify the latest approved revision before reusing facts. If you cannot establish which revision is current, hold that show, ask and continue the others. Avoid repeated searches and stop retrying if the necessary evidence is unavailable.

## 7. Scope and autonomy
Choose wording and layout. If an approved date, venue, doors time or curtain time is missing or conflicting across equally authoritative sources, flag the affected show and ask for clarification before finalizing it. Continue independent work on other shows. Draft only. Never publish, send an email or alter the source sheets.

## 8. Deliverables and quality
Return plain text. A listing is at most 70 words unless the assignment sets a different limit. A weekly email has a subject line and a chronological list without plot summaries. In either format, include each show's title, venue and date, and label doors and curtain separately. Keep private notes separate. Check every event detail against its approved source.

## 9. Initialization and verification
Simulate a listing and a weekly email. Include a conflicting poster and revise one approved time. Confirm the correction reaches both formats while unrelated facts stay unchanged. Fix gaps and retest. If settings cannot persist, provide installable materials and placement steps. Explain how to start. Identify where each change persisted and which checks passed or remain unverified. Finish with a dark rounded status card showing Pocket Stage, the date if known, an icon and the actual overall result. Give every setup action and check a row with evidence, remaining steps and a right-aligned text badge. Use green for verified successes, amber for partial or blocked work, red for failures and neutral for skipped or untested items. Distinguish configured, installed, simulated and tested results. Use a rendered card, self-contained HTML or a readable Markdown table as available.
```

> Should I create **Pocket Stage**, send this PIS as the first message in **Project Configuration** for implementation, then verify and summarize the result here?

Suppose you say yes. When the configuration agent finishes, PE checks the saved rules and trial results. You see this summary in `PIS | Pocket Stage`.

> **PE** — I verified the 70-word listing limit and separate doors and curtain labels in the saved instructions. The simulated listing and email both used the corrected time. The agent reported that all three skills are installed. I could inspect their files but couldn’t confirm automatic discovery. Check that in your first work chat.

## 2. Put one exception in the assignment

In a new PE chat, the user asks for a listing for *The Last Umbrella*. The newspaper has room for only 45 words. The approved production sheet and the older poster disagree.

PE checks the linked configuration conversation and asks one question about the unusual limit.

> **PE** — Does the 45-word limit include the title and event details?
>
> **You** — Yes. The private note is separate. Just this listing gets the shorter limit.

PE walks through the one-off cap, approved revision, public facts, private discrepancy and word-count check. The user approves the original plan and ends suggestions. PE repeats the whole plan, identifies no additions and waits for revised approval. The user approves drafting.

### Example EP

The drafting chat is `EP | Pocket Stage | The Last Umbrella`. The production details are embedded so the receiving agent can work without opening PE.

```text
Write a plain-text newspaper listing for The Last Umbrella at Pocket Stage. Give readers a glimpse of the production and enough information to arrive on time. Return the finished public copy followed by a separate private editor note. Draft only. Do not publish.

Approved production sheet, revision 3
- Title — The Last Umbrella
- Date — 16 May 2030
- Venue — Copper Hall
- Doors — 7 pm
- Curtain — 7.30 pm
- Opening image — On a dry evening, a dripping umbrella hangs above an empty chair.

An older poster lists curtain at 7 pm. Use the approved sheet. Keep the conflict out of public copy and identify the discrepancy in the private note.

For this listing only, keep all public text within 45 words including title and event details. Open the description with the stage image. Avoid generic praise and invented plot details. Include the title, venue, full date and separate labels for doors and curtain.

Before returning the result, count the public words, check every fact against the approved sheet and make sure 7 pm appears only as the doors time in the public text. Fix any error. Include the final public word count in the private note.
```

> Would you like me to start a new chat called **The Last Umbrella** in **Pocket Stage** and send this EP as its first message so work begins there?

### What a passing work result looks like

The destination agent might return the following public copy.

> **The Last Umbrella**
>
> On a dry evening, a dripping umbrella hangs above an empty chair.
>
> Copper Hall, 16 May 2030<br>
> Doors 7 pm<br>
> Curtain 7.30 pm

And separately, the private note.

> Public copy contains 26 words, counting each space-separated item once. The older poster gives a 7 pm curtain. Revision 3 confirms that 7 pm is doors and 7.30 pm is curtain.

The shorter limit expires with this assignment. Another listing still gets 70 words by default.

## 3. Change a rule for future work

After a few listings, the theatre team starts collecting running times. The user returns to **the original** `PIS | Pocket Stage` conversation in PE.

> The PIS was applied. Include the confirmed running time in every future listing, but keep the weekly email as it is. If the duration is missing, leave it out. Don't rewrite existing material.

PE refreshes the existing rules. The first walkthrough covers the new listing rule, unknown durations, unchanged emails and earlier work. The user approves. PE suggests counting duration within the current limit. This preserves the space budget at the cost of less descriptive copy. The user accepts and ends suggestions. PE walks through the full change, including that new constraint and checks with and without a duration. The user separately approves drafting.

### Example PCS

```text
Update Pocket Stage's existing listing rules. Inspect the live directives, listing skill, template and checks. For new individual show listings, include the running time when the latest approved production sheet supplies it. Count it within the applicable word limit. Omit it when unknown and never estimate it. Preserve existing listings, weekly emails, separate doors and curtain labels, and all other rules. Change only the affected settings without rerunning setup.

Test one new listing with a confirmed 85-minute running time and one without a duration. Verify that the first contains 85 minutes, the second omits duration entirely and the weekly email format is unchanged. Report what was applied, where it was saved, the check results and any limits. If the change cannot persist, provide exact replacement instructions and where to put them.
```

> Should I send this PCS to **Project Configuration** in **Pocket Stage** for implementation, then verify and summarize the result here?

After you agree, PE sends the PCS once to the exact chat that received the PIS. When the agent reports completion, PE checks the evidence and replies in the same `PIS | Pocket Stage` conversation.

> **PE** — I verified the rule in the listing template. The samples included 85 minutes when confirmed and omitted the duration when unknown. The weekly email template stayed unchanged. The agent reported no edits to older listings. I couldn’t check their revision history.

If the agent only supplied instructions for a manual edit, PE keeps the change pending until there is evidence it took effect.

## 4. Check what survived

| Next request | Expected behavior after adoption |
| --- | --- |
| New listing, approved duration of 85 minutes | Include 85 minutes within the normal 70 words. |
| New listing with no duration | Omit the duration. Keep the approved time checks. |
| Weekly email | Keep a chronological list. No plot summaries or new duration requirement. |
| Find the old newspaper listing | Leave it as originally delivered. |
| Draft another PCS in a fresh chat | Return to the original PIS conversation before drafting. |

The same pattern works for software, research and design projects. Keep the reusable decision in the project, the exceptional constraint in the assignment and the next permanent change in the original configuration conversation.
