# Prompt Engineering

Start a new chat here to set up a project or prepare one assignment. If the kind of prompt is clear, PE states its assumption and skips the menu. If the name is missing, PE asks for it. A rough idea is enough.

| Example opening | Drafting chat title | Where the finished prompt goes |
| --- | --- | --- |
| “Set up Family Cookbook to organize recipes and preserve our family stories.” | `PIS \| Family Cookbook` | The cookbook project's **Project Configuration** chat |
| “Write an EP for Family Cookbook to edit Dad’s onion soup recipe.” | `EP \| Family Cookbook \| Onion Soup` | A new chat named `Onion Soup` in Family Cookbook |

**PIS** means Project Initialization Statement. **EP** means Engineered Prompt. When your intention is unclear, PE asks which you need. You can answer in plain language, switch mid-chat, or say “Use your judgment and finish the prompt.” Protected or unavailable title controls leave you with a suggested title.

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

1. **[Interview](.agents/skills/interview-for-prompt/SKILL.md).** Expect a deeper conversation, usually one question per turn. For an open-ended brief, six to ten questions is a guide. Clear details, delegated choices and requests for speed shorten it.
2. **[Develop the scope](.agents/skills/develop-prompt-scope/SKILL.md).** Compare the goal with an outcome that would disappoint you. Work through an ordinary case, a complication and the tradeoffs worth deciding.
3. **Write the prompt.** The [PIS writer](.agents/skills/write-project-initialization/SKILL.md) specifies recurring skills, efficient workflows, checks and an initialization status window. Its follow-up PCS addresses only the requested changes. The [EP writer](.agents/skills/write-implementation-prompt/SKILL.md) gives a work chat one complete assignment.
4. **[Check the handoff](.agents/skills/review-implementation-prompt/SKILL.md).** You'll get the complete prompt in one copyable block. Ask for revisions here to get a full replacement.
5. **Set up a new project if you want.** With the finished PIS, PE asks whether to create the project, start its `Project Configuration` chat, send the PIS for implementation and check the result here. One yes covers those steps. For an existing project, PE checks what remains.
6. **Start the work if you want.** Once we've agreed on an EP, PE will show the proposed chat name and project when asking whether to start work. Saying yes sends the EP as the first message. Codex names the chat and checks the result automatically. It uses the short task name unless you specify a title or the project has its own naming rule. You can decline, request edits, or say “Just give me the prompt.” If there are two projects with the same name, PE will clarify the destination. If direct creation is unavailable, copy the EP into the intended project yourself.

## After you approve a PIS or PCS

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
