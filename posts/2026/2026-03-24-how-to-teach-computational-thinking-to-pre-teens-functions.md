---
title: "11. Functions"
date: "2026-03-24T07:00:42+05:30"
lastmod: "2026-06-05T15:00:56+05:30"
slug: "how-to-teach-computational-thinking-to-pre-teens-functions"
url: "/how-to-teach-computational-thinking-to-pre-teens-functions/15202/"
wp_id: 15202
type: "posts"
author: "dhara-shah"
categories: ["how-parents-can-teach-computational-thinking-to-pre-teens"]
excerpt: "Eleven sessions. Eleven games. One game waiting in the backlog since day one. She didn't ask about the Sherlock Holmes game at the end of this session. She didn't need to. She was already there."
image: "/media/2026/04/functions.webp"
aliases: ["/how-to-teach-computational-thinking-to-kids-ages-8-10-11-functions/15202/", "/how-to-teach-computational-thinking-to-pre-teens-functions/"]
previous: "/how-to-teach-computational-thinking-to-pre-teens-variables/15201/"
next: "/how-to-teach-computational-thinking-to-pre-teens-sherlock-holmes-game/15204/"
---

Eleven sessions. Eleven games. One game waiting in the backlog since day one. She didn't ask about the Sherlock Holmes game at the end of this session. She didn't need to. She was already there.

---

## A set of steps with a name

A function is a set of steps bundled together and given a name. You write it once, then just call the name.

Her morning skin routine is one. So is "clean the kitchen" in our house: fifteen tasks, but nobody needs to hear all fifteen. And so is Bu Yum, a dessert we invented with hung curd and chopped fruit. Say "Bu Yum" and the whole recipe is implied. She realised she was the one who'd named it.

She understood the idea immediately. Building a game around it was another matter.

## How she chose what to build

Her first attempt was called Name the Game. A stick figure picks up a teapot, pours tea, sips it and dances, and you guess what it's doing.

But the game was only describing functions. You never called one and watched it run. She saw the difference, but didn't know how to build the other kind.

So I gave her an example. Take four moves: jump, wave, spin, cartwheel. Put them in different orders and name each one. Silly Dance is wave, spin, wave. Athletic Dance is jump, cartwheel, jump. Say the name, and the dance happens.

She sat with that. Then she mentioned Joy.

She and her best friend Joy have a secret code where they reverse names: Joy is YOJ, and she's IBUS. That's a function: a word goes in, the rule is applied, a new word comes out. The Secret Spy game arrived almost fully formed.

## The design doc

{{% callout style="bordered" %}}

{{% card %}}

**The Secret Spy**

**Mission:** Find the code which three friends are using in order to spy on their messages.

**Instance 1:** Find the code that the three friends have used.\
Coded message: WORROMOT TUOEDIH EHT TA EM TEEM\
Uncoded message: MEET ME AT THE HIDEOUT TOMORROW

Options:\
- It reverses the letters and words in order to form a sentence\
- It reverses only some letters while in the others it is normal\
- It reverses all the letters but not the words

Answer: It reverses the letters and words in order to form a sentence

**Instance 2:** Find the code that the friends have used.\
Coded message: THE DROWSSAP IS EEW YLLIW AKNOW. REMEMBER SYUG. THE TUOEDIH IS NO THE DNOCES TREE OT ETH RIGHT.\
Uncoded message: THE HIDEOUT IS ON THE SECOND TREE TO THE RIGHT. THE PASSWORD IS WEE WILLY WONKA. REMEMBER GUYS.

Options:\
- It reverses the letters alternatively and reverses the sentences instead of the words\
- It reverses only some letters while in the others it is normal\
- It takes the first letter, puts it at the last and the rest stays the same

Answer: It reverses the letters alternatively and reverses the sentences instead of the words

**Instance 3:** Find the code that the friends have used.\
Coded message: AKEM URES OT EEPK HOSET MALLS IDSK UTO FO URO USINESSB\
Uncoded message: MAKE SURE TO KEEP THOSE SMALL KIDS OUT OF OUR BUSINESS

Options:

\- It reverses only some letters while in the others it is normal\
- It reverses the letters alternatively and reverses the sentences instead of the words\
- It takes the first letter, puts it at the last and the rest stays the same

Answer: It takes the first letter, puts it at the last and the rest stays the same

**Instructions for ChatGPT:** Single HTML file. Black background, white font and buttons. Title "The Secret Spy" at top centre. Mission written below title. Instances written as MCQ questions below mission. Options are clickable. Wrong answer — Game Over with Play Again button. Play Again restarts game. All correct — You Won with Play Again button. Mobile screen design. Answers for ChatGPT reference only.

{{% /card %}}

{{% /callout %}}

Each message uses a different code, and the player has to work backwards to find the rule. She's not asking you to use a function. She's asking you to figure one out.

And the password in the second one, WEE WILLY WONKA, is pure nine-year-old.

## Design → Build → Ship

A clean build, with no big bugs and no tears. Once Joy had unlocked the idea, everything moved quickly.

