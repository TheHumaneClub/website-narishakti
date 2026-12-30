---
title: "Put the morning in order"
date: "2026-03-24T12:30:21+05:30"
lastmod: "2026-06-05T10:48:03+05:30"
slug: "how-to-teach-computational-thinking-to-pre-teens-sequencing"
url: "/how-to-teach-computational-thinking-to-pre-teens-sequencing/15135/"
wp_id: 15135
type: "posts"
author: "dhara-shah"
categories: ["how-parents-can-teach-computational-thinking-to-pre-teens"]
excerpt: "She wanted to build a Sherlock Holmes mystery. We built a construction site instead. Here's what happened."
image: "/media/2026/03/sequencing-1.webp"
aliases: ["/how-to-teach-computational-thinking-to-kids-ages-8-10-1-sequencing/15135/", "/how-to-teach-computational-thinking-to-pre-teens-sequencing/"]
layout: "activity"
play_url: "https://construction-sequence.vercel.app/"
card_order: 1
card_label: "Sequencing"
card_time: "15 min"
card_need: "Paper and a pen"
card_group: "pen"
steps:
  - "Write 6 to 8 steps of getting ready, one on each slip of paper."
  - "Shuffle them. Your child puts them in order."
  - "Now swap two steps."
ask: "Which steps can move, and which ones can’t?"
learning: "why the order of things matters."
main:
  steps:
    - do: "Write 6 to 8 steps of getting ready, one on each slip of paper."
      say: "For example: wake up, brush teeth, have a bath, get dressed, eat breakfast, pack the bag, wear shoes."
    - do: "Mix up the slips. Your child puts them in order."
      say: "Let them do it their way first, even if it’s not how you’d do it."
    - do: "Now swap two steps while they aren’t looking."
      say: "For example: put “get dressed” before “have a bath”."
    - do: "They find what’s wrong, and tell you why."
      say: "Say, “What would happen if we really did it like this?”"
  stuck: "“Can you do this step now, or does something have to happen first?”"
  working: "they notice that some steps can move, like brushing teeth and packing the bag, and some can’t."
  too_easy: "They write the steps for something you do, like making chai, and mix them up for you."
  too_hard: "Start with 4 steps for brushing your teeth."
another:
  name: "The sandwich mix-up"
  steps:
    - do: "Write these on 8 slips of paper. They’re already mixed up."
      items:
        - "Close the sandwich"
        - "Spread green chutney"
        - "Cut it in half"
        - "Wash the vegetables"
        - "Put some cheese"
        - "Take two slices of bread"
        - "Put the vegetables on the bread"
        - "Slice the cucumber and tomato"
    - do: "Your child puts them in an order that works."
      say: "Change the steps if your sandwich is different."
    - do: "Read the steps out loud, and pretend to do each one."
      say: "Do exactly what the slip says. If the sandwich is closed before it’s filled, act confused."
    - do: "Ask, “Is there another order that still makes a sandwich?”"
      say: "Let them try it with the slips."
  stuck: "“What do I need in my hand to do this step?”"
  answers_heading: "Answers"
  answers_text: "Yes. You can take out the bread first, or get the vegetables ready first. Both work. But you can’t close the sandwich before you fill it."
  too_easy: "Write out a real recipe with one step missing. Can they find what’s missing?"
  too_hard: "Use only 5 slips: take the bread, spread the chutney, add the vegetables, close it, cut it."
story: "/guides/computational-thinking-activities/our-stories/sequencing/"
try_next: "/how-to-teach-computational-thinking-to-pre-teens-debugging/15198/"
---

**Screen-free activity (15 minutes):**

{{% callout style="notification" %}}

Write out 6–8 steps from any familiar process on separate pieces of paper: getting dressed, making breakfast, building with blocks. Shuffle them. Ask your child to put them in the right order.

Once they've ordered them: deliberately swap two steps. Ask: which steps have to be in this exact order? Which could you swap without breaking anything? That distinction (fixed vs flexible steps) is the concept at its most useful.

{{% /callout %}}

<!--game-->

Use this before and after the session.

#### 1. Read first

Read [Sequencing and the Antfarm](/1-sequencing-and-the-antfarm/15403/) together, away from the AI. It's Story 1 of Sabi's book, free online.

#### 2. The concept & Anchor

**The concept:** a sequence is steps in order. The interesting question is which steps are fixed and which can move.

**Try this:** ask your child to explain how to make a sandwich to someone who's never seen one. Point out every skipped step.

#### 3. Think first

Before opening anything, your child writes five lines:

{{% callout style="bordered" %}}

1. **What am I building?** A game where the player has to ______ in the right order.
2. **What are the steps, in order?** At least six. Circle the ones that can't be swapped.
3. **What are the rules?** What happens when a step is done too early?
4. **What can change?** Time, money, energy, or something of your own.
5. **How does it end?** You win when ______. The game is over when ______.

{{% /callout %}}

#### 4. Prompt second

**First, in [ThinkFirst](https://forms.gle/JvNKwuLFxz8W5Fe48):** choose **Creative projects** and let them talk the design through. For real facts, switch to **Curiosity & research**. Add these to your **Stop** list:

- Choosing the steps or their order for me
- Adding rules or features to my game

**Then build it together** in ChatGPT or another AI tool, since ThinkFirst doesn't write code. Your child pastes this, with their design underneath:

{{% callout style="bordered" %}}

```text
Build a game from my design below, as a single HTML file in black and white that works on a phone.

The player has to ______ in the right order. If they pick a step too early, show a message explaining why. They win when ______. The game is over when ______.

Use only my steps and my rules. Don't add any of your own. If something in my design is unclear, ask me instead of guessing. When I report a bug, fix only that bug.

My design:
```

{{% /callout %}}

#### 5. Watch for

**Green flags** (stay out of the way):

- They catch a wrong step before you do.
- They ask "but what if…?"
- They add a step you didn't suggest.

**Red flags,** and what to say:

- They ask the AI what the steps should be. *"What do you think comes first?"*
- They type "it's not working, fix it". *"What did you expect? What happened instead?"*

#### 6. Remix & Teach

**Remix:** make the game about their morning routine. Which steps can move now?

**Teach:** ask them to explain to someone else why order matters.

{{% details summary="Beyond games" %}}

Before a school project, ask them to list the steps first. Then they can ask AI about the one step they're stuck on, not hand over the whole task.

{{% /details %}}

{{% details summary="If your child races through this" %}}

- Ask them to find a real set of instructions: a recipe, an IKEA manual, anything and identify one step that is in the wrong place or missing entirely.
- Add a second unexpected variable to the construction game, one they design themselves, drawn from something they've actually observed.

{{% /details %}}

{{% details summary="If your child needs more time" %}}

- Stay with the sandwich exercise longer. Five different examples of sequences from daily life before moving to the design challenge. The concept needs to feel obvious before the build begins.
- Reduce the construction game to six steps instead of twelve. A shorter sequence with the same logic is the right starting point.

{{% /details %}}
