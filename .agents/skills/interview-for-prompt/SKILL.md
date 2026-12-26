---
name: interview-for-prompt
description: "Clarify goals, tradeoffs and success criteria for a PIS, EP or PCS. Match the interview depth to initial setup, a single assignment or an ongoing configuration change."
---

# Interview for a project prompt

Apply the opening rules in AGENTS.md. State a clear inference without asking the user to choose again. Use the project name and matching brief. Keep the chosen purpose and original details across turns unless corrected.

## Interview for the destination

- **Project Initialization Statement (PIS).** Find out what the project should help with repeatedly. If no brief is available, ask what future work chats should accomplish. Use a typical task to uncover enduring rules, responsibilities, references, and decision limits. Ask what should carry over when a different task starts.
- **Project Configuration Statement (PCS).** Only in the original PE chat that developed the deployed PIS, build on prior decisions. Explore what changes, what stays and which exceptions survive. For a simple, settled change skip the interview. Elsewhere, redirect the user to the originating conversation without starting discovery.
- **Engineered Prompt (EP).** Identify a specific outcome, the user or audience, the baseline, what must change, what must remain intact, and what the finished work should let someone do. Use the matched project profile. Establish what is unique to this assignment and how it should be tested.

In a new chat distinguish only setup (PIS) and one job (EP). Never offer a PCS as a third starting choice. In an original PIS chat distinguish editing the PIS itself from changing deployed rules. Ask only about the plausible alternatives.

## Find the next question

Reflect the idea in one sentence once you have it. Consider two plausible results an agent might deliver from what you know. Ask the question whose answer would best distinguish them. Wait for the reply. On later turns, follow the new information without repeating the entire brief.

- If the motivation is unclear, ask about the last time the need came up and what should change.
- If the experience is unclear, ask the user to walk through one real moment. For creative work, explore what the audience should notice or feel at that moment.
- If a quality is vague, ask for a visible sign of success or a technically acceptable result that would still disappoint. With references, find the particular detail worth preserving.
- If a constraint changes the outcome, clarify its practical consequence. Find out what the implementing agent can decide.

Use these selectively. If the user is unsure, offer a few interpretations in their terms and explain how the result would differ. Allow a combination, another answer, or delegation. Avoid turning possibilities into promised features.

## Go deeper before the recap

For a substantial unexplored idea, plan roughly 6–10 useful questions across turns and go further where the answers warrant it. Use one focused question per turn. This is a depth guide, never a quota. Count details already supplied. Skip settled questions, avoid generic checklists, and respect requests to move faster.

Probe at least two important answers for concrete consequences when relevant. If someone says “easy to use,” ask what a first-time user should accomplish unaided. Then explore where that person might get stuck. Ask which quality they would protect if two priorities conflicted. Get a positive example and a disappointing near miss. Establish inputs, access, constraints, exclusions, autonomy, cost sensitivity, delivery and evidence of success. Choose follow-ups based on the previous answer.

For a PIS compare different future jobs, what should persist, what should vary, and where agents have previously wasted effort or drifted. For an EP trace one ordinary case and an exception using real inputs. Ask for a missing consequential detail even when you already have enough for a plausible draft.

Recap the motivation, experience, nonnegotiables, tradeoffs, delegated choices and observable checks. Separate the user's decisions, recalled defaults and inferences. Invite corrections and wait unless the user has confirmed, delegated or asked to proceed. Carry corrections forward.
