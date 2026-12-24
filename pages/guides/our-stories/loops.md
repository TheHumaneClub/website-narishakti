---
title: "Loops: “Aa papa”"
date: "2026-03-24T09:30:35+05:30"
lastmod: "2026-12-24T12:00:00+05:30"
url: "/guides/computational-thinking-activities/our-stories/loops/"
aliases: ["/guides/how-parents-can-teach-computational-thinking-to-pre-teens/our-stories/loops/"]
type: "pages"
layout: "story"
author: "dhara-shah"
excerpt: "She was two years old the first time she understood loops. She just called it \"Aa papa.\" It meant up and down. What it actually meant was: do this again, keep doing it, I'll tell you when to stop."
image: "/media/2026/03/loops.webp"
story_number: 6
story_order: 6
activity: "/how-to-teach-computational-thinking-to-pre-teens-loops/15182/"
read_next: "/guides/computational-thinking-activities/our-stories/debugging/"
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

<!--tail-->

New here? Start with the series introduction. [Parent's Guide: Computational Thinking for Pre-Teens](/how-to-teach-computational-thinking-to-pre-teens-introduction/15138/ "Introduction")
