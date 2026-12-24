---
title: "Variables: She stopped waiting for feedback"
date: "2026-03-24T07:30:46+05:30"
lastmod: "2026-12-24T12:00:00+05:30"
url: "/guides/computational-thinking-activities/our-stories/variables/"
aliases: ["/guides/how-parents-can-teach-computational-thinking-to-pre-teens/our-stories/variables/"]
type: "pages"
layout: "story"
author: "dhara-shah"
excerpt: "Ten sessions in, she stopped waiting for feedback and started giving it to herself. She found the bug, removed the redundant penalty, argued back on the arrow keys, and proposed the better solution. I hadn't suggested any of it."
image: "/media/2026/04/variables.webp"
story_number: 10
story_order: 10
activity: "/how-to-teach-computational-thinking-to-pre-teens-variables/15201/"
read_next: "/guides/computational-thinking-activities/our-stories/functions/"
---

Ten sessions in, she stopped waiting for feedback and started giving it to herself. She found the bug, removed the redundant penalty, argued back on the arrow keys, and proposed the better solution. I hadn't suggested any of it.

---

## The container and what it holds

A variable is a container that holds something, and the something can change.

I used a glass. Right now it holds water. Pour it out and fill it with juice. Same glass, different contents.

"Like score in my games," she said.

Exactly like score, and time, and energy. She'd been using variables since the construction game. She just hadn't had the name.

I asked for an example outside her games. "Temperature. The weather changes every day but it's always temperature."

## How she chose what to build

This time there was no notebook full of ideas and no false start. She understood it in about five minutes and said: let's just build something.

A penguin catching snowballs. Your score goes up with each catch, and the snowballs fall faster across three levels. Half a day and it was done.

## The design doc

{{% callout style="bordered" %}}

{{% card %}}

**Penguin Fun**

**Mission:** Guide your penguin to catch the snowballs. Set a high score for yourself.

**Variables**: Score

**Rules for the player:** Guide a penguin avatar to catch the snowballs.

**Level 1:** Snowballs fall slowly. The penguin should be able to catch most of them.

**Level 2:** Snowballs fall faster. Some difficulty catching them.

**Level 3:** Snowballs fall fastest. A lot of difficulty catching them.

**Instructions for ChatGPT:** Single HTML file. Black background, white font and buttons. Title "Penguin Fun" centred at top. Current level written below title. Score shown in a box below title. Thin line below the variables box — snowballs fall from this line. Player moves penguin avatar using left and right arrow keys centred in the game. Each caught snowball adds 1 to score. Score of 10 moves player to next level. Instructions button top right — clicking it pauses the game and shows player rules. Cross symbol closes the instructions panel and resumes the game. Mobile phone design. Play Again button restarts game. Complete all three levels — You Won screen with Play Again button.

{{% /card %}}

{{% /callout %}}

It's the simplest design in the series, and that's the point. If the game is about variables, you should be able to see them working.

## Design → Build → Ship

This time I asked her to test her own game first and find what needed fixing.

The arrow keys weren't working properly. She spotted it, described it and fixed it.

Then I asked her to look harder. With the snowballs already falling fast, ending the game after three misses felt like punishment. She removed that rule.

I reminded her the game was meant for a phone, so it should fit inside a phone-sized screen, not just say it works on mobile. She fixed the layout.

Then I told her the arrow keys weren't needed on a phone.

"But players on mobile can't use arrow keys. They'll have no way to move the penguin."

Her answer was to keep the arrow keys for laptops and add touch controls for phones. She'd found the gap in my suggestion and come up with something better.

**For parents, the boundary that mattered:** she tested the game and found its problems before I said anything. And when I did make a suggestion, she was free to say no. Let your child go first, and let them disagree with you and with the AI, as long as they can say why.
{.parent-note}

![](/media/2026/04/PenguinFun-ezgif.com-video-to-gif-converter.webp)

{{< button url="https://penguin-fun-seven.vercel.app/" text="Play Game 👾" align="center" >}}

## What this is actually building

The arrow key argument is what I keep coming back to. She wasn't defending her design. She was defending the player who would be left with no way to play.

She's been building this habit all along: thinking about someone who isn't her, and doesn't know what she knows. I couldn't have taught that directly. It came from being asked about the player again and again, until she started asking first.

Variables is where she stopped waiting for feedback and started giving it to herself. ⚡️

<!--tail-->

New here? Start with the series introduction. [Parent's Guide: Computational Thinking for Pre-Teens](/how-to-teach-computational-thinking-to-pre-teens-introduction/15138/ "Introduction")
