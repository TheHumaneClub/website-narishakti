---
title: "8. Decomposition"
date: "2026-03-24T08:30:43+05:30"
lastmod: "2026-06-05T15:14:42+05:30"
slug: "how-to-teach-computational-thinking-to-pre-teens-decomposition"
url: "/how-to-teach-computational-thinking-to-pre-teens-decomposition/15199/"
wp_id: 15199
type: "posts"
author: "dhara-shah"
categories: ["how-parents-can-teach-computational-thinking-to-pre-teens"]
excerpt: "She set aside three complete game ideas and started again. Not because they were broken — because she understood that the concept required the player to decompose, not the designer."
image: "/media/2026/04/decomposition.webp"
aliases: ["/how-to-teach-computational-thinking-to-kids-ages-8-10-8-decomposition/15199/", "/how-to-teach-computational-thinking-to-pre-teens-decomposition/"]
previous: "/how-to-teach-computational-thinking-to-pre-teens-debugging/15198/"
next: "/how-to-teach-computational-thinking-to-pre-teens-abstraction/15200/"
---

She set aside three complete game ideas and started again. Not because they were broken. Because she understood that the concept required the player to decompose, not the designer.

---

## The big problem and the small pieces

I started with our house renovation. We didn't begin with colours and mood boards. We fixed what was broken or unsafe first, then sorted the layout, then the design. One big problem, made manageable as three smaller ones.

A messy room works the same way. You don't clean "the room". You pick up the clothes, make the bed, clear the surfaces, sweep. So does a hard word problem in maths: you solve it one stage at a time.

That's decomposition. It's how I've approached client projects for ten years, and she'd watched me do it with our house.

## How she chose what to build

She arrived with three game ideas: building a mall, building a house and making a sandwich. In each, she'd listed the pieces and the player put them in order.

I asked: is this decomposition or sequencing?

"I'm... breaking it into pieces."

"You are. But who's doing the breaking? You've already done it. The player just follows your sequence."

She went quiet for a moment. "So the player has to take a big thing and figure out how to split it up themselves."

Exactly. She didn't argue or try to rescue her three ideas. She picked up her pencil and started something completely different.

## The design doc

She landed on numbers. You're given a number and have to break it into parts, with no hint how. Level 1 uses only addition, Level 2 adds multiplication, and Level 3 adds division.

To make it visible, she added blue and yellow blocks you drag into groups until the equation works.

Here is exactly what she wrote:

{{% callout style="bordered" %}}

{{% card %}}

**Crack the Nutshell**

**Mission:** Break the numbers up before your time runs out.\
There are three levels. Each level will be much more complex than the others.

**Variables**

Time — 3 minutes per question

**Level 1**

Operators: +

6 — 6 blue blocks, 6 yellow blocks\
12 — 12 blue blocks, 12 yellow blocks\
10 — 10 blue blocks, 10 yellow blocks\
8 — 8 blue blocks, 8 yellow blocks\
7 — 7 blue blocks, 7 yellow blocks

**Level 2**

Operators: +, ×

15 — 15 blue blocks, 15 yellow blocks\
24 — 24 blue blocks, 24 yellow blocks\
36 — 36 blue blocks, 36 yellow blocks\
16 — 16 blue blocks, 16 yellow blocks\
21 — 21 blue blocks, 21 yellow blocks

**Level 3**

Operators: +, ×, ÷

15 — 15 blue blocks, 15 yellow blocks\
28 — 28 blue blocks, 28 yellow blocks\
21 — 21 blue blocks, 21 yellow blocks\
13 — 13 blue blocks, 13 yellow blocks\
14 — 14 blue blocks, 14 yellow blocks

**Instructions for ChatGPT:** Single HTML file. Black background, white font. Title "Crack the Nutshell" centred at top. Mission written clearly below title. Timer shown per question — resets after each one. Blocks visually represented below the variables box. Player drags and drops blocks to form equations. Blue blocks together on left, yellow blocks together on right. Operator shown between the two groups. Game ends on wrong answer — Game Over with Play Again button. Correct equation — next question appears. All questions completed — You Won screen with Play Again button.

{{% /card %}}

{{% /callout %}}

The way the levels build was entirely her idea: the same game each time, with more tools and harder numbers.

## Design → Build → Ship

When the first version came back, I gave her four pieces of feedback:

- Make the number you're breaking up much bigger. It's the most important thing on screen.
- Level 1 only has addition, so don't make the player drag in a plus sign. Just show it.
- Put all the blue blocks on the left and all the yellow on the right. Alternating colours are hard to group.
- Remove the word "variables" from the screen. The player doesn't need it.

She put all four into one prompt, and the second version was the final one.

**For parents, the boundary that mattered:** I asked who was doing the breaking down, and then left her to answer. I didn't hand her a better idea, and ChatGPT didn't get the chance to. Ask AI to "break this down for me" and it will, instantly, and your child will have skipped the whole skill.
{.parent-note}

![](/media/2026/04/CracktheNutshell-ezgif.com-video-to-gif-converter.webp)

