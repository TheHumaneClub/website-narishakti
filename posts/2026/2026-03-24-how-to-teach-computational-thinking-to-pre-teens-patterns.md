---
title: "Real pattern or just luck?"
date: "2026-03-24T12:00:00+05:30"
lastmod: "2026-06-05T15:02:06+05:30"
slug: "how-to-teach-computational-thinking-to-pre-teens-patterns"
url: "/how-to-teach-computational-thinking-to-pre-teens-patterns/15147/"
wp_id: 15147
type: "posts"
author: "dhara-shah"
categories: ["how-parents-can-teach-computational-thinking-to-pre-teens"]
excerpt: "She said she already knew patterns. She was right. But knowing a pattern and explaining why it exists are two different things."
image: "/media/2026/03/patterns-cover.webp"
aliases: ["/how-to-teach-computational-thinking-to-kids-ages-8-10-2-patterns-2/15147/", "/how-to-teach-computational-thinking-to-kids-ages-8-10-2-patterns/15147/", "/how-to-teach-computational-thinking-to-pre-teens-patterns/"]
layout: "activity"
play_url: "https://number-patterns-pi.vercel.app/"
card_order: 2
card_label: "Patterns"
card_time: "15 min"
card_need: "Paper and a pen"
card_group: "pen"
steps:
  - "On separate slips, write 2, 4, 6, 8 and A, C, E, G and 1, 4, 9, 16."
  - "Add two messy ones, like this week’s temperatures."
  - "Your child sorts them: real pattern, or just luck?"
extra: "Also try: what would break the pattern?"
ask: "What would you need to see to be sure?"
learning: "to check a pattern before believing it."
main:
  steps:
    - do: "Write these on 3 slips of paper."
      items:
        - "2, 4, 6, 8"
        - "A, C, E, G"
        - "1, 4, 9, 16"
    - do: "Make 2 more slips with messy sets."
      say: "For example: this week’s temperatures, or the last two digits of 5 cars you saw today."
    - do: "Mix them up. Your child sorts them: real pattern, or just luck?"
      say: "Say, “How do you know?” after each one."
    - do: "For each real pattern, ask what comes next."
      say: "Then ask, “What would break this pattern?”"
  stuck: "“How do you get from the first one to the second one?”"
  working: "they can tell you the rule, not only the next number."
  answers_heading: "Answers"
  answers:
    - "2, 4, 6, 8: add 2 each time. Next is 10."
    - "A, C, E, G: skip one letter each time. Next is I."
    - "1, 4, 9, 16: 1 × 1, 2 × 2, 3 × 3, 4 × 4. Next is 25."
    - "Temperatures and car numbers: usually luck. If your child finds a rule, test it on every number."
  too_easy: "They write one pattern and one lucky set, and you have to say which is which."
  too_hard: "Start with clapping. Clap, clap, stamp. Clap, clap, stamp. What comes next?"
another:
  name: "The number sheet"
  steps:
    - do: "Print the sheet, and keep page 2 with you."
      say: "Page 2 has the answers."
    - do: "Your child looks at each of the 8 rows."
      say: "Some follow a rule. Some are just luck. They tick one."
    - do: "If it’s a pattern, they write the rule and the next number."
      say: "For example: 1, 3, 6, 10, 15, 21. Add 2, then 3, then 4, then 5, then 6. The next one is 28."
    - do: "Check it together."
      say: "If they found a different rule, test it on every number in the row. If it works each time, it’s a good rule too."
  sheet: "/downloads/pattern-or-just-luck.pdf"
  sheet_label: "Download the number sheet (free PDF)"
  stuck: "“Can your rule tell me the next number?”"
  too_easy: "They write 3 rows for you: two with a rule, and one made by rolling a dice."
  too_hard: "Start with 5, 10, 15, 20 and 10, 9, 8, 7. What comes next, and why?"
story: "/guides/computational-thinking-activities/our-stories/patterns/"
try_next: "/how-to-teach-computational-thinking-to-pre-teens-categorization/15161/"
---

**Before the design challenge: a screen-free activity (15 minutes)**

{{% callout style="notification" %}}

