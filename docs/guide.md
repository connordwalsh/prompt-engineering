# Using Prompt Engineering

[Overview](../README.md) · [Installation](../INSTALL.md) · [Worked example](examples.md) · [Architecture](architecture.md)

Imagine that you run a small theatre. Every week you ask Codex to write listings. Every week you have to explain that the doors open before the show starts, that the running time might be unknown, and that nobody has approved publication yet.

**Prompt Engineering (PE)** helps you put those recurring decisions in one place. When you need a listing, you supply the details of that show. PE interviews you, tests the brief against likely mistakes and writes the message that starts the assignment. A separate Codex project does the work.

## Start with the outcome

Open a new chat in the Prompt Engineering workspace after [setup](../INSTALL.md). Ordinary language works. You can try any of these fictional requests.

| What you need | What to say | What PE prepares |
| --- | --- | --- |
| A project you'll use repeatedly | “Set up Pocket Stage for our listings and weekly emails.” | A **Project Initialization Statement** (PIS) for the project's shared rules, skills and checks |
| One finished result | “For Pocket Stage, write a prompt to turn these notes into a listing.” | An **Engineered Prompt** (EP) for one assignment |
| A change to future work | Return to the original PIS chat after deployment. “From now on, include a confirmed running time in every listing.” | A **Project Configuration Statement** (PCS) that changes just the affected rules |

Only the first two choices open a new PE conversation. You can request an EP for an existing project that has never had a PIS. Give PE the constraints it needs for that job.

**Trying it for the first time?** Add “Just give me the prompt.” PE skips the delivery offer. Normal local recordkeeping still applies, so use a disposable workspace for experiments you want to keep out of your project list.

## Know which chat to open

Keep the two conversations in the first row. They are the pair you'll return to when a rule changes.

| Activity | In Prompt Engineering | In the destination project |
| --- | --- | --- |
| Set up Pocket Stage | `PIS \| Pocket Stage` | `Project Configuration` receives the PIS as its first message |
| Change its standing rules | Return to `PIS \| Pocket Stage` | The same `Project Configuration` chat receives the PCS as a follow-up |
| Write a listing | `EP \| Pocket Stage \| The Last Umbrella` | A new work chat called `The Last Umbrella` receives the EP |
| Revise the prompt for that listing | Return to the EP drafting chat | Review the replacement before deciding what to do with it |

The two projects have different purposes. To revise the work itself after it starts, talk to the agent in the work chat. To change the brief you plan to give another agent, return to PE.

When title controls are available, PE names the drafting chat and verifies new destination chat titles. Your explicit work chat title takes precedence over the project's naming rule, followed by the short task name. Renaming a configuration chat does not change where future PCSs belong. PE uses the original recipient's identity.

## How an idea becomes a prompt

1. **Identify the job.** PE infers whether you want setup or a single assignment and asks for missing details. If local and ChatGPT projects share a name, specify which one you mean.
2. **Describe the result.** One question at a time, work through actual use, what could go wrong and what the receiving agent can access. PE explains existing rules that change a decision. It will ask what matters most if two goals compete. For a subjective choice, show a reference or compare small samples. When you're unsure, ask PE to weigh options and recommend one for that choice.
3. **Approve the original walkthrough.** See the whole plan, including assumptions, exceptions and checks. Point out a mistake and PE will investigate and walk through the corrected version again. A settled brief can start here.
4. **Consider improvements.** PE presents justified ideas in dependency order, one at a time. You'll see what each adds, what it costs and what changes elsewhere. Only choices that depend on each other both ways come together. Accept, modify or decline. A “yes, if” keeps its condition, including how to verify it and what to do if verification fails.
5. **Develop an idea if needed.** An unresolved detail pauses recommendations for focused questions and your approval of the resulting behavior. Change the goal substantially and PE rechecks the entire updated vision before continuing. You keep compatible decisions.
6. **Decide when to stop.** PE checks for missed opportunities and tells you when it sees little value in more proposals. Explore further, pick an area or finish at any time. Declined ideas disappear. Unanswered ideas stay outside the plan without counting as refusals.
7. **Approve the revised walkthrough.** See the full vision and what changed from the first approval. Corrections lead to a fresh, complete walkthrough. Both approvals apply even when nothing changed, you delegated choices or you requested only the prompt.
8. **Choose delivery.** Review one clean Markdown block. Agreement to draft leaves the prompt here. A separate yes to the delivery offer authorizes the described action.

