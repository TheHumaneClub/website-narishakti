---
title: "6. Loops"
date: "2026-03-24T09:30:35+05:30"
lastmod: "2026-06-05T15:12:34+05:30"
slug: "how-to-teach-computational-thinking-to-pre-teens-loops"
url: "/how-to-teach-computational-thinking-to-pre-teens-loops/15182/"
wp_id: 15182
type: "posts"
author: "dhara-shah"
categories: ["how-parents-can-teach-computational-thinking-to-pre-teens"]
excerpt: "She was two years old the first time she understood loops. She just called it \"Aa papa.\" It meant up and down. What it actually meant was: do this again, keep doing it, I'll tell you when to stop."
image: "/media/2026/03/loops.webp"
aliases: ["/how-to-teach-computational-thinking-to-kids-ages-8-10-6-loops/15182/", "/how-to-teach-computational-thinking-to-pre-teens-loops/"]
previous: "/how-to-teach-computational-thinking-to-pre-teens-conditions/15181/"
next: "/how-to-teach-computational-thinking-to-pre-teens-debugging/15198/"
---

She was two years old the first time she understood loops. She just called it "Aa papa." It meant up and down. What it actually meant was: do this again, keep doing it, I'll tell you when to stop.

---

## Again and again

A loop is an action that repeats until something stops it.

When Sabi was a toddler, her grandparents would hold a blanket between them and bounce her up and down in it. Every time they stopped, she'd say: "Aa papa. Aa papa. Aa papa." She understood the loop: keep doing it until I tell you to stop.

I also showed her a recipe. You stir cake batter not five times or ten times, but until it's the right consistency. Some loops run a set number of times. Others run until something becomes true. That's where it gets interesting, and she built it into her game before I'd named it.

## How she chose what to build

She came with two ideas. The first was a game about a person getting healthy through food and exercise. She thought about it for a few minutes and put it aside: she didn't know enough about nutrition, and didn't want to guess and get it wrong. I hadn't prompted that.

So she went somewhere she knew. She'd spent hours on a [Math Playground](https://www.mathplayground.com/) game where a duck collects coins, builds strength and swims in tournaments. She decided to rebuild it.

I was fine with that, because what she added was her own: three things that stop the duck swimming. It hits an obstacle, a crocodile eats it, or it gets out of the water for food.

## The design doc

{{% callout style="bordered" %}}

{{% card %}}

**The Duck Champion**

**Mission**: Make your duck the best swimmer in the world. Your duck has to learn many new things. But to keep going, your duck needs to keep eating special energy coins. You have to compete with other ducks in order to become the champion.

**Variables**

Money\
Energy\
Swimming level

**Unexpected Variables**

\- You might encounter a crocodile\
- You might dash into a tree\
- You might need to make your duck go inside the river properly, where you will encounter a cave

You can move your duck with the arrow keys. In the middle of swimming, crocodiles, boards of wood, or trees might come your way. You must skillfully avoid them. If you collect enough coins from races, you will be able to afford swimming training. While practising swimming inside the river, you might encounter coins. You must collect those coins.\
In practice, there should be two training areas. One should be in the water with the head up, and another should be underwater with the head under it. The loop in this is that the duck should be continuously swimming. The duck cannot stop until it hits something, gets eaten by a crocodile, or gets out of the water to eat food.

**Instructions for ChatGPT:**\
Single HTML file. Yellow duck. Black and white river background. Mission clearly written at top. Player can see training area and duck position. Unexpected variables appear randomly. Game over if duck crashes. Four arrow keys for movement. Tournament button top left — clicking it adds black and white competitor ducks to the same obstacle course. Variables box below mission showing energy, money, and swimming level. Tournament win increases swimming level by one. Food Corner box — drag duck there and click Food to drop grains. Each feed costs 15₹ and increases energy by 30 pts. Game Over line and Play Again button appear on game end. Player wins by reaching level 15. First place in tournament increases level by one. Practice button appears after tournament. Instructions button shows player rules. Duck should look like a proper animated duck. River, crocodile, and obstacles should look realistic.

{{% /card %}}

{{% /callout %}}

The duck cannot stop swimming until one of those three things happens. She didn't call them stopping conditions. She just knew, from years as a player, what should end the loop.

## Design → Build → Ship

She knew exactly what she was building before she opened ChatGPT, and it showed. This was the most ambitious game so far, with arrow keys, tournaments, obstacles, food and fifteen levels, and it came together without the false starts of earlier sessions.

**For parents, the boundary that mattered:** she knew what she was building, including what would stop the loop, before ChatGPT was opened. If your child can't yet say what repeats and what ends it, keep the AI closed a little longer. Otherwise it will decide for them.
{.parent-note}

![](/media/2026/03/TheDuckChampion-ezgif.com-optimize.webp)

{{< button url="https://the-duck-champion.vercel.app/" text="Play Game 👾" align="center" >}}

## What this is actually building

At two, she knew she wanted something to keep happening, and that she decided when it stopped. Seven years later she designed a duck that swims until something stops it.

