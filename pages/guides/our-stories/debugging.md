---
title: "Debugging: That’s not right. Let’s fix it."
date: "2026-03-24T09:00:05+05:30"
lastmod: "2026-12-24T12:00:00+05:30"
url: "/guides/computational-thinking-activities/our-stories/debugging/"
aliases: ["/guides/how-parents-can-teach-computational-thinking-to-pre-teens/our-stories/debugging/"]
type: "pages"
layout: "story"
author: "dhara-shah"
excerpt: "Every session had produced something broken. Post seven is where we stopped treating that as a side effect and made it the point."
image: "/media/2026/04/debugging.webp"
story_number: 7
story_order: 7
activity: "/how-to-teach-computational-thinking-to-pre-teens-debugging/15198/"
read_next: "/guides/computational-thinking-activities/our-stories/decomposition/"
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

<!--tail-->

New here? Start with the series introduction. [Parent's Guide: Computational Thinking for Pre-Teens](/how-to-teach-computational-thinking-to-pre-teens-introduction/15138/ "Introduction")
