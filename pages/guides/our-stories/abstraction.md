---
title: "Abstraction: Knowing what to leave out"
date: "2026-03-24T08:00:55+05:30"
lastmod: "2026-12-24T12:00:00+05:30"
url: "/guides/computational-thinking-activities/our-stories/abstraction/"
aliases: ["/guides/how-parents-can-teach-computational-thinking-to-pre-teens/our-stories/abstraction/"]
type: "pages"
layout: "story"
author: "dhara-shah"
excerpt: "Abstraction isn't about what's true. Everything on the list was true. It's about what's useful for this person in this moment. She built a game that makes the player practise exactly that judgment."
image: "/media/2026/04/abstraction.webp"
story_number: 9
story_order: 9
activity: "/how-to-teach-computational-thinking-to-pre-teens-abstraction/15200/"
read_next: "/guides/computational-thinking-activities/our-stories/variables/"
---

Abstraction isn't about what's true. Everything on the list was true. It's about what's useful for this person in this moment. She built a game that makes the player practise exactly that judgment.

---

## Knowing what to leave out

Abstraction is ignoring the details that don't matter right now and focusing on what does.

I started with my work. When I send a client a proposal, I don't include everything I know, only what they need to make a decision.

Then I brought it closer. When she comes home from school, she tells me about her day in detail. I want to hear what she learned, what went wrong, what made her happy or upset. I don't need to know what the kid three rows back had in their lunchbox. She laughed. She knew exactly what I meant.

"Has there ever been a time you explained something to a friend and lost them halfway through?"

"In the park. I was trying to explain a game. I kept adding rules and they just... stopped listening."

The game was good, but the explanation buried it. That moment became the anchor for the whole session.

## How she chose what to build

She knew almost immediately: a sorting game, but for thoughts. You get a situation and a list of things on your mind, and decide what to include and what to ignore.

All the situations came from her own life: telling her parents about school, explaining photosynthesis to a class one student, and convincing friends that her game is the best. She wrote the design doc in one go.

## The design doc

{{% callout style="bordered" %}}

{{% card %}}

**Ignore and Include**

**Mission:** Explain things as nicely as you can in limited time.

**Variables**

Time — 60 seconds\
Excitement — 100 points

**Unexpected Variable**\
The excitement of the audience dropped. You can either continue going on and on, losing more excitement — or you can try to make things fun and get to the point.

**Situation 1:** You have just come back from school. You are trying to tell your parents what happened today. How would you sort out your day?

Options: Got a scolding from the teacher / You were writing about the chapter / A friend talked about her liking pink colour / A pigeon flew by the class / You had dance class / You wrote a letter to a teacher and how she responded / You had been selected in music / Your friend was very upset

Buckets: Things to Ignore / Things to Include

Answers: Include: Got a scolding from the teacher / You had been selected in music / You wrote a letter to a teacher and how she responded / You had dance class / Your friend was upset\
Ignore: You were writing about the chapter / A friend talked about her liking pink colour / A pigeon flew by the class

**Situation 2:** You are explaining photosynthesis to a class one student. How would you explain it?

Options: Photosynthesis is the process of making food for plants / The stomata take the CO2 in and give it to the chlorophyll to process / This process happens inside a plant / Light energy is converted into chemical energy and water molecules / Epicuticular wax covers the leaves

Buckets: Things to Ignore / Things to Include

Answers: Include: Photosynthesis is the process of making food for plants / This process happens inside a plant\
Ignore: The stomata take the CO2 in and give it to the chlorophyll to process / Light energy is converted into chemical energy and water molecules / Epicuticular wax covers the leaves

**Situation 3:** You are trying to convince your friends that your game is the best. How will you sort your thoughts?

Options: The game is quick and it will be fun / I want you to listen to me / Why are you not listening to me? / In this game you can learn how to cartwheel

Buckets: Things to Ignore / Things to Include

Answers:Include: The game is quick and it will be fun / In this game you can learn how to cartwheel\
Ignore: I want you to listen to me / Why are you not listening to me?

**Instructions for ChatGPT:** Single HTML file. Black background, white font and buttons. Title "Ignore and Include" centred at top. Variables in a box below title — time as a live countdown timer. Options are draggable into buckets. Wrong bucket — penalty of 2 minutes and 40 excitement points. Game over when excitement or time hits zero — Game Over line and Play Again button appear. Play Again restarts the game. Correct situation completed — next situation appears. All situations completed with excitement and time above zero — You Won screen with Play Again button. Buckets should be clearly visual. Correctly placed options turn blue. Answers are for ChatGPT's reference only — used to check whether the player is correct.

{{% /card %}}

{{% /callout %}}

Look at Situation 2. Everything on the list is true, but a class one student doesn't need to hear about epicuticular wax. The player has to decide what serves the listener.

## Design → Build → Ship

When the first version came back, something was wrong. Her design had the situations and options, but not the correct answers. So ChatGPT made up its own, and penalised answers that were perfectly reasonable.

I pointed it out and she saw it immediately. She added the answers to the design doc, marked as for ChatGPT only, so the player still had to think. One correction, and it worked.

**For parents, the boundary that mattered:** where her design left a gap, ChatGPT made up the answers, and sounded sure about them. The judgment about what matters had to be hers, written down. Before your child prompts, ask: "Is there anything here the AI would have to guess?"
{.parent-note}

What she wrote afterwards:

*"All of these situations are my own experiences, from school or at home. This game is basically daily life but in game format. I have made many mistakes like this while explaining things to my parents or friends. If you don't follow this, your audience will lose their excitement in what you're trying to say."*

![](/media/2026/04/IgnoreandInclude-ezgif.com-video-to-gif-converter.webp)

{{< button url="https://ignore-and-include.vercel.app/" text="Play Game 👾" align="center" >}}

## What this is actually building

She'd felt what happens when you don't leave things out: her friends in the park stopped listening. Then she built a game so other children could practise before it happened to them.

That's been true all along. The ideas aren't abstract to her. They're names for things she's already lived, like the construction site, the feeding charts and the maths mistake we traced line by line.

Abstraction is where she learned that less, said precisely, lands harder than everything, said completely. ⚡️

<!--tail-->

New here? Start with the series introduction. [Parent's Guide: Computational Thinking for Pre-Teens](/how-to-teach-computational-thinking-to-pre-teens-introduction/15138/ "Introduction")
