---
title: "10. Variables"
date: "2026-03-24T07:30:46+05:30"
lastmod: "2026-06-05T15:16:35+05:30"
slug: "how-to-teach-computational-thinking-to-pre-teens-variables"
url: "/how-to-teach-computational-thinking-to-pre-teens-variables/15201/"
wp_id: 15201
type: "posts"
author: "dhara-shah"
categories: ["how-parents-can-teach-computational-thinking-to-pre-teens"]
excerpt: "Ten sessions in, she stopped waiting for feedback and started giving it to herself. She found the bug, removed the redundant penalty, argued back on the arrow keys, and proposed the better solution. I hadn't suggested any of it."
image: "/media/2026/04/variables.webp"
aliases: ["/how-to-teach-computational-thinking-to-kids-ages-8-10-10-variables/15201/", "/how-to-teach-computational-thinking-to-pre-teens-variables/"]
previous: "/how-to-teach-computational-thinking-to-pre-teens-abstraction/15200/"
next: "/how-to-teach-computational-thinking-to-pre-teens-functions/15202/"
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

## Your turn

Use this before and after the session.

#### 1. Read first

Read **Variables and Tetu’s Bewildering Day** together, away from the AI. It's Story 10 of Sabi's book, [Computational Thinking for Pre-Teens](/books/computational-thinking-for-pre-teens/), in the printed and Kindle editions.

#### 2. The concept & Anchor

**The concept:** a variable is a container that holds a value that can change, like score, time or energy. Children have used them in games for years. Now build a game where you can't miss them.

**Try this:** find five variables in the room, like the temperature or the number of people. What's the value now, and what could change it?

**Before the design challenge: a screen-free activity (10 minutes)**

{{% callout style="notification" %}}

Play a short version of any game you have at home: a card game, a board game, anything with a score or resource. While playing, narrate the variables out loud. 'The score variable is now 4. The time variable has 3 minutes left. The energy variable just dropped by 10.'

Make the invisible visible. This takes ten minutes and makes the concept feel concrete. Variables aren't abstract, they're things already present in every game ever played. The narration is the whole activity.

{{% /callout %}}

#### 3. Think first

Before anything is opened, your child writes these five lines on paper or in a doc:

{{% callout style="bordered" %}}

1. **What am I building?** A simple game where the player has to ______.
2. **What's my main variable?** Its name, and what it starts at.
3. **What changes it?** What makes it go up, and what makes it go down.
4. **What changes between levels?** Pick one thing, like speed, and say how much it changes.
5. **How does it end?** You win when ______ reaches ______. The game is over when ______.

{{% /callout %}}

Line 3 is where the thinking is. Keep the game small, so they can watch the variable doing its work.

#### 4. Prompt second

**First, in [ThinkFirst](https://forms.gle/JvNKwuLFxz8W5Fe48):** choose **Creative projects** and let them talk through their game. Deciding what changes, and by how much, stays with them.

Two lines worth adding to your **Stop** list in ThinkFirst:

- Choosing my variables or their numbers for me
- Adding extra rules or penalties to my game

**Then build it, with you beside them.** ThinkFirst doesn't write code, so open ChatGPT or another AI tool. Your child fills in the blanks, pastes this, and adds their design underneath:

{{% callout style="bordered" %}}

```text
Build a simple game from my design below, as a single HTML file in black and white. It must work with touch on a phone and with arrow keys on a laptop.

Show ______ on screen the whole time. It goes up when ______ and down when ______. The player wins when ______. The game is over when ______.

Use only my variables and my numbers. Don't add penalties, lives or features I didn't ask for. If a number is missing, ask me.

My design:
```

{{% /callout %}}

Let them play it first, on their own, and tell you what needs changing before you say anything.

#### 5. Watch for

**Green flags.** Resist the urge to jump in when you see these:

- They point out a variable in real life, like price or mood, without being asked.
- They change a number because the game felt unfair or too easy.
- They disagree with your suggestion and can say why.

**Red flags,** and what you can say:

- They ask the AI what the numbers should be. *"Try one. Play it. Was it too easy or too hard?"*
- They wait for you or the AI to say what's wrong. *"You're the player now. What annoyed you?"*

#### 6. Remix & Teach

**Remix (5–10 minutes):** double one number and play again. Did what they predicted happen?

**Teach:** ask them to explain to someone else, "What's a variable? Show me one in this room."

#### 7. Beyond games

In a science experiment or a pocket money plan, ask them to name what's changing and guess what will happen before they check. They can ask AI why their guess was off afterwards.

**Going further**

{{% callout style="notification" %}}

**If your child races through this:**

Ask them to find a game they know well and audit every variable in it. Not just the visible ones on screen but the invisible ones the game is tracking. Lives, level progress, spawn rates, difficulty curves. Then ask: which variable has the most influence on whether the player wins or loses? Why? This is the systems thinking version of variables, i.e. understanding which containers matter most.

**If your child needs more time:**

Stay with physical variables before designed ones. Pick any system in daily life: a plant being watered, a budget being spent, a schedule being followed and track one variable for a day. Write it down three times. What changed? What caused the change? The concept needs to feel like observation before it becomes design.

{{% /callout %}}

---

New here? Start with the series introduction. [Parent's Guide: Computational Thinking for Pre-Teens](/how-to-teach-computational-thinking-to-pre-teens-introduction/15138/ "Introduction")