What this session added was doing it on purpose, by asking two questions before building: what repeats, and what ends it? Get those right and your loop won't run forever or stop too soon.

Loops is where the "Aa papa" finally had a name. ⚡️

## Your turn

Use this before and after the session.

#### 1. Read first

Read **Loops and Practizania** together, away from the AI. It's Story 6 of Sabi's book, [Computational Thinking for Pre-Teens](/books/computational-thinking-for-pre-teens/), in the printed and Kindle editions.

#### 2. The concept & Anchor

**The concept:** a loop is an action that repeats until something stops it. What stops it can be a number (do this five times) or a state (do this until something becomes true).

Your child already lives in loops, like their morning routine. This session asks them to design the stopping point on purpose.

**Try this:** ask them to find three loops in their day. What stops each one, a number or a state? What if it never stopped? That's an infinite loop, one of the most common bugs in programming.

**Before the design challenge: a screen-free activity (15 minutes)**

{{% callout style="notification" %}}

Give your child a repetitive physical task: sorting cards, stacking blocks, folding paper and ask them to narrate it as a loop while doing it. 'I am running iteration one. Condition: not yet done. Action: fold. Check condition. Not done. Running iteration two.'

Track which iteration you're on. Track the condition at each step. Then, mid-loop, change the stopping condition. If the original stopping condition was 'until the pile is empty', change it to 'stop after exactly five.' What happens to the loop? Does it run longer or shorter? What if the new stopping condition is never met?

This makes the abstract concrete: an iteration counter, a changing stopping condition, and the experience of a loop that runs too long. All three before a screen opens.

{{% /callout %}}

#### 3. Think first

Before anything is opened, your child writes these five lines on paper or in a doc:

{{% callout style="bordered" %}}

1. **What am I building?** A game about ______, something they've played or done many times.
2. **What repeats?** The one action that happens again and again.
3. **What stops it?** At least two things. For each: is it a number (after five times) or something becoming true (until you hit something)?
4. **What changes each time round?** Energy, score, speed, level, or something of your own.
5. **How does it end?** You win when ______. The game is over when ______.

{{% /callout %}}

Line 3 is where the thinking is. Ask, "What if that never happens?" and give them time.

#### 4. Prompt second

**First, in [ThinkFirst](https://forms.gle/JvNKwuLFxz8W5Fe48):** choose **Creative projects** and let them talk through their loop. Spotting a loop that never ends is up to them.

Two lines worth adding to your **Stop** list in ThinkFirst:

- Deciding when my loop should stop
- Inventing rules or levels for my game

**Then build it, with you beside them.** ThinkFirst doesn't write code, so open ChatGPT or another AI tool. Your child fills in the blanks, pastes this, and adds their design underneath:

{{% callout style="bordered" %}}

```text
Build a game from my design below, as a single HTML file in black and white that works on a phone.

The player keeps ______ again and again. It stops only when ______. After each round, ______ changes. The player wins when ______.

Use only my rules and my stopping conditions. Don't add your own. If my loop could run forever, tell me, and let me decide how to stop it. When I report a bug, fix only that bug.

My design:
```

{{% /callout %}}

When they test it, ask them to try every way of stopping the loop, one at a time.

#### 5. Watch for

**Green flags.** Resist the urge to jump in when you see these:

- They say "it loops until…", not just "it keeps going".
- They ask what happens if it never stops.
- They spot a loop at home without being asked.

**Red flags,** and what you can say:

- They say "it just keeps going" and want the AI to sort out the rest. *"When should it stop? How will the game know?"*
- They pick a topic they know little about and let the AI fill in the details. *"What's something you know really well from the inside?"*

#### 6. Remix & Teach

**Remix (5–10 minutes):** swap "until you crash" for "ten laps". Does the game feel different?

**Teach:** ask them to explain to someone else, "What's a loop in your day, and what makes it stop?"

#### 7. Beyond games

When learning spellings or tables, ask them to decide when they're done first: "I'll practise until I get all ten right twice." AI can quiz them, but that decision stays theirs.

**Going further**

{{% callout style="notification" %}}

**If your child races through this:**

Ask them to design a second loop for the duck game with a different type of stopping condition: if the first loop stops on a state (hit something), the second should stop on a count (complete exactly five laps). Then ask: which type of stopping condition is harder to design? Why? The answer reveals something about the difference between counted loops and conditional loops that no explanation can produce as well as the comparison itself.

**If your child needs more time:**

Stay with the physical loop narration activity longer. Run it three or four times with different tasks and different stopping conditions. The concept needs to be felt in the body, actually experiencing an iteration count, actually changing a stopping condition mid-loop, before it becomes abstract enough to design around. Don't open the design challenge until the physical version has produced at least one 'what happens if it never stops?' moment.

{{% /callout %}}

---

*New here? Start with the series introduction. [Parent's Guide: Computational Thinking for Pre-Teens](/how-to-teach-computational-thinking-to-pre-teens-introduction/15138/ "Introduction")*