### Reading and resuming an interview

The [interview skill](../.agents/skills/interview-for-prompt/SKILL.md) uses colored text where supported. If you can't read the colors, say so. PE will use these same labels in ordinary Markdown.

| Label | Color | What to do |
| --- | --- | --- |
| Your requirement | Green | Correct a misunderstanding if needed. |
| Assumption awaiting approval | Red | Review a choice PE made on your behalf. |
| Approved assumption | Purple | This choice was confirmed in a walkthrough. |
| Proposed recommendation | Yellow | Decide on the suggestion. |
| Accepted recommendation | Blue | Check its terms in the revised walkthrough. |

Ask “Show me the decision record” to see what changed and why. The record stays in the interview. After a pause, “Continue” brings you back to the open decision. It never supplies missing consent. To move quickly, say “Use your judgment for routine details and skip optional suggestions.” You'll still approve each walkthrough.

## What happens when you say yes

| Offer | Authorized action | What to verify afterward |
| --- | --- | --- |
| Deploy a PIS | Create or locate the agreed project and send the PIS to its single configuration chat for setup | PE checks the installed rules, skills and required trials against the PIS. |
| Start an EP | Open one new work chat in the selected project and submit the EP | The intended assignment started in the right place. The receiving agent still has to complete it. |
| Send a PCS | Ask the agent to implement the change in the same chat that received the PIS | PE checks the requested change and whether the agent preserved exceptions and unrelated rules. |

**Look for the summary in your original PIS chat.** When the configuration agent reports completion, PE automatically compares the result with your approved statement. It summarizes what it could verify, what the agent reported, any limits or exceptions and what remains to do. You don't need to request a separate review. If the wait is interrupted, PE [resumes the check](troubleshooting.md#implementation-is-still-pending) when you next use that conversation.

Automatic delivery depends on the controls and permissions available in your Codex environment. A project folder alone doesn't establish that a project was created in the app. If a step is unavailable, complete just that step. For manual delivery, copy the text inside the prompt block, including any internal code samples. Leave out the outer fence and PE's offer. Provide any required attachments at the destination.

**If a send times out**, check the intended chat before trying again. If the message arrived, wait for its result. A second copy could start the same job twice.

## Choose the right scope for a change

- **“For this show only”** belongs in the EP. The next show keeps the normal rules.
- **“For every future show”** belongs in a PCS after deployment. Give PE an example of what should change and one case that should stay untouched. Before deployment, revise the PIS itself.
- **“I already changed it there”** is fine. You can ask the destination's configuration agent directly. Have it report the applied rule, exceptions and pending work in the same chat. You can skip drafting a duplicate PCS.

If you ask for a PCS in an unrelated PE chat, PE directs you to the original PIS conversation. A copied statement or a matching title doesn't establish that history. If the original PE conversation is unavailable, you can still request a change directly in the destination's verified configuration chat.

## What PE remembers

The private local register and project profiles hold names, standing decisions, relevant verification evidence and the references needed to reconnect the two projects. A finalized PIS saves the agreed plan. PE records confirmed results separately.

Before each new EP or eligible PCS request, PE checks the linked configuration chat for confirmed changes when available. This includes a new request in an older conversation. It preserves exceptions, accounts for reversals and leaves proposals and one-off requests out of the defaults. The check runs on demand. It doesn't monitor work chats or run a background service.

If PE can't verify a link or read enough history, it keeps the last reliable state and explains the gap. Supply the original chat reference or confirm the particular decision that matters. For a manual change, you can tell PE exactly what took effect.

Try “What do you remember about Pocket Stage?” to inspect the saved brief. “Refresh the register” reconciles project names. Keep working records private when sharing the framework. Use the clean repository as the starting point for someone else's installation.

## Check your understanding

Read the [complete fictional walkthrough](examples.md), then try the [acceptance checks](../CHECKS.md) with simulated chats. For the routing rules behind these decisions, see the [architecture](architecture.md).
