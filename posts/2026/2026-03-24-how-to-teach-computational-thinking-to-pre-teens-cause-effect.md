---
title: "What happened next?"
date: "2026-03-24T11:00:28+05:30"
lastmod: "2026-06-05T15:05:40+05:30"
slug: "how-to-teach-computational-thinking-to-pre-teens-cause-effect"
url: "/how-to-teach-computational-thinking-to-pre-teens-cause-effect/15177/"
wp_id: 15177
type: "posts"
author: "dhara-shah"
categories: ["how-parents-can-teach-computational-thinking-to-pre-teens"]
excerpt: "Some sessions are breakthroughs. Some are three days of rebuilding the same game until it's good enough. And some are half a day, three prompts, one bug, and a clean finish."
image: "/media/2026/03/cause-effect.webp"
aliases: ["/how-to-teach-computational-thinking-to-kids-ages-8-10-4-cause-effect/15177/", "/how-to-teach-computational-thinking-to-pre-teens-cause-effect/"]
layout: "activity"
play_url: "https://prediction-racers.vercel.app/"
card_order: 4
card_label: "Cause and effect"
card_time: "10 to 15 min"
card_need: "Nothing needed"
card_group: "nothing"
steps:
  - "Pick something you decided this week."
  - "Take turns saying what happened because of it."
  - "Change one step in the middle. Tell the rest again."
extra: "Or topple a line of books, then move one and try again."
ask: "Which change would make the biggest difference?"
learning: "how one small thing leads to another."
main:
  steps:
    - do: "Pick something small you decided this week."
      say: "For example: “On Saturday night, we slept late.”"
    - do: "Take turns saying what happened because of it."
      say: "Start each line with “So”. So we woke up late. So we missed breakfast. So we were hungry by 11."
    - do: "Keep going until you have 5 steps."
      say: "Check each one. Did it really happen because of the step before?"
    - do: "Change one step in the middle, and tell the rest again."
      say: "For example: “We woke up late, but breakfast was ready.” What happens now?"
  stuck: "“And because of that, what happened?”"
  working: "they say, “No, that didn’t happen because of this.”"
  too_easy: "Start at the end and go backwards. “We were hungry at 11. Why?”"
  too_hard: "Stand 10 books in a line and push the first one. Then take out one from the middle and try again."
another:
  name: "Cause, or coincidence?"
  steps:
    - do: "Read these out, one at a time."
      items:
        - "I wore my lucky socks, and we won."
        - "I didn’t charge my phone, and it died."
        - "The rooster crows, then the sun comes up."
        - "In winter, people drink more chai. They also wear more sweaters."
    - do: "After each one, your child decides: cause, or coincidence?"
      say: "Say, “Did one really make the other happen?”"
    - do: "Ask, “How could we test it?”"
      say: "For the socks: wear them for five matches, and see if you win every time."
    - do: "Now they find one from your own house."
      say: "For example: “Every time I sit down with chai, someone calls me.”"
  stuck: "“Would the second thing still happen without the first?”"
  answers_heading: "Answers"
  answers:
    - "Lucky socks: coincidence. The socks didn’t play the match."
    - "Phone: cause. No charge, no phone."
    - "Rooster: not the cause. The sun would come up without the rooster."
    - "Chai and sweaters: neither one causes the other. The cold causes both."
  too_easy: "Children with bigger shoes read better. Do big shoes help you read? (Older children have bigger feet, and they’ve had more time to learn to read.)"
  too_hard: "Start with two: “I pressed the switch, and the light came on” and “I wore my lucky socks, and we won.”"
story: "/guides/computational-thinking-activities/our-stories/cause-and-effect/"
try_next: "/how-to-teach-computational-thinking-to-pre-teens-abstraction/15200/"
---

**Before the design challenge: a screen-free activity (10–15 minutes)**

{{% callout style="notification" %}}

Find any chain reaction in the house: dominoes if you have them, a line of books stood upright, or simply describe a decision together and trace its consequences forward. Change one link in the middle. What happens to everything downstream?

