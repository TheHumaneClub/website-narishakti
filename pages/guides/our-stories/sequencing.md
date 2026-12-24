---
title: "Sequencing: We built a construction site instead"
date: "2026-03-24T12:30:21+05:30"
lastmod: "2026-12-24T12:00:00+05:30"
url: "/guides/computational-thinking-activities/our-stories/sequencing/"
aliases: ["/guides/how-parents-can-teach-computational-thinking-to-pre-teens/our-stories/sequencing/"]
type: "pages"
layout: "story"
author: "dhara-shah"
excerpt: "She wanted to build a Sherlock Holmes mystery. We built a construction site instead. Here's what happened."
image: "/media/2026/03/sequencing-1.webp"
story_number: 1
story_order: 1
activity: "/how-to-teach-computational-thinking-to-pre-teens-sequencing/15135/"
read_next: "/guides/computational-thinking-activities/our-stories/patterns/"
---

She wanted to build a Sherlock Holmes mystery. We built a construction site instead. Here's what happened.

---

"But WHY can't I just build the Sherlock Holmes game?"

My nine-year-old daughter Sabi was genuinely annoyed. She had the whole mystery in her head (clues, suspects, a big reveal) and I was asking her to build something simpler first. It was a great idea, just the wrong one for day one. In the moment, I wasn't certain I should hold her back. I'm glad I did.

## Start with life, not logic

I opened with her morning routine, not theory. "Can you wear your shoes before your socks?"

She laughed. Obviously not.

That's sequencing: *order matters*. You can do the right thing at the wrong time and the whole thing falls apart. Like putting a cake in the oven before you've mixed the batter. Kids already know this. They just don't have the word for it.

## How she chose what to build

I gave her the challenge: design a game that uses sequencing. Your rules, your theme. One condition: write it down before we build anything.

Her first idea was the Sherlock Holmes mystery. But a mystery needs tools she didn't have yet, like conditions and branching stories. So I told her: we are going to build this game, just not today. We put it in the backlog.

Then I asked for something from real life, where getting the steps in the wrong order visibly breaks things. We'd just finished renovating our house. She didn't have to think long.

## The design doc

She started listing steps (foundation, walls, roof) and got stuck. What happens in between? So she stopped, read up on how buildings are actually constructed, and came back 20 minutes later with a complete game design.

{{% callout style="bordered" %}}

{{% card %}}

**Build a House**

**Mission** - You have to build a house within a limited period of time, in the correct order of steps. 

**Variables**

\* Time - You have just 28 days to do these tasks\
\* Money - You have just 1,500 rupees\
\* Energy -  You have just 120 energy pts

**Unexpected Variables**

\* There is GRAP 3 going on so you have to shut down work for a week. \
\* There is a rainstorm. You must cover the building properly which will cost rupees 500. \
\* There is an MCD issue. You have to shut down work for 5 days.

**Rules**\
\* If the correct order is given then continue\
\* If an incorrect order is given then a penalty will be there in which you lose 100 rupees, 20 energy pts, and 4 days of time.

**Steps**

1\. Clean land\
2. Build base\
3. Build frame\
4. Add walls\
5. Add roof\
6. Add doors/windows\
7. Add water system\
8. Add electric wiring\
9. Turn on lights\
10. Paint house\
11. Finish floors\
12. House ready

{{% /card %}}

{{% /callout %}}

She invented the surprises herself, and gave the penalty three costs: money, energy and time. GRAP (Delhi's pollution-related construction ban), MCD approvals (our municipal body) and rain were all things she'd watched us worry about.

**Green flags to watch for:** your child catches their own mistake, asks "but what if…?", or adds a step you didn't suggest.

## Design → Build → Ship

Then we opened ChatGPT. She wasn't watching me build or following a tutorial. She was the designer handing over a brief. She typed roughly this, and pasted her design doc under it:

{{% callout style="bordered" %}}

```text
Build me a browser game where a player has to complete house construction steps in the right order. If they do a step too early, show an error and explain why it's wrong. If they complete all steps in order, they win. Can you create this into a single file HTML.

Use only black and white color. The game is built only for mobile screens but needs to work on a laptop. Use font Lato. Make the title of the game big and bold. The unexpected variables should pop up randomly but not frequently and each unexpected variable should come only once. The game should get over when the player runs out of time, money, or energy. The player should be able to see which step he / she has done. Show pop up only when the player selects the wrong option. Add play again button once game is over.
```

{{% /callout %}}

The first version showed the roof step too early. She caught it, told the AI, and it fixed it. That took twenty minutes.

The next two hours were harder. She wanted the steps to shuffle on every replay, so players couldn't memorise them. ChatGPT kept getting it wrong, fixing one thing and breaking another. At one point the screen went blank because it had sent JavaScript without the HTML around it. "HTML is missing," I said, and she fixed it.

She was close to tears. I didn't fix it for her. I asked her to tell me exactly what wasn't working, and when. It took twelve prompts, but she got the game she had designed.

**For parents, the boundary that mattered:** nobody debugged it for her, not me and not the AI on its own guess, until she had said exactly what was wrong and when it happened. Hold that line, even when it would be quicker to step in.
{.parent-note}

![](/media/2026/03/BuildAHouse1-ezgif.com-video-to-gif-converter.webp)

{{< button url="https://construction-sequence.vercel.app/" text="Play Game 👾" align="center" >}}

## What this is actually building

What surprised me wasn't the game. It was the research. When she hit a gap, she didn't ask me to fill it or guess. She went and found out.

So I praised that, not the result: "You found a gap in your own thinking and you went and fixed it. That's the skill."

People ask which programming language she's learning. None. She's learning to think before she builds, and to close the gaps herself. That's useful whether she becomes a lawyer, a doctor or something that doesn't exist yet.

<!--tail-->

New here? Start with the series introduction. [Parent's Guide: Computational Thinking for Pre-Teens](/how-to-teach-computational-thinking-to-pre-teens-introduction/15138/ "Introduction")
