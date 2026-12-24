---
title: "Patterns: She already knew patterns"
date: "2026-03-24T12:00:00+05:30"
lastmod: "2026-12-24T12:00:00+05:30"
url: "/guides/computational-thinking-activities/our-stories/patterns/"
aliases: ["/guides/how-parents-can-teach-computational-thinking-to-pre-teens/our-stories/patterns/"]
type: "pages"
layout: "story"
author: "dhara-shah"
excerpt: "She said she already knew patterns. She was right. But knowing a pattern and explaining why it exists are two different things."
image: "/media/2026/03/patterns-cover.webp"
story_number: 2
story_order: 2
activity: "/how-to-teach-computational-thinking-to-pre-teens-patterns/15147/"
read_next: "/guides/computational-thinking-activities/our-stories/sorting/"
---

She said she already knew patterns. She was right. But knowing a pattern and explaining why it exists are two different things.

---

She'd barely closed the construction game before she asked what was next. I told her: patterns.

"I already know patterns," she said. "We do them in math all the time."

She was right. Teaching something to someone who thinks they already know it is harder than teaching something new. So instead of explaining what a pattern is, I had to find the question she hadn't asked yet.

## Spotting a pattern is easy. Explaining one is harder.

Sabi had been spotting patterns for years: in Olympiad problems, in music, in supermarket barcodes, and in leaves on our walks (Gulmohar leaves pair evenly along the stem, while Jacaranda leaves have one extra at the tip).

What she hadn't asked was why a pattern exists, and when it breaks.

So I asked her: what's the difference between a pattern you can predict and a pattern you can explain?

"Predicting is just... seeing what comes next. Explaining is knowing why."

Exactly. If your child gets there quickly, ask for a pattern they can predict but can't yet explain. Nature is full of them. That gap is where the session lives.

Then I used one from home. When her baby sister Vasuda was born, I tracked her feeds, sleep and diapers for twelve weeks, more than 3,000 rows of data. Sabi had seen the charts on my laptop. In them I'd found that on evenings when Vasuda had two back-to-back feeds between 8pm and 10:30pm, her first stretch of sleep was consistently 90 minutes longer.

I asked Sabi if she'd noticed.

"I remember you saying she'd had a good evening. And then she slept well."

"Right. So you noticed it too. You just hadn't looked at why."

"Because she'd tanked up?"

"Exactly."

Some patterns are perfectly regular, like a number sequence. Others, like a baby's feeding, are a real signal hidden in noise. Learning to tell them apart, and to ask why, is how experts see what beginners miss. It's also how computers learn to recognise faces and filter spam.

"So we're going to build a game around it," I said. She didn't need much convincing.

## How she chose what to build

Day two, she sat down with her notebook already open.

"I want to do number patterns," she said. "Like the Olympiad questions."

She'd been solving them in competitions for three years, and knew what made them hard: sequences that look simple but aren't, where you have to find the rule behind the gaps. She wanted to challenge other kids the same way.

I didn't redirect this one. I just asked her to write it down first.

## The design doc

Twenty minutes later she had three levels, each with five questions she'd written herself, a timer and shuffled questions.

She also wanted two robots racing the player, with progress bars. If a robot finished first, you lost. Nobody had suggested an opponent.

Here is exactly what she wrote:

{{% callout style="bordered" %}}

{{% card %}}

**Find the Pattern**

**Mission**: You have to find the correct pattern / number in order to set a high score. You have to set a high score by solving all of these questions correctly. If you make a mistake, the game ends.

There are three levels. Level 1 — Easy. Level 2 — Medium. Level 3 — Hard.

**Level 1 — Easy**

1\. What are the next numbers in this pattern? 1, 3, 6, 10, 15, \_\_\_, \_\_\_\
2. What are the next numbers in this pattern? 1, 3, 5, 7, 9, \_\_\_, \_\_\_\
3. What is the pattern? 2, 4, 6, 8, 10…\
4. Which letter comes next? A, C, E, G, \_\_\_, \_\_\_\
5. Which letter comes next? V, X, \_\_\_

**Level 2 — Medium**

1\. What is the pattern? 1, 2, 5, 16, 64…\
2. Which numbers come next? 1, 4, 10, 20, \_\_\_, \_\_\_\
3. Which letter comes next? A, E, H, L, \_\_\_\
4. What is the pattern? A, D, G, J…\
5. What are the next colours in this pattern? Red, Yellow, Green, Blue, Orange, \_\_\_, \_\_\_

**Level 3 — Hard**

1\. Which number comes next in this pattern? 1, 2, 5, 16, 64…\
2. What letter comes next in this pattern? A, G, N, \_\_\_\
3. What pattern can you see in this triangle? (Pascal's triangle — picture to be inserted)\
4. What letters come next? AB, FG, KL, PQ, \_\_\_, \_\_\_\
5. What comes next? 1, 5, 15, 35, \_\_\_, \_\_\_

**Rules:** If player gives wrong answer, game ends.

**Instructions:**\
- Make this as a single browser HTML.\
- There should be white buttons and the background should be black.\
- The questions should be in MCQ format. There should be 4 options to choose from.\
- There is a timer for 15 minutes on each level.\
- Do not add/ modify/ or change the questions\
- Once the game is over, show a big button called “Play Again”\
- Make sure to shuffle the questions at each level.\
- The levels should be clearly visible\
- Once the game is over, the user should not be able to click any option.\
- This game should be built for a mobile phone screen however, it should be usable on a laptop too.\
- If the user makes a mistake, the game gets over

{{% /card %}}

{{% /callout %}}

Look at the Level 3 questions. She knew exactly how hard to make them, because she'd been stumped by questions like these herself.

## Design → Build → Ship

On day one, her long, tangled instructions took twelve attempts to get right. This time she'd put all the thinking into the design doc, so the prompt could be one line, with the doc pasted under it:

{{% callout style="bordered" %}}

```text
Make a pattern quiz game as a single HTML file
```

{{% /callout %}}

The first version was good. Then she asked for emojis, a small change.

The AI changed the questions. It swapped her carefully built sequences for simpler ones, and broke the confetti too.

She was frustrated, then curious. She pulled the prompt apart, separated how the game should look from what it should say, and added: *"Do not touch the questions. Only add emoji decorations around them."* It worked.

Afterwards she told me you can't jumble your words with a computer. Instructions for the computer and rules for the player have to be kept clearly apart, or it gets confused.

**For parents, the boundary that mattered:** the questions were hers, and the AI was not allowed to change them. It took one broken build for us to say that out loud. Say it before you start: decorate around my work, but don't rewrite it.
{.parent-note}

![](/media/2026/04/NumberPatterns-ezgif.com-video-to-gif-converter.webp)

{{< button url="https://number-patterns-pi.vercel.app/" text="Play Game 👾" align="center" >}}

## What this is actually building

What stayed with me wasn't the game. It was that she didn't ask me what had gone wrong. She worked it out, then wrote the rule that would stop it happening again: *"Keep emojis only in the celebration screen, not inside the questions."* The tool taught her something I couldn't have.

The robots showed the same thing. From years of playing games, she knew that losing to someone feels different from running out of time. She was designing from her own experience as a player.

Patterns is where she started surprising me. ⚡️

<!--tail-->

New here? Start with the series introduction. [Parent's Guide: Computational Thinking for Pre-Teens](/how-to-teach-computational-thinking-to-pre-teens-introduction/15138/ "Introduction")
