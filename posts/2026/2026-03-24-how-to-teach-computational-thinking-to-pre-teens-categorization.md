---
title: "Sort it three ways"
date: "2026-03-24T11:30:23+05:30"
lastmod: "2026-06-05T15:03:53+05:30"
slug: "how-to-teach-computational-thinking-to-pre-teens-categorization"
url: "/how-to-teach-computational-thinking-to-pre-teens-categorization/15161/"
wp_id: 15161
type: "posts"
author: "dhara-shah"
categories: ["how-parents-can-teach-computational-thinking-to-pre-teens"]
excerpt: "Three days on one concept changed everything: from a flashy but pointless feature to a game where every choice had a reason. Same objects, different groupings — and she finally saw that categorisation depends on what you’re trying to find."
image: "/media/2026/03/categorization.webp"
aliases: ["/how-to-teach-computational-thinking-to-kids-ages-8-10-3-categorization/15161/", "/how-to-teach-computational-thinking-to-pre-teens-categorization/"]
layout: "activity"
play_url: "https://sortathon-three.vercel.app/"
card_order: 3
card_label: "Categorisation"
card_time: "15 min"
card_need: "15 to 20 things at home"
card_group: "home"
steps:
  - "Make a pile of toys, books and spoons."
  - "Your child sorts them any way they like."
  - "Now a different way. Then a third way."
ask: "Which way helps you find something fastest?"
learning: "there’s more than one right way to group things."
main:
  steps:
    - do: "Make a pile of 15 to 20 things from around the house."
      say: "Mix them up: toys, books, spoons, socks, pens."
    - do: "Your child sorts them any way they like."
      say: "Don’t tell them how. They might go by colour, size, or which room each thing lives in."
    - do: "Ask them to name each group."
      say: "Say, “If I found one more thing, how would I know where it goes?”"
    - do: "Mix it all up, and sort again in a new way. Then a third way."
      say: "If they went by colour, they could try what it’s made of, or who uses it."
  stuck: "“What do these two things have in common?”"
  working: "the same spoon ends up in a different group each time, and they can tell you why."
  too_easy: "Find one thing that fits in two groups. Where should it go, and why?"
  too_hard: "Start with 8 things and only two groups."
another:
  name: "Guess my secret rule"
  steps:
    - do: "Write these on 12 slips of paper."
      say: "Cricket, chess, badminton, swimming, carrom, football, Ludo, table tennis, golf, skating, tennis, basketball."
    - do: "Think of a rule, but don’t say it."
      say: "For example: played indoors, or played outdoors."
    - do: "Put the slips into two groups, one at a time."
      say: "Your child watches, and guesses where the next one goes."
    - do: "When they think they know the rule, they say it."
      say: "Wrong? Keep going. Right? Swap, and they make a secret rule for you."
  stuck: "“What’s the same about everything on this side?”"
  answers_heading: "Need a rule to start with?"
  answers:
    - "Indoors: chess, carrom, Ludo, table tennis, badminton. Outdoors: the rest. Swimming can go either way!"
    - "Needs a ball: cricket, football, golf, tennis, table tennis, basketball. No ball: the rest. Watch out for badminton. It uses a shuttlecock!"
    - "Always played in a team: cricket, football, basketball. The rest can be played without one."
  too_easy: "Use two rules at once, like “played outdoors, and needs a ball”."
  too_hard: "Start with 6 slips and one easy rule, like indoors or outdoors."
story: "/guides/computational-thinking-activities/our-stories/sorting/"
try_next: "/how-to-teach-computational-thinking-to-pre-teens-decomposition/15199/"
---

**Before the design challenge: a screen-free activity (15 minutes)**

{{% callout style="notification" %}}

Gather 15–20 objects from around the house: toys, books, kitchen items, whatever is to hand. Ask your child to sort them any way they choose. Then ask them to sort the same objects a completely different way. Then a third way.