The physical version (actually toppling something) makes the concept visceral before it becomes abstract. A child who has felt a domino chain fall understands chain thinking differently from one who has only heard it described.

One question to end the physical activity: if you could change one link in the chain to get a different outcome, which one would you change? That question, minimal intervention, maximum effect, is the concept at its most useful.

{{% /callout %}}

<!--game-->

Use this before and after the session.

#### 1. Read first

Read **Cause & Effect and the Argument with Sammy** together, away from the AI. It's Story 4 of Sabi's book, [Computational Thinking for Pre-Teens](/books/computational-thinking-for-pre-teens/), in the printed and Kindle editions.

#### 2. The concept & Anchor

**The concept:** cause and effect is an action and what follows from it. The interesting part is chains, where each effect becomes the next cause.

This session is usually quick. Don't try to make it harder than it is.

**Try this:** ask them to follow one decision from this week through three links. What did it cause, and what did that cause? Then: which one link would you change to get a different ending?

#### 3. Think first

Before anything is opened, your child writes these five lines on paper or in a doc:

{{% callout style="bordered" %}}

1. **What am I building?** A prediction game about ______.
2. **What are my actions and reactions?** At least five actions, each with the right reaction and two wrong ones.
3. **Why does each one happen?** One sentence each. Is it really a cause, or just a coincidence?
4. **Which one is a chain?** Make at least one with three links: this causes that, which causes the next thing.
5. **How does it end?** You win when ______. The game is over when ______.

{{% /callout %}}

Line 3 is where the thinking is. If they aren't sure why something happens, let them test it or look it up.

#### 4. Prompt second

**First, in [ThinkFirst](https://forms.gle/JvNKwuLFxz8W5Fe48):** choose **Creative projects** and let them talk through their chains. To check a fact, like what vinegar does to milk, switch to **Curiosity & research**, or try it in the kitchen.

Two lines worth adding to your **Stop** list in ThinkFirst:

- Telling me what happens next before I have guessed
- Writing my questions or answers for me

**Then build it, with you beside them.** ThinkFirst doesn't write code, so open ChatGPT or another AI tool. Your child fills in the blanks, pastes this, and adds their design underneath:

{{% callout style="bordered" %}}

```text
Build a prediction game from my design below, as a single HTML file in black and white that works on a phone.

The player sees an action and picks the reaction from three options. They win when ______. The game is over when ______.

Use my actions, reactions and options exactly as I wrote them. Don't add or change any. If you think one of my answers is wrong, tell me why and let me check it. When I report a bug, fix only that bug.

My design:
```

{{% /callout %}}

Ask them to play it all the way through. If you spot a bug first, just say "something's off in this part" and let them work out what.

#### 5. Watch for

**Green flags.** Resist the urge to jump in when you see these:

- They predict what happens next, and what happens after that.
- They ask whether one thing really caused another.
- They change one link to see what happens to the rest.

**Red flags,** and what you can say:

- They ask the AI what would happen. *"What's your guess? Why? Now let's see if you're right."*
- They say two things happened together, so one caused the other. *"Would the second thing still happen without the first?"*

#### 6. Remix & Teach

**Remix (5–10 minutes):** remove one link from the middle of their longest chain. What changes, and what still happens?

**Teach:** ask them to explain to someone else, "What's the difference between a cause and a coincidence? Give me an example of each."

{{% details summary="Beyond games" %}}

In science or history homework, ask them to draw the chain: what happened, what it caused, and what that caused. Then they can ask AI to question one link, not write the whole explanation.

{{% /details %}}

{{% details summary="If your child races through this" %}}

Ask them to design a Level 4 where every question involves a chain of at least four links. The design challenge is making each link feel logical rather than arbitrary. Each consequence should follow from the previous one in a way a player could reason through independently.

{{% /details %}}

{{% details summary="If your child needs more time" %}}

Start with physical chains before abstract ones. Dominoes, gear toys, or the morning routine traced forward: what happens if this step is skipped? The concept needs to be felt before it's designed around. Don't rush to the design challenge until the physical version has produced at least one moment of genuine surprise.

{{% /details %}}
