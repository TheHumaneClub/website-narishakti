# Adding a post to a list

Add a `lists:` line to the front matter at the top of the file:

```yaml
---
title: "How to Teach Listening to Preschoolers"
date: 2026-12-10T09:00:00+05:30
url: "/how-to-teach-listening-to-preschoolers/"
type: "posts"
categories: ["parenting"]
image: "/media/2026/12/listening.webp"
lists: ["Communication", "Parenting Blog"]
---
```

- Use the names in the table below. Capital letters do not matter.
- Name every list the post should appear in. On the Parenting page, "All Posts" is the list called `Parenting Blog`.
- New posts appear first, newest at the top. In the three book lists a new chapter goes at the end.
- A misspelled name prints a warning when the site is built, and the post is left out of that list.
- To remove or reorder older posts, edit `data/listings.yml`. While `scripts/convert.py` is still being run, edit `scripts/live-lists.json` instead, because the script rewrites `data/listings.yml`.

"Latest posts" blocks (home, Outdoor Activities, Sabi) do not use `lists:`. They follow `categories` and `tags`.

## List names

| Name | Shown on |
|---|---|
| 0: Infants | `/0-infants/` |
| 1-2: Toddlers | `/1-2-toddlers/` |
| 10-12: Preteens | `/10-12-preteens/` |
| 3-4: Preschoolers | `/3-4-preschoolers/` |
| 5-6: Early Childhood | `/5-6-early-childhood/` |
| 7-9: Middle Childhood | `/7-9-middle-childhood/` |
| Ancestor Worship | `/how-to-introduce-religion-to-children-aged-6/8773/` |
| Broth | `/how-to-help-children-build-appreciation-for-home-cooked-food/10383/` |
| Buddhism | `/how-to-introduce-religion-to-children-aged-6/8773/` |
| Civic Participation | `/civic-participation-2/`, `/civic-participation/` |
| Civic Participation Events | `/civic-participation/events/` |
| Civic Participation Evergreen Notes | `/civic-participation/evergreen-notes/` |
| Civic Participation Highlights | `/civic-participation/staff-picks/` |
| Clear Soups | `/how-to-help-children-build-appreciation-for-home-cooked-food/10383/` |
| Communication | `/communication/`, `/parenting/` |
| Computational Thinking for Pre-Teens | `/books/computational-thinking-for-pre-teens/` |
| East Asian | `/how-to-help-children-build-appreciation-for-home-cooked-food/10383/` |
| Eat 🍜 🍵 | `/health/`, `/health/eat/` |
| Eating Raw | `/how-to-help-children-build-appreciation-for-home-cooked-food/10383/` |
| Entrepreneurship | `/entrepreneurship/`, `/parenting/` |
| Events | `/events/` |
| Explore: Interlinkages between Gender and Sustainability | `/civic-participation/she-leads-green/` |
| FemPanel | `/civic-participation/fempanel/` |
| Green Leafy | `/how-to-pack-healthy-lunch-boxes-in-15-min/10129/` |
| Hanuman Yog During Temple Trip | `/help-children-build-arm-strength-with-hanuman-gada-age-6-7/13917/` |
| Health | `/health/` |
| Health / Mind | `/health/mind/` |
| Health Evergreen Notes | `/health-evergreen-notes/`, `/health/evergreen-notes/` |
| Highlights | `/staff-picks/` |
| Home OS | `/home-os/` |
| How I Met Ayyappa (And Other Adventures) | `/books/how-i-met-ayyappa/` |
| How Parents Can Teach Computational Thinking to Pre-Teens | `/books/how-parents-can-teach-computational-thinking-to-pre-teens/` |
| ISRO Edition | `/evergreen-notes/snug-monsters-collectibles-isro-edition/`, `/how-to-teach-entrepreneurship-to-children-age-6-7/9663/` |
| It's the economy, stupid | `/women-at-work/` |
| Jainism | `/how-to-introduce-religion-to-children-aged-6/8773/` |
| Move 🏃🏋️ | `/health/`, `/health/move/` |
| Naming | `/how-to-help-children-build-appreciation-for-home-cooked-food/10383/` |
| Nature Worship | `/how-to-introduce-religion-to-children-aged-6/8773/` |
| Other | `/how-to-help-children-build-appreciation-for-home-cooked-food/10383/` |
| Packaging | `/how-to-help-children-build-appreciation-for-home-cooked-food/10383/`, `/how-to-pack-healthy-lunch-boxes-in-15-min/10129/` |
| Parenting Blog | `/parenting/` |
| Parenting by Skills | `/parenting-by-skills/` |
| Parenting Events | `/parenting/events/` |
| Parenting Evergreen Notes | `/parenting/evergreen-notes/` |
| Parenting \| Indic | `/parenting/` |
| Pet Parenting | `/pet-parenting/` |
| Pregnancy | `/pregnancy/` |
| Problem Solving | `/parenting/`, `/problem-solving/` |
| Proteins | `/how-to-pack-healthy-lunch-boxes-in-15-min/10129/` |
| Reading | `/parenting/`, `/reading/` |
| Sabi's Blog | `/sabi/`, `/sabis-blog/` |
| Sabi's Recipes | `/how-to-help-children-build-appreciation-for-home-cooked-food/10383/` |
| Sauces and Dips | `/how-to-pack-healthy-lunch-boxes-in-15-min/10129/` |
| Shaivism | `/how-to-introduce-religion-to-children-aged-6/8773/` |
| Shakta Tradition | `/how-to-introduce-religion-to-children-aged-6/8773/` |
| She Leads Green | `/she-leads-green-2/` |
| Side Dish Recipes | `/health/`, `/health/eat/` |
| SkillShots | `/skillshots/`, `/women-at-work/skillshots/` |
| Snug Monsters - Discontinued | `/sabi/snug-monsters/` |
| Snug Monsters - In Stock | `/sabi/snug-monsters/` |
| Snug Monsters - Limited Editions | `/sabi/snug-monsters/` |
| Snug Monsters - Sold Out | `/sabi/snug-monsters/` |
| STEM | `/stem/` |
| Thinking | `/thinking/` |
| Vaishnavism | `/how-to-introduce-religion-to-children-aged-6/8773/` |
| Vegetables | `/how-to-pack-healthy-lunch-boxes-in-15-min/10129/` |
| Western | `/how-to-help-children-build-appreciation-for-home-cooked-food/10383/` |
| Women at Work Events | `/women-at-work/events/` |
| Women at Work Highlights | `/women-at-work/staff-picks/` |
