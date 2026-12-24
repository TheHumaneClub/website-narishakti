---
title: "Cause and effect: Half a day, three prompts, one bug"
date: "2026-03-24T11:00:28+05:30"
lastmod: "2026-12-24T12:00:00+05:30"
url: "/guides/computational-thinking-activities/our-stories/cause-and-effect/"
aliases: ["/guides/how-parents-can-teach-computational-thinking-to-pre-teens/our-stories/cause-and-effect/"]
type: "pages"
layout: "story"
author: "dhara-shah"
excerpt: "Some sessions are breakthroughs. Some are three days of rebuilding the same game until it's good enough. And some are half a day, three prompts, one bug, and a clean finish."
image: "/media/2026/03/cause-effect.webp"
story_number: 4
story_order: 4
activity: "/how-to-teach-computational-thinking-to-pre-teens-cause-effect/15177/"
read_next: "/constraints-vs-freedom/15188/"
---

Some sessions are breakthroughs. Some are three days of rebuilding the same game until it's good enough. And some are half a day, three prompts, one bug, and a clean finish.

---

## Every action has a reaction

Cause and effect is an action and what follows from it. Pull a block from the base of a tower and the tower falls. Push one domino and the whole chain goes.

Every child knows this, so I wasn't sure there was enough here for a whole session. What I didn't expect was the gear chains.

I asked her: what's the difference between a cause and a coincidence?

"A cause actually makes the thing happen. A coincidence just happens at the same time."

That's one of the most important ideas in science and data. At nine you don't need the big words for it. You just need to feel the difference between "this happened because of that" and "these two things happened together."

## How she chose what to build

The idea came quickly: a prediction game where you see an action and pick the reaction, with three levels and robots to race.

When she came back with her questions, I pushed back. The Medium and Hard ones were too obvious. You could answer them without thinking.

She returned with science questions and gear chains. She'd done lots of mechanical puzzles online, so the logic of connected gears was already comfortable in her head.

## The design doc

{{% callout style="bordered" %}}

{{% card %}}

**Prediction Racers**

**Mission**: Predict everything before the robots do. You have to beat your robot competitors by being fast and accurate.

**Three levels:** Easy, Medium, Hard. Complete all three to become the Reaction Racers champion and win a trophy.

**Level 1 — Easy**

Question 1: Action = pulled out a block from the base of a building. Reaction = ?\
Options: The building fell / The building is erect / The building is wobbly

Question 2: Action = turned a gear clockwise. That gear is connected to another gear. Reaction = ?\
Options: The other gear turned clockwise / The other gear turned anti-clockwise / The other gear didn't turn at all

Question 3: Action = pulling a rope in a game of tug of war. Reaction = ?\
Options: Makes no difference in the game / Makes the other side topple over / Helps your team win the game

**Level 2 — Medium**

Question 1: Action = turned a gear clockwise, connected to another gear, connected to yet another gear. Reaction = ?\
Options: The last gear turned clockwise / The last gear turned anti-clockwise / The last gear didn't turn at all

Question 2: Action = you mix baking soda and vinegar. Reaction = ?\
Options: Carbon dioxide is formed / Oxygen is formed / Nitrogen is formed

Question 3: Action = you mix vinegar and milk. Reaction = ?\
Options: The milk turns sour / The milk becomes paneer / The milk becomes dried up

**Level 3 — Hard**

Question 1: Action = pushing one domino in a chain of equidistant dominos. Reaction = ?\
Options: All the dominos fall / No dominos fall / Neither

Question 2: Action = turned a gear connected to three other gears in a chain, anticlockwise. Reaction = ?\
Options: The last gear turns anti-clockwise / The last gear turns clockwise / Neither

Question 3: Action = plant receives sunlight and water. Reaction = ?\
Options: The plant becomes dried up / The plant produces food / The plant's roots start rotting

**Instructions for ChatGPT**

\- Make this a single HTML file\
- There should be a black background.\
- The Level name should be written on the top, in the middle\
- There should be a Play Again button underneath the question in the middle\
- If the player makes a mistake, the game should end immediately\
- Once the game ends, the user should not be able to click any option.\
- If the game ends, a white GAME OVER should appear\
- When the player clicks the play again button, the GAME OVER should vanish\
- The questions should keep getting shuffled\
- Don't change or replace my questions.\
- The play again button should be big and noticeable.\
- The play again button should be tappable when the game is over\
- When the player clicks the play again button, the game should restart

{{% /card %}}

{{% /callout %}}

Look at the gears. In Level 1, one gear turns another. In Level 2, there are three in a chain. In Level 3, there are four. It's the same rule every time, but you have to follow it further. That's not a harder question. It's a deeper one.

## Design → Build → Ship

The first version came back clean. A second prompt fixed a detail in the progress bar, and a third fixed the confetti, which was falling from below the game instead of from the top of the screen.

She hadn't spotted that one. I pointed it out, and she described exactly what was wrong and fixed it in one prompt.

**For parents, the boundary that mattered:** I pointed at the bug, but I didn't describe it to ChatGPT or fix it. She put into words what was wrong and gave the instruction herself. You can help your child notice. Leave the explaining to them.
{.parent-note}

I keep seeing this: she's good at fixing things, but doesn't always spot them first. Playing your own game as a player is still new to her. I don't think it's a problem to solve. It's just where she is.

Her own note on what changed: *"I have changed the questions to science based questions. The confetti is a bright color. I have also added complex gear based problems on every level."*

![](/media/2026/04/PredictionRacers1-ezgif.com-video-to-gif-converter.webp)

{{< button url="https://prediction-racers.vercel.app/" text="Play Game 👾" align="center" >}}

## What this is actually building

Nothing dramatic happened this session, and that's the point.

Sequencing took a full day, twelve prompts and tears. Categorisation took three days. This took half a day. She wrote the design doc without being asked and improved her questions without arguing. The habits that were painful at first are becoming automatic.

The easy sessions only exist because the hard ones came first.

Cause and effect. ⚡️

<!--tail-->

New here? Start with the series introduction. [Parent's Guide: Computational Thinking for Pre-Teens](/how-to-teach-computational-thinking-to-pre-teens-introduction/15138/ "Introduction")