After three sorts, ask one question: which rule would you use if you had to find something quickly? That question, sorting for findability rather than just grouping, is the computational thinking version of the concept. Every database, every filing system, every library was built to answer exactly that question.

No screens. Just objects, rules, and the discovery that the same things can be organised many ways depending on what you need.

{{% /callout %}}

<!--game-->

Use this before and after the session.

#### 1. Read first

Read **Categorisation and the Friend Problem** together, away from the AI. It's Story 3 of Sabi's book, [Computational Thinking for Pre-Teens](/books/computational-thinking-for-pre-teens/), in the printed and Kindle editions.

#### 2. The concept & Anchor

**The concept:** categorisation is grouping things by something they share. The same things can be sorted in different ways and all be correct, so the real question is: what are you trying to find?

This may take more than one sitting. If the first game feels too simple, stay with it.

**Try this:** pick anything in the room and sort it three ways. Which way is most useful, and for whom?

#### 3. Think first

Before anything is opened, your child writes these five lines on paper or in a doc:

{{% callout style="bordered" %}}

1. **What am I building?** A sorting game about ______.
2. **What are my buckets, and why those?** One sentence on what each grouping helps you find.
3. **What goes where?** At least eight items, each with its bucket.
4. **Which items could go in two places?** Pick at least one, and decide what the game does with it.
5. **How does it end?** You win when ______. The game is over when ______.

{{% /callout %}}

Line 4 is where the thinking is. Don't rush it, even if it takes another day.

#### 4. Prompt second

**First, in [ThinkFirst](https://forms.gle/JvNKwuLFxz8W5Fe48):** choose **Creative projects** and let them talk through their buckets and trickiest items. For facts, like whether a newt is a reptile or an amphibian, switch to **Curiosity & research** and check a book too.

Two lines worth adding to your **Stop** list in ThinkFirst:

- Choosing my categories or sorting my items
- Suggesting new features for my game

**Then build it, with you beside them.** ThinkFirst doesn't write code, so open ChatGPT or another AI tool. Your child fills in the blanks, pastes this, and adds their design underneath:

{{% callout style="bordered" %}}

```text
Build a sorting game from my design below, as a single HTML file in black and white that works on a phone.

The player drags each item into a bucket. If an item can go in more than one bucket, show a message that says ______. The player wins when ______. The game is over when ______.

Use my buckets and my items exactly as I wrote them. Don't add items, buckets or features. If you think something is in the wrong bucket, tell me and let me decide.

My design:
```

{{% /callout %}}

When it's built, have them play it as a player and write down what feels wrong.

#### 5. Watch for

**Green flags.** Resist the urge to jump in when you see these:

- They question a choice on their own: "but this one could go in either group."
- They find another way to sort the same things.
- They remove something because it doesn't help the player.

**Red flags,** and what you can say:

- They ask the AI which bucket something goes in. *"What are you trying to find out? Which bucket helps with that?"*
- They keep adding features because they look cool. *"What does it do? Who is it for? What happens when someone clicks it?"*

#### 6. Remix & Teach

**Remix (5–10 minutes):** keep the same items and invent new buckets. Which items are now hard to place?

**Teach:** ask them to explain to someone else, "How can the same toy belong in two different groups, and both be right?"

{{% details summary="Beyond games" %}}

When revising for a test, ask them to sort their notes into groups they name themselves, and say why. If AI sorts the notes, they skip the part that makes it stick.

{{% /details %}}

{{% details summary="If your child races through this" %}}

Ask them to design a Level 4 with edge cases only. Every item in the level must plausibly belong in at least two buckets. The design challenge is writing the pop-up explanation for each edge case in a way that helps the player think rather than just telling them the answer.

{{% /details %}}

{{% details summary="If your child needs more time" %}}

Stay with physical sorting longer. The toys exercise works well. The same objects sorted three ways, physically moved each time, before anything is written down. The concept needs to be felt in the hands before it moves to the screen.

{{% /details %}}