{{< button url="https://break-and-make.vercel.app/" text="Play Game 👾" align="center" >}}

## What this is actually building

All four comments were about what the player would experience, and she understood each one straight away, without defending her choices.

But the bigger moment came earlier, when she saw that the player had to do the breaking, and let three finished ideas go.

Decomposition is where she learned that breaking a problem down is only useful if you're the one doing the breaking. ⚡️

## Your turn

Use this before and after the session.

#### 1. Read first

Read **Decomposition and Luna’s Treehouse** together, away from the AI. It's Story 8 of Sabi's book, [Computational Thinking for Pre-Teens](/books/computational-thinking-for-pre-teens/), in the printed and Kindle editions.

#### 2. The concept & Anchor

**The concept:** decomposition is breaking something overwhelming into parts you can actually work on. Your child already does it a little. This session makes it deliberate, and asks who is doing the breaking.

**Try this:** pick the most overwhelming thing they have to do this week. Ask them to break it into parts, and keep going until one part is small enough to start now.

**Before the design challenge: a screen-free activity (15 minutes)**

{{% callout style="notification" %}}

Write a large, vague task on a piece of paper. Like 'plan a birthday party', 'clean the house', 'learn a new skill'. Ask your child to decompose it: what are the major parts? For each major part, what are the smaller tasks inside it? Go at least two levels deep.

Then ask: in what order do the parts need to happen? Are any of them dependent on each other? Does one part need to be complete before another can start?

This produces the same structure a professional project manager uses. It takes fifteen minutes with paper and a pen. The screen-free version is better here: seeing the decomposition spread across paper, with arrows showing dependencies, makes the structure visible in a way a digital list doesn't.

{{% /callout %}}

#### 3. Think first

Before anything is opened, your child writes these five lines on paper or in a doc:

{{% callout style="bordered" %}}

1. **What am I building?** A game where the player has to break ______ into smaller parts.
2. **Who does the breaking?** Write what the player is given, and what they have to work out themselves.
3. **What counts as a right answer?** Give two different ways of breaking one example, if there are two.
4. **How do the levels get harder?** Bigger things, more kinds of parts, or something of your own.
5. **How does it end?** You win when ______. The game is over when ______.

{{% /callout %}}

Line 2 is where the thinking is. If the player only has to put ready-made pieces in order, that's sequencing, not decomposition.

#### 4. Prompt second

**First, in [ThinkFirst](https://forms.gle/JvNKwuLFxz8W5Fe48):** choose **Creative projects** and let them talk through their idea. Working out how to split things up stays with them.

Two lines worth adding to your **Stop** list in ThinkFirst:

- Breaking the problem into parts for me
- Giving me game ideas to copy

**Then build it, with you beside them.** ThinkFirst doesn't write code, so open ChatGPT or another AI tool. Your child fills in the blanks, pastes this, and adds their design underneath:

{{% callout style="bordered" %}}

```text
Build a game from my design below, as a single HTML file in black and white that works on a phone.

The player is given ______ and has to break it into parts by ______. Accept every answer that follows my rules, not just one. They win when ______. The game is over when ______.

Use my examples and my levels exactly as I wrote them. Don't solve any of them for the player or add hints I didn't ask for. If something is unclear, ask me.

My design:
```

{{% /callout %}}

When it's built, have them list everything that's confusing first. One clear list, then one prompt.

#### 5. Watch for

**Green flags.** Resist the urge to jump in when you see these:

- They list the parts before they start.
- They break one part down even further.
- They find a second way to split the same thing.

**Red flags,** and what you can say:

- They ask the AI to make the plan for them. *"You have a go first. What's one part you can already see?"*
- They say "it's too big" and stop. *"What's the smallest piece you could do in five minutes?"*

#### 6. Remix & Teach

**Remix (5–10 minutes):** take one number from their game and break it up three different ways. Which is most useful?

**Teach:** ask them to explain to someone else, "How do you start something that feels too big?"

#### 7. Beyond games

With a school project, ask them to write the parts on slips of paper and put them in order. Then they can ask AI about the one slip they're stuck on, and the plan stays theirs.

**Going further**

{{% callout style="notification" %}}

**If your child races through this:**

Give them something complex from real life: a sports team's season schedule, a school project brief, a recipe for a multi-course meal and ask them to decompose it fully. What are the major components? What are the sub-components? What has to happen before what? Then ask: which component, if it went wrong, would cause the most downstream damage? That last question is the advanced version of decomposition thinking, i.e. identifying the critical path.

**If your child needs more time:**

Stay with physical decomposition before abstract decomposition. Take a physical object: a bicycle, a mechanical toy, anything with visible parts and decompose it together. Name each component. What does it do independently? What would break if it were missing? The concept needs to be visible and tangible before it becomes abstract enough to design around.

{{% /callout %}}

---

New here? Start with the series introduction. [Parent's Guide: Computational Thinking for Pre-Teens](/how-to-teach-computational-thinking-to-pre-teens-introduction/15138/ "Introduction")