Write five sequences on separate pieces of paper. Include three that follow a strict mathematical rule (2, 4, 6, 8 / A, C, E, G / 1, 4, 9, 16) and two that are messier, like a week's daily temperatures, or the number of goals scored in five consecutive matches.

Ask your child to sort them into two groups: real patterns and coincidences. Then ask: what would you need to see to be certain which group the messy ones belong in? How many more data points? What would break the pattern?

This is the predicting vs explaining distinction made physical before it becomes abstract.

{{% /callout %}}

<!--game-->

Use this before and after the session.

#### 1. Read first

Read **Patterns and the Trio’s Fight** together, away from the AI. It's Story 2 of Sabi's book, [Computational Thinking for Pre-Teens](/books/computational-thinking-for-pre-teens/), in the printed and Kindle editions.

#### 2. The concept & Anchor

**The concept:** a pattern is a repeating structure. Your child already spots them. This session moves them from spotting to explaining: why does it repeat, and when does it break?

A real, slightly messy example works best: sports results, a week of weather or their reading log.

**Try this:** ask them to find a pattern from your own week. Can they predict what comes next? Can they explain why? If they get quick at it, show them something that might just be coincidence, and ask what they'd need to see to be sure.

#### 3. Think first

Before anything is opened, your child writes these five lines on paper or in a doc:

{{% callout style="bordered" %}}

1. **What am I building?** A quiz where the player finds what comes next in ______.
2. **What are my questions?** At least five, written by them, each with its answer.
3. **What's the rule behind each one?** One sentence each. If they can't say it, the question isn't ready.
4. **What can change?** The level, the timer, the order of the questions, or something of your own.
5. **How does it end?** You win when ______. The game is over when ______.

{{% /callout %}}

Line 3 is where the thinking is. Predicting the next number is easy. Explaining why is the point.

#### 4. Prompt second

**First, in [ThinkFirst](https://forms.gle/JvNKwuLFxz8W5Fe48):** choose **Creative projects** and let them talk through their questions and rules. To check facts about a real pattern, like leaves or cricket scores, switch to **Curiosity & research**.

Two lines worth adding to your **Stop** list in ThinkFirst:

- Writing or changing my quiz questions
- Telling me the rule behind my pattern

**Then build it, with you beside them.** ThinkFirst doesn't write code, so open ChatGPT or another AI tool. Your child fills in the blanks, pastes this, and adds their design underneath:

{{% callout style="bordered" %}}

```text
Build a pattern quiz from my design below, as a single HTML file in black and white that works on a phone.

Each question has four options. The player wins when ______. The game is over when ______.

Use my questions and answers exactly as I wrote them. Don't add, change or simplify any of them. If you think an answer is wrong, tell me and let me check it. When I ask for a change, change only that.

My design:
```

{{% /callout %}}

Afterwards, ask someone else to play it and watch quietly. When Sabi's friend played hers, two bugs showed up that she'd missed.

#### 5. Watch for

**Green flags.** Resist the urge to jump in when you see these:

- They can tell you why something comes next, not just what.
- They invent a harder question on their own.
- They test their question on you to see if you get stuck.

**Red flags,** and what you can say:

- They ask the AI to write the questions. *"I want to try your questions, not the computer's. Make one that would stump me."*
- They accept the AI's answer without checking. *"Can you show me the rule? Does it work for every number in the row?"*

#### 6. Remix & Teach

**Remix (5–10 minutes):** make a question that looks like it follows one rule but really follows another.

**Teach:** ask them to explain to someone else, "What's the difference between guessing what comes next and knowing why?"

{{% details summary="Beyond games" %}}

In maths homework, ask them to write down what they think the rule is first. Then they can ask, "Here's my rule. Where does it break?" instead of "What's the answer?"

{{% /details %}}

{{% details summary="If your child races through this" %}}

Ask them to design two additional Level 3 questions: harder than the ones already there, using a rule that governs the gaps between gaps rather than the numbers themselves. They should be able to explain why their question is harder than the existing ones.

{{% /details %}}

{{% details summary="If your child needs more time" %}}

Stay with physical patterns before number patterns. Clap rhythms, tile patterns on a floor, anything with a repeating structure they can feel before they have to identify the rule abstractly. The concept needs to be obvious in the body before it moves to the head.

{{% /details %}}
