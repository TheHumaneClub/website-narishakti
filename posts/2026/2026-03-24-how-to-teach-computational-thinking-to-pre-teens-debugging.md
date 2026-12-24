---
title: "Find my 3 mistakes"
date: "2026-03-24T09:00:05+05:30"
lastmod: "2026-06-05T15:17:22+05:30"
slug: "how-to-teach-computational-thinking-to-pre-teens-debugging"
url: "/how-to-teach-computational-thinking-to-pre-teens-debugging/15198/"
wp_id: 15198
type: "posts"
author: "dhara-shah"
categories: ["how-parents-can-teach-computational-thinking-to-pre-teens"]
excerpt: "Every session had produced something broken. Post seven is where we stopped treating that as a side effect and made it the point."
image: "/media/2026/04/debugging.webp"
aliases: ["/how-to-teach-computational-thinking-to-kids-ages-8-10-7-debugging/15198/", "/how-to-teach-computational-thinking-to-pre-teens-debugging/"]
layout: "activity"
play_url: "https://the-bug-test.vercel.app/"
card_order: 7
card_label: "Debugging"
card_time: "15 to 20 min"
card_need: "Paper and a pen"
card_group: "pen"
steps:
  - "Write the steps for making a snack. Hide three mistakes."
  - "Your child follows them exactly, even the silly ones."
  - "They fix one mistake at a time."
ask: "Where did it first go wrong?"
learning: "to find the problem before fixing it."
story: "/guides/how-parents-can-teach-computational-thinking-to-pre-teens/our-stories/debugging/"
try_next: "/how-to-teach-computational-thinking-to-pre-teens-sequencing/15135/"
---

**Before the design challenge: a screen-free activity (15–20 minutes)**

{{% callout style="notification" %}}

Prepare a set of instructions for a simple task like getting dressed, making a snack, building something with blocks but introduce three deliberate errors: one wrong step, one step in the wrong order, one missing step.

Ask your child to follow the instructions exactly, even when something seems wrong. After they hit the errors: don't fix anything yet. Ask them to describe each problem precisely: what is wrong, and where did it first appear? Then fix one at a time, testing after each fix.

This is the full debugging process in a physical context: symptom, hypothesis, test, fix. All three bug types: wrong step, wrong order, missing step are also the three question types in The Bug Test. The physical version primes the concept before the game introduces the vocabulary.

{{% /callout %}}

<!--game-->

Use this before and after the session.

#### 1. Read first

Read **Debugging and Pokey’s Bridge** together, away from the AI. It's Story 7 of Sabi's book, [Computational Thinking for Pre-Teens](/books/computational-thinking-for-pre-teens/), in the printed and Kindle editions.

#### 2. The concept & Anchor

**The concept:** debugging is finding and fixing mistakes without guessing. The habit to build is: describe before you fix. Not "it's broken" but "what exactly is wrong, and where did it first go wrong?"

That habit works for maths, broken plans and misunderstandings too.

**Try this:** next time something goes wrong, ask them to describe it before touching anything. What happened? When did it start?

#### 3. Think first

Before anything is opened, your child writes these five lines on paper or in a doc:

{{% callout style="bordered" %}}

1. **What am I building?** A spot-the-mistake game about ______.
2. **What are my broken things?** At least five: an odd one out, a wrong step, or a missing one.
3. **What's the bug in each, and why is it wrong?** One sentence each.
4. **How is it hidden?** A good bug is hard to see at first and obvious once you find it.
5. **How does it end?** You win when ______. The game is over when ______.

{{% /callout %}}

Line 4 is where the thinking is. Try each puzzle yourself. If you spot it instantly, ask them to hide it better.

#### 4. Prompt second

**First, in [ThinkFirst](https://forms.gle/JvNKwuLFxz8W5Fe48):** choose **Creative projects** and let them talk through their puzzles. Working out what makes a bug tricky is their job.

Two lines worth adding to your **Stop** list in ThinkFirst:

- Making up the mistakes in my puzzles
- Finding or fixing the bug for me

**Then build it, with you beside them.** ThinkFirst doesn't write code, so open ChatGPT or another AI tool. Your child fills in the blanks, pastes this, and adds their design underneath:

{{% callout style="bordered" %}}

```text
Build a spot-the-mistake game from my design below, as a single HTML file in black and white that works on a phone.

The player sees each puzzle and picks what's wrong. They win when ______. The game is over when ______.

Use my puzzles and answers exactly as I wrote them. Don't add any, and don't make the mistakes easier to spot. When I report a bug, fix only that bug and tell me what had caused it.

My design:
```

{{% /callout %}}

When something goes wrong, have them say three things before typing: what I did, what I expected, what happened instead.

#### 5. Watch for

**Green flags.** Resist the urge to jump in when you see these:

- They say "I think the problem is here because…", not just "it's broken".
- They look for the exact step instead of starting over.
- They test their own game before calling it done.

**Red flags,** and what you can say:

- They paste something broken into the AI and type "fix it". *"What did you expect to happen? What happened instead?"*
- They want to scrap everything. *"Where did it first go wrong? Let's go one step at a time."*

#### 6. Remix & Teach

**Remix (5–10 minutes):** hide two mistakes in one puzzle. Can the player find both?

**Teach:** ask them to explain to someone else, "Why should you describe a problem before you try to fix it?"

{{% details summary="Beyond games" %}}

When a maths answer is wrong, ask them to find the first mistake line by line. Then they can ask AI, "I think I went wrong at line three. Can you ask me a question about it?" instead of asking for the answer.

{{% /details %}}

{{% details summary="Going further" %}}

**If your child races through this:**

Give them a real set of instructions: a recipe, an IKEA manual, a board game rulebook and ask them to find three bugs: one wrong step, one missing step, one step that is ambiguous enough to cause a problem. Then ask them to write the fixed version. The constraint: they can only change the minimum necessary to fix each bug. No rewriting the whole thing. Minimum intervention is the debugging discipline.

{{% /details %}}

{{% details summary="If your child needs more time" %}}

Focus on the describe-before-fix discipline rather than the game. Give them something broken in daily life: a toy that doesn't work, a recipe that went wrong, a plan that fell apart and practise the symptom-hypothesis-test sequence verbally before any fixing happens. The concept doesn't need a screen to land. It needs precision of language.

{{% /details %}}
