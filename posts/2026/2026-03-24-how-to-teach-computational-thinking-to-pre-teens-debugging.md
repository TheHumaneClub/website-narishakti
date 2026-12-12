---
title: "7. Debugging"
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
previous: "/how-to-teach-computational-thinking-to-pre-teens-loops/15182/"
next: "/how-to-teach-computational-thinking-to-pre-teens-decomposition/15199/"
---

Every session had produced something broken. This is where we stopped treating that as a side effect and made it the point.

---

The construction game's roof step. The two bugs her friend found in the pattern game. The Play Again button. The quest that only made sense in her head. Something had broken in every session.

## That's not right. Let's fix it.

She'd recently watched *Project Hail Mary*, where the sun is slowly dimming and nobody knows why. The hero doesn't panic or guess. He collects data, forms an idea about the cause, tests it, and finds the culprit: a tiny organism feeding on the sun. The debugging is the plot.

A few weeks earlier, she'd brought me a maths answer that was wrong. Instead of redoing the whole sum, we went line by line until we found it: a multiplication mistake on the third line that had thrown off everything after it.

That shift, from "let me redo this" to "let me find where it went wrong", was the moment I'd been waiting for. It showed up in maths before it showed up in a game.

## How she chose what to build

She arrived knowing what she wanted: a game where the player is the debugger. Find the odd one out, the wrong step, or the difference between two pictures.

She wrote the puzzles herself. A pinch of salt slipped into the steps for building a house. "Pour the batter out of the window" hidden in a cake recipe. An owl with two claws instead of three.

A good bug hides among things that look right. You only catch it if you're really reading.

Her first version also asked players to put the remaining steps back in order. She tried it and decided that was too much. The game was about spotting the bug, so she cut the rest.

## The design doc

{{% callout style="bordered" %}}

{{% card %}}

**The Bug Test**

**Mission:** You have to solve the questions to set a high score.

**Variables**\
Score\
Time — 15 minutes

**Rules:** Wrong answer — instant game over.

**Questions and Options**

**Question 1:** Find the odd one out.\
Items: Airplane, Bus, Banana, Bike, Ball\
Options: Airplane / Banana / Ball / Bike\
Answer: Airplane

**Question 2:** Spot the difference.\
Cards: Two cards showing an owl sitting on a tree with the moon above its head. In one picture the owl has two claws. In the other it has three.\
Options: The moon has vanished / There are only two claws / The owl is a different colour

**Question 3:** Choose the wrong step.\
Steps: Add a bit of salt in it / Clean land / Build frame / Build a base / Add roof / Turn on lights / Add electricity / Add doors and windows / Add water system / House ready / Paint house / Finish floors\
Options: Add a bit of salt in it / Finish floors / Clean land / Build base

**Question 4:** Find the odd one out.\
Options: Rain / Rat / Rope / Sunflower

**Question 5:** Spot the difference.\
Cards: Two cards showing a cat sitting on a tree. In one image the cat has two whiskers on each side. In the other it has three.\
Options: There are two extra paws / There are two extra eyes / There are only two whiskers

**Question 6:** Choose the wrong step.\
Steps: Mix atta with baking powder and soda / Gather the ingredients / Let it bake for 30 minutes / Mix curd, oil, and jaggery together / Put the cake in an airfryer / The cake is ready / Pour the batter out of the window / Wait for 10-15 mins / Mix the dry mix with the wet mix / Line the baking cup with oil\
Options: Line the baking cup with oil / Gather the ingredients / Pour the batter out of the window

**Instructions for ChatGPT:** Single HTML file. Black background, white everything else. Lato font. Variables box in large font at top. Title "The Bug Test" centred above variables box. Score based on speed and accuracy. Game over on wrong answer — no options clickable. Play Again button appears on game over — large, resets entire game. Questions shuffled every game. Card questions must show the visual difference — player sees it, it is not written. Next question appears once current question is complete. You Won screen on completion. Mobile and laptop compatible. Answers for ChatGPT reference only.

{{% /card %}}

{{% /callout %}}

Look at Question 3. It's the construction sequence from the very first game she built, now with a bug hidden inside it.

## Design → Build → Ship

The first version still asked players to reorder the steps. One correction prompt, identification only, and the second version was the final one.

Then she played it herself before closing the laptop. The testing habit that once needed a friend was starting to arrive on its own.

**For parents, the boundary that mattered:** she played the game herself and said exactly what was wrong before asking ChatGPT to change anything. "It's broken, fix it" hands the debugging to the AI. "This part does that, and it should do this" keeps it with your child.
{.parent-note}

![](/media/2026/03/TheBugTest-ezgif.com-video-to-gif-converter.webp)

{{< button url="https://the-bug-test.vercel.app/" text="Play Game 👾" align="center" >}}

## What this is actually building

What I keep coming back to is that she cut something that worked. Reordering the steps wasn't broken. It just didn't belong. Many adults can't bring themselves to remove something they've built. She did it at nine, without being asked.

And the maths problem. Starting fresh would have felt easier, but the mistake would have come back.

Debugging is where she learned that fixing things properly is slower than starting over, and worth it. ⚡️

## Your turn

Use this before and after the session.

#### 1. Read first

Read **Debugging and Pokey’s Bridge** together, away from the AI. It's Story 7 of Sabi's book, [Computational Thinking for Pre-Teens](/books/computational-thinking-for-pre-teens/), in the printed and Kindle editions.

#### 2. The concept & Anchor

**The concept:** debugging is finding and fixing mistakes without guessing. The habit to build is: describe before you fix. Not "it's broken" but "what exactly is wrong, and where did it first go wrong?"

That habit works for maths, broken plans and misunderstandings too.

**Try this:** next time something goes wrong, ask them to describe it before touching anything. What happened? When did it start?

**Before the design challenge: a screen-free activity (15–20 minutes)**

{{% callout style="notification" %}}

Prepare a set of instructions for a simple task like getting dressed, making a snack, building something with blocks but introduce three deliberate errors: one wrong step, one step in the wrong order, one missing step.

Ask your child to follow the instructions exactly, even when something seems wrong. After they hit the errors: don't fix anything yet. Ask them to describe each problem precisely: what is wrong, and where did it first appear? Then fix one at a time, testing after each fix.

This is the full debugging process in a physical context: symptom, hypothesis, test, fix. All three bug types: wrong step, wrong order, missing step are also the three question types in The Bug Test. The physical version primes the concept before the game introduces the vocabulary.

{{% /callout %}}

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

#### 7. Beyond games

When a maths answer is wrong, ask them to find the first mistake line by line. Then they can ask AI, "I think I went wrong at line three. Can you ask me a question about it?" instead of asking for the answer.

**Going further**

{{% callout style="notification" %}}

**If your child races through this:**

Give them a real set of instructions: a recipe, an IKEA manual, a board game rulebook and ask them to find three bugs: one wrong step, one missing step, one step that is ambiguous enough to cause a problem. Then ask them to write the fixed version. The constraint: they can only change the minimum necessary to fix each bug. No rewriting the whole thing. Minimum intervention is the debugging discipline.

**If your child needs more time:**

Focus on the describe-before-fix discipline rather than the game. Give them something broken in daily life: a toy that doesn't work, a recipe that went wrong, a plan that fell apart and practise the symptom-hypothesis-test sequence verbally before any fixing happens. The concept doesn't need a screen to land. It needs precision of language.

{{% /callout %}}

---

*New here? Start with the series introduction. [Parent's Guide: Computational Thinking for Pre-Teens](/how-to-teach-computational-thinking-to-pre-teens-introduction/15138/ "Introduction")*
