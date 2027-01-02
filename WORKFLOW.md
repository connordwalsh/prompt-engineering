# Prompt Engineering

Start a new chat here to set up a project or prepare one assignment. If the kind of prompt is clear, PE states its assumption and skips the menu. If the name is missing, PE asks for it. A rough idea is enough.

| Example opening | Drafting chat title | Where the finished prompt goes |
| --- | --- | --- |
| “Set up Family Cookbook to organize recipes and preserve our family stories.” | `PIS \| Family Cookbook` | The cookbook project's **Project Configuration** chat |
| “Write an EP for Family Cookbook to edit Dad’s onion soup recipe.” | `EP \| Family Cookbook \| Onion Soup` | A new chat named `Onion Soup` in Family Cookbook |

**PIS** means Project Initialization Statement. **EP** means Engineered Prompt. When your intention is unclear, PE asks which you need. You can answer in plain language, switch mid-chat, or delegate routine decisions. Both walkthroughs still need your approval. Protected or unavailable title controls leave you with a suggested title.

## Changing an initialized project

A **Project Configuration Statement (PCS)** changes standing rules after deployment. Always return to the original PE conversation where you developed the PIS. Keep its title. For example, in `PIS | Family Cookbook`, say:

> I deployed the PIS. Write a PCS so new recipe cards use metric measurements first unless I ask for US units. Leave existing cards alone.

The [PCS writer](.agents/skills/write-project-configuration/SKILL.md) builds on the original decisions and any updates already applied. A single adjustment can take one sentence. A larger change can cover several connected workflows. There is no fixed template.

With each finished PCS, PE asks whether to send it to the same **Project Configuration** chat that received the PIS for implementation and check the result here. Every PCS goes there, even if you rename the chat. You can also ask the configuration agent for changes directly in that chat. Say yes to send it there, or ask for the prompt alone. PE waits for the answer and checks the change against the approved PCS. If sending is unavailable, paste it into that same chat and tell PE what was applied. If the PIS is still a draft, revise it directly. A one-time exception for one recipe belongs in an EP.

## What PE remembers

The [local project register](templates/PROJECTS.md) (copied to `PROJECTS.md` during installation) and [project management skill](.agents/skills/manage-pe-projects/SKILL.md) keep names, aliases and enduring expectations in this workspace. A finalized PIS creates or updates a profile. An EP uses only the relevant expectations. A request for one recipe to use metric units stays local unless you make it a standing rule.

Before each new EP or eligible PCS, PE checks the linked **Project Configuration** chat for confirmed changes since its last check. For example, if the configuration agent confirms that new recipe cards now use metric units, the next EP uses metric and a later PCS starts from that rule. Proposals and one-off requests stay out of the defaults. You don’t need to repeat confirmed changes in PE.

The check runs when you request a prompt. It reads only the verified configuration conversation and saves a brief update in the project profile. If the link is missing or history is incomplete, PE tells you what it couldn’t verify and asks for details only when they matter.

Ask “List active projects,” “Refresh the register,” “What do you remember about Family Cookbook?” or “Archive Family Cookbook.” PE updates the profile during drafting, implementation reviews and refreshes. The profile separates intended behavior from evidence of deployment and stores the project and its single configuration chat reference when available.

## How a draft develops

1. **[Discovery](.agents/skills/interview-for-prompt/SKILL.md).** Expect one focused question at a time. PE explores what could go wrong, which rules apply, where you can compromise and what the receiving agent can actually access. When a detail is hard to describe, compare small samples. Ask for options if you are unsure.
2. **Approve the original walkthrough.** Follow the whole plan, assumptions and success checks. Correct anything that feels off. PE investigates and shows the corrected plan again. A clear brief goes straight to this step.
3. **[Explore recommendations](.agents/skills/develop-prompt-scope/SKILL.md).** Consider alternatives one decision at a time. You'll see benefits, drawbacks, costs and effects on earlier choices. Reject, modify or accept, including conditions. An idea needing clarification gets its own short interview and approval. If your goal changes, review the updated plan before resuming. You decide when to stop.
4. **Approve the revised walkthrough.** Review the whole result and changes since your first approval. Even with no additions, this approval is required before drafting. Speed and delegation can shorten discussion. “Continue” resumes an open question.
5. **[Review the handoff](.agents/skills/review-implementation-prompt/SKILL.md).** The [PIS writer](.agents/skills/write-project-initialization/SKILL.md) covers recurring skills, efficient workflows and a setup report. The PCS changes only affected rules. The [EP writer](.agents/skills/write-implementation-prompt/SKILL.md) prepares one assignment. You get a clean Markdown prompt in one copyable block.
6. **Choose delivery separately.** With a finished PIS, PE offers to establish the project, send the statement to its Project Configuration chat and check the result here. For an EP, PE previews the new work chat title and project. Your explicit title wins, followed by the project naming rule and then the short task name. PE verifies the title automatically. You can decline, request edits or ask for the prompt alone.

**Reading the interview.** Your requirements stay green. Codex assumptions move from red to purple when you approve them. Recommendations move from yellow to blue on acceptance. Short Markdown labels preserve these distinctions when colors are unavailable or unreadable. Ask to see the decision record at any time. It stays in this conversation.

## After you authorize implementation of a PIS or PCS

The configuration agent implements the statement. Your original PE chat, such as `PIS | Family Cookbook`, waits for that specific response, checks the approved requirements against the available evidence and gives you one short summary. It tells you what changed, what PE could verify, what the other agent reported without proof and any next step. An EP still starts its own work chat.

For example, PE might verify that new cards default to metric and report that the requested cups exception has no test result. That exception stays unverified. If the wait is interrupted, PE checks again on your next message in the original PIS chat. If the destination is inaccessible, you can paste its result there. PE never sends a duplicate to check progress.

## What deeper discovery looks like

> **You** — I want the recipes to sound like Dad but be easy to follow.
>
> **PE** — What does Dad say that someone outside the family might not understand?
>
> **You** — “Cook the onions until they look right.”
>
> **PE** — What does he look for when he decides they’re ready?
>
> **You** — The edges are golden but the centers are still pale.
>
> **PE** — When a recipe has no explanation like that, how should the editor handle it?

That answer could establish a recurring rule for the whole cookbook or a choice for a single card. PE keeps those scopes separate.

## Project files

[AGENTS.md](AGENTS.md) governs this workspace. The [initialization statement](PROJECT_INITIALIZATION.md) describes how to recreate it. Keep private profiles separate when sharing. See [installation](INSTALL.md) for the first-run checklist.