**For parents, the boundary that mattered:** when she got stuck, I gave her one example and stopped there. The game she built came from her own code language with Joy, not from my dances and not from ChatGPT. When your child is stuck, offer an example to think with, then wait.
{.parent-note}

![](/media/2026/04/TheSecretSpy-ezgif.com-video-to-gif-converter.webp)

{{< button url="https://name-the-game-three.vercel.app/" text="Play Game 👾" align="center" >}}

## What this is actually building

Before building anything, she asked whether a function in maths is the same thing as this one. Mostly yes, only bigger. After eleven sessions, she checks whether something is really new before treating it as new.

The stick figure game mattered too. Understanding an idea and building with it are different, and that first attempt showed her exactly where the gap was.

Functions is where she learned that a secret code with a best friend is a function she'd been using for years without knowing its name. ⚡️

## Your turn

Use this before and after the session.

#### 1. Read first

Read **Functions and Midnight’s Code language** together, away from the AI. It's Story 11 of Sabi's book, [Computational Thinking for Pre-Teens](/books/computational-thinking-for-pre-teens/), in the printed and Kindle editions.

#### 2. The concept & Anchor

**The concept:** a function is a set of steps with a name, like a recipe or a morning routine. The interesting part is choosing a name that says what the steps are for.

**Try this:** ask them to list three daily things that take several steps, and name each one so someone else would know what to do.

**Before the design challenge: a screen-free activity (15 minutes)**

{{% callout style="notification" %}}

Write three daily routines on separate pieces of paper without naming them. Just the steps. Ask your child to name each routine in one word or phrase.

Then swap. Your child writes an unnamed routine, you name it. Compare the names. Did the same steps produce the same name?

Where the names diverged is where the concept lives: a function's name reflects what the namer thinks the steps are for. Two people can look at the same steps and name them differently because they're abstracting to different purposes.

{{% /callout %}}

#### 3. Think first

Before anything is opened, your child writes these five lines on paper or in a doc:

{{% callout style="bordered" %}}

1. **What am I building?** A game about ______, such as secret codes or dance moves.
2. **What are my functions called?** At least three names that say what they do.
3. **What are the steps inside each one?** Write them in order. What goes in, and what comes out?
4. **Can you run it by hand?** Try one on a new word or move, on paper, and write the result.
5. **How does it end?** You win when ______. The game is over when ______.

{{% /callout %}}

Line 4 is where the thinking is. Follow their steps exactly as written. If you get a different result from theirs, a step is missing.

#### 4. Prompt second

**First, in [ThinkFirst](https://forms.gle/JvNKwuLFxz8W5Fe48):** choose **Creative projects** and let them talk through their functions. Inventing the rules stays with them.

Two lines worth adding to your **Stop** list in ThinkFirst:

- Inventing the steps inside my functions
- Solving my codes for me

**Then build it, with you beside them.** ThinkFirst doesn't write code, so open ChatGPT or another AI tool. Your child fills in the blanks, pastes this, and adds their design underneath:

{{% callout style="bordered" %}}

```text
Build a game from my design below, as a single HTML file in black and white that works on a phone.

The game has these functions: ______. Each one does exactly the steps I wrote. The player has to ______. They win when ______. The game is over when ______.

Use my names, steps and examples exactly as I wrote them. Don't add any. If one of my examples doesn't match its steps, tell me which one and let me fix it.

My design:
```

{{% /callout %}}

AI can slip up on codes and letter puzzles, so have them check every example by hand before anyone else plays.

#### 5. Watch for

**Green flags.** Resist the urge to jump in when you see these:

- They name something they do often, and the name explains itself.
- They use one function inside something bigger.
- They ask whether this is like something they already know.

**Red flags,** and what you can say:

- They ask the AI to make up the code or the moves. *"What's a secret rule only you and your friend would think of?"*
- They trust the AI's answers without trying them. *"Run it yourself. Do you get the same thing?"*

#### 6. Remix & Teach

**Remix (5–10 minutes):** combine two of their functions into a new one and name it. Does the order matter?

**Teach:** ask them to tell someone just the name of a function. What does that person guess it does?

#### 7. Beyond games

Ask them to name their own routine for checking homework, say "Check it", and write its three steps. They can run it before showing anyone, including AI.

**Going further**

{{% callout style="notification" %}}

**If your child races through this:**

Ask them to design a personal function library: a list of ten named functions from their own life, each with the steps bundled underneath. Then ask: which functions do you call most often? Which could you combine into a higher-level function? That last question (functions calling other functions) is how complex software is actually built, and it's within reach once the basic concept is solid.

**If your child needs more time:**

Stay with the naming exercise longer before moving to a game. A function is only as useful as its name is clear. Take five different activities and practise naming them precisely. Not 'do stuff in the kitchen' but 'prepare breakfast.' The constraint: the name must communicate the purpose, not just the activity. That distinction is harder than it sounds and worth spending time on before the design challenge begins.

{{% /callout %}}

---

*New here? Start with the series introduction. [Parent's Guide: Computational Thinking for Pre-Teens](/how-to-teach-computational-thinking-to-pre-teens-introduction/15138/ "Introduction")*
