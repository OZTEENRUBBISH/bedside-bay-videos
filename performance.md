# bedside.bay performance

Last weekly review: **2026-11-30** (Monday, Sydney time). Next review: first run on or after Monday 2026-12-07.

## Planned extras from this review (read before choosing models for a day)

| Slot (Sydney) | Replaces | Extra to make | Status |
|---|---|---|---|
| Fri 4 Dec, 6:00am | Case video | Broke to Rich video in the style of "The view from his window at every rank" (771 views, 32 likes: one place or thing seen at every rank, the rank name as the headline), with a new place or object. 4 Dec then has Broke to Rich at 6am and 10pm: give the 10pm one a different treatment. | Done 1 Dec: "Dr John Smith's desk at every rank" queued for 6am; the 10pm post is the mirror video (a different treatment) |
| Mon 7 Dec, 6:00am | Case video | Full Game video in the style of "The board is full" (561 views) and "Your ER just opened" (478): the whole game shown through one real ER object or place, spoken to "you", numbers on screen. 7 Dec then has Full Game at 6am and 2pm: give the 2pm one a different treatment. | Done 5 Dec: "Read the monitor. That's your whole job." queued for 6am (`kit/variants/fullgame_20_monitor.py`); the 2pm post is the photo set "5 things nobody tells you before Day 1 in the ER" (a different treatment) |

All other slots follow the normal rotation in CLAUDE.md.

**Photo-set slot test (3–9 Dec).** Every photo set in the review week went out at 10pm, so "photo sets do worse" and "10pm does worse" cannot be told apart. Until the next review, keep one photo set a day but move it off 10pm: on 3 Dec it is the 6am Broke to Rich post (queued: front door at every rank), and from 4 Dec it is whichever model holds the 2pm slot. 10pm gets a video. The next review should compare photo sets at 6am/2pm with videos at 10pm.

**Case patients.** Bob Harris is queued for 6 Dec 2pm, so every patient in `kit/cases.json` has now had a Case post. From here, reuse the patients posted longest ago (starting with Graham Peters, 13 Nov) with a new hook, or ask Max for more cases from the game's library. Second round so far: Graham Peters (8 Dec 10pm, "They just called your name."); Megan Lewis (9 Dec 2pm, photo set "Triage just messaged you."); next longest ago are Priya Sharma (15 Nov) and Chloe Marsh (16 Nov).

The 25 Nov 2pm post ("Done watching medical dramas?", Buffer id 6b026f69d5eabfb8cc808042) is still in Buffer with status error and was left as it is. No posts went out on 28 Nov at 6am or 2pm (no run on 25–27 Nov).

## Review of 23–29 Nov (metrics from Buffer, updated 2026-11-29 18:42 UTC)

18 posts, about 6,320 views in total (the week before: about 4,640 across 21 posts). The two newest posts (29 Nov 2pm and 10pm) had under a day of data and are listed but left out of the averages. The 30 Nov posts had no data yet.

| Rank | Views | Likes | Avg watch | Posted (Sydney) | Model | Format | Hook |
|---|---|---|---|---|---|---|---|
| 1 | 771 | 32 | 6.4 s | 24 Nov 6am | Broke to Rich | video | The view from his window at every rank. |
| 2 | 602 | 12 | 4.7 s | 24 Nov 2pm | Case | video | Dr Smith, come in. (Ben Taylor) |
| 3 | 592 | 3 | 10.7 s | 26 Nov 10pm | Case | photos | Note from triage. (Nina Kaur) |
| 4 | 565 | 8 | 6.1 s | 27 Nov 6am | Broke to Rich | video | Every doctor starts as a common card. |
| 5 | 561 | 3 | 5.1 s | 23 Nov 6am | Full Game | video | The board is full. |
| 6 | 478 | 9 | 5.3 s | 26 Nov 6am | Full Game | video | Your ER just opened. |
| 7 | 443 | 6 | 6.6 s | 26 Nov 2pm | Broke to Rich | video | Dr John Smith's coffee at every rank. |
| 8 | 434 | 12 | 4.7 s | 29 Nov 6am | Broke to Rich | video | Dr John Smith's phone at every rank. |
| 9 | 289 | 2 | 3.9 s | 27 Nov 2pm | Case | video | Zoe searched the symptoms first. (Zoe Martin) |
| 10 | 270 | 3 | 4.3 s | 25 Nov 6am | Case | video | Case file: unsolved. (Nina Castillo) |
| 11 | 267 | 2 | 6.4 s | 28 Nov 10pm | Broke to Rich | photos | What's in his fridge? Dr John Smith. Every rank. |
| 12 | 206 | 4 | 7.0 s | 29 Nov 2pm | Broke to Rich | video | Same 24 hours. Intern vs ED Director. About 16 h of data |
| 13 | 179 | 2 | 4.5 s | 25 Nov 10pm | Broke to Rich | photos | Rating every bed Dr John Smith has slept in. |
| 14 | 156 | 0 | 4.0 s | 27 Nov 10pm | Case | photos | What's wrong with Mark? (Mark Ellis) |
| 15 | 150 | 0 | 3.4 s | 23 Nov 2pm | Broke to Rich | video | Going up. |
| 16 | 150 | 1 | 3.9 s | 24 Nov 10pm | Full Game | photos | Pop quiz: ER orientation. |
| 17 | 135 | 1 | 2.2 s | 23 Nov 10pm | Case | photos | Now serving: number 47. (Rita Alvarez) |
| 18 | 74 | 0 | 2.6 s | 29 Nov 10pm | Case | photos | 3 clues. 1 patient. (Joan Harper). About 8 h of data |

Late numbers for the week before: "Triage 1. Drop everything." (Victor Petrov, 22 Nov 6am) grew from 168 to 665 views after that review, which makes it that week's second-best post.

### By model (16 posts with about a day of data or more)

| Model | Posts | Mean views | Median | Notes |
|---|---|---|---|---|
| Broke to Rich | 7 | 401 | 434 | The best post again (window, 771, and the most likes of any post so far at 32). Four of its five videos are above 430; "Going up" (elevator, 150) is the miss. |
| Full Game | 3 | 396 | 478 | Only three posts (one errored in Buffer, two slots went to extras). Both setting-led videos did well (561, 478); the quiz photo set did not (150). |
| Case | 6 | 341 | 280 | Two of the top three posts (radio call 602, sticky-note photo set 592) but four posts under 300. |

### By format and slot (same 16 posts)

| Group | Posts | Mean views | Median |
|---|---|---|---|
| Videos | 10 | 456 | 460 |
| Photo sets | 6 | 246 | 168 |
| 6am | 6 | 513 | 520 |
| 2pm | 4 | 371 | 366 |
| 10pm | 6 | 246 | 168 |

### What this says, and how sure it is

- Views per post rose from about 220 to about 350, and eight posts passed 430 (three did the week before). The sample is still 16 posts, so these are leads, not rules.
- The biggest gap this week is not between models (341 to 401) but between 6am videos (mean 513) and 10pm photo sets (mean 246). All six photo sets were at 10pm, so this review cannot say whether the format or the slot is the cause. The photo-set slot test above is meant to answer that.
- Broke to Rich "one thing at every rank" keeps working as a video: window 771, coffee 443, phone 434, after "eats" at 773 the week before. As photo sets the same idea gets 180 to 270.
- Full Game recovered once it stopped being a list of numbers on a plain background: a real place with the numbers in it (whiteboard, neon signs) did two to five times the document-style photo sets.
- Case: the two winners both open on something happening to the viewer (a radio call for Dr Smith, a note from triage) with the patient's quote right behind it. Quote-first on its own was not enough ("What's wrong with Mark?" 156, "Zoe searched the symptoms" 289).
- Weakest model: Case, narrowly and for the first time (mean 341, median 280). It gives up two 6am slots to the extras above. This is a close call: if the three models stay this close next week, skip the swap rather than rotate it for its own sake.
- The extras from the 23 Nov review: the phone video reached 434 in a day; the split screen "Same 24 hours" had 206 after 16 hours; the Mark Ellis photo set got 156.

### Extras planned at the 23 Nov review (all done)

| Slot (Sydney) | Replaces | Extra to make | Status |
|---|---|---|---|
| Fri 27 Nov, 10:00pm | Full Game photos | Case photo set in the style of "Would you catch this?" (612 views: the patient's quote in a speech bubble on slide 1, then the chart with the diagnosis row locked), with a patient not used before. It is that day's photo set. 27 Nov then has Case at 2pm and 10pm: different patients and treatments. | Done 24 Nov: "What's wrong with Mark?" (Mark Ellis), `kit/variants/case_photos_06_whats_wrong.py` |
| Sun 29 Nov, 6:00am | Full Game video | Broke to Rich video in the style of "What Dr John Smith eats at every rank" (773 views: one everyday thing upgrading rank by rank, rank name as the headline), with a new object. 29 Nov then has Broke to Rich at 6am and 2pm: give the 2pm one a different treatment, such as a split-screen comparison like "Mattress or mansion?" (612 views). | Done 28 Nov: "Dr John Smith's phone at every rank", `kit/variants/b2r_18_phone.py`; the 2pm post is the split screen "Same 24 hours. Intern vs ED Director." |


## Review of 16–22 Nov (metrics from Buffer, updated 2026-11-22 16:02 UTC)

21 posts, about 4,640 views in total (week one: about 1,820 across 11 posts). The two newest posts (22 Nov 2pm and 10pm) had under a day of data and are listed but left out of the averages. The 23 Nov posts had no data yet.

| Rank | Views | Likes | Avg watch | Posted (Sydney) | Model | Format | Hook |
|---|---|---|---|---|---|---|---|
| 1 | 773 | 11 | 6.8 s | 21 Nov 6am | Broke to Rich | video | What Dr John Smith eats at every rank. |
| 2 | 612 | 14 | 6.0 s | 19 Nov 2pm | Broke to Rich | video | Same doctor. Mattress or mansion? (split screen; last review's extra) |
| 2 | 612 | 1 | 5.7 s | 17 Nov 10pm | Case | photos | Would you catch this? (Clive Dunn: quote bubble, then locked chart) |
| 4 | 229 | 5 | 4.6 s | 19 Nov 6am | Case | video | Incoming. (Jack Thompson, emergency doors) |
| 5 | 227 | 3 | 4.8 s | 16 Nov 10pm | Broke to Rich | photos | One doctor. Five ranks. (staircase) |
| 6 | 226 | 0 | 3.9 s | 17 Nov 6am | Full Game | video | Think you could run an ER? (the job in numbers) |
| 7 | 225 | 9 | 6.5 s | 16 Nov 2pm | Full Game | video | 4 ways to play doctor. |
| 8 | 212 | 5 | 9.8 s | 16 Nov 6am | Case | video | Quote first, then A-D quiz (Chloe Marsh) |
| 9 | 189 | 0 | 5.8 s | 19 Nov 10pm | Broke to Rich | photos | Broke intern starter pack vs ED Director starter pack |
| 10 | 168 | 2 | 3.0 s | 22 Nov 6am | Case | video | Triage 1. Drop everything. (Victor Petrov). About 21 h of data |
| 11 | 156 | 0 | 2.5 s | 20 Nov 10pm | Case | photos | New wristband. New patient. (Paul Morgan) |
| 12 | 141 | 2 | 3.4 s | 18 Nov 2pm | Case | video | You're being paged. (Nicole Barnes) |
| 13 | 133 | 2 | 2.9 s | 21 Nov 2pm | Case | video | Who's behind curtain 3? (Tom Silva) |
| 14 | 127 | 0 | 3.3 s | 18 Nov 10pm | Full Game | photos | Now hiring: Emergency doctor. |
| 15 | 112 | 1 | 4.3 s | 17 Nov 2pm | Broke to Rich | video | Watch this number. (bank balance) |
| 16 | 100 | 1 | 1.8 s | 20 Nov 6am | Full Game | video | 163 patients. All of them talking. |
| 17 | 94 | 0 | 4.5 s | 21 Nov 10pm | Full Game | photos | The bill for running your own ER. |
| 18 | 92 | 1 | 3.2 s | 22 Nov 2pm | Case | video | Your next patient (Sean Murphy; last review's extra). About 13 h of data |
| 19 | 87 | 2 | 3.2 s | 20 Nov 2pm | Broke to Rich | video | Mom keeps texting Dr John Smith. |
| 20 | 84 | 3 | 3.7 s | 18 Nov 6am | Broke to Rich | video | 4 promotions from broke. |
| 21 | 43 | 0 | 3.1 s | 22 Nov 10pm | Broke to Rich | photos | How Dr John Smith gets to work. Every rank. About 5 h of data |

### By model (19 posts with about a day of data or more)

| Model | Posts | Mean views | Median | Notes |
|---|---|---|---|---|
| Broke to Rich | 7 | 298 | 189 | Two of the three breakout posts, and the most likes. Also three posts under 115, so it is the least even. |
| Case | 7 | 236 | 168 | One breakout (the photo set); the videos sit between 133 and 229. |
| Full Game | 5 | 154 | 127 | No post above 226. The two plain "numbers" videos did best; the document-style photo sets (job ad, bill) and the quote wall were the three weakest mature Full Game posts. |

### What this says, and how sure it is

- Three posts reached 600 to 770 views, about three times anything else. That is the first sign of a post breaking out of the 100 to 240 band, but it is three posts, so treat the pattern as a lead, not a rule.
- The clearest lead: Broke to Rich hooks built on one everyday thing ("what he eats at every rank", "mattress or mansion?") beat the abstract ones (bank balance, promotion stamps, text thread). The split-screen extra planned at the last review was one of the three.
- For Case, the patient's quote on the first frame or slide ("Would you catch this?", the Chloe Marsh quote video, last week's Megan Lewis set) has done better than opening on a prop (wristband, pager, curtain). The second "Your next patient" extra did not repeat week one's result, on 13 hours of data.
- Slot and format made little difference this week: mean views were 256 at 6am, 218 at 2pm and 234 at 10pm; videos 239, photo sets 234.
- Weakest model: Full Game, for the second week. It gives up two slots to the extras above. Its remaining posts should stay with short number-led videos rather than document-style photo sets.

## Review of 12–16 Nov (metrics from Buffer, updated 2026-11-15 22:55 UTC)

The account's first week. Buffer refreshes TikTok metrics about once a day, so the three newest posts had only a few hours of data and the 16 Nov 2pm post had none; they are listed but not used in the model averages.

| Rank | Views | Likes | Avg watch | Posted (Sydney) | Model | Format | Hook |
|---|---|---|---|---|---|---|---|
| 1 | 242 | 5 | 5.9 s | 14 Nov 6am | Full Game | video | 163 patients. One doctor. |
| 2 | 236 | 10 | 7.0 s | 15 Nov 6am | Broke to Rich | video | Same doctor. Two futures. (split screen) |
| 3 | 233 | 5 | 3.3 s | 13 Nov 6am | Case | video | Your next patient (Graham Peters) |
| 4 | 222 | 2 | 5.7 s | 14 Nov 10pm | Case | photos | "Why does it smell of burning in here?" (Megan Lewis) |
| 5 | 221 | 4 | 10.1 s | 13 Nov 10pm | Broke to Rich | photos | Broke intern to ED Director |
| 6 | 197 | 1 | 4.2 s | 15 Nov 2pm | Case | video | Your next patient (Priya Sharma), about 20 h of data |
| 7 | 169 | 2 | 3.3 s | 14 Nov 2pm | Broke to Rich | video | How did he afford this? (rewind) |
| 8 | 134 | 6 | 3.2 s | 13 Nov 2pm | Full Game | video | Run your own emergency room. |
| 9 | 89 | 0 | 2.5 s | 15 Nov 10pm | Full Game | photos | New here? The whole game in 4 swipes. About 12 h of data |
| 10 | 41 | 1 | 4.3 s | 16 Nov 6am | Case | video | Quote first, then A-D quiz (Chloe Marsh). About 4 h of data |
| 11 | 38 | 5 | 3.9 s | 12 Nov 10pm | Broke to Rich | video | Day 1. Broke intern. (first post on a new account) |
| – | no data yet | – | – | 16 Nov 2pm | Full Game | video | 4 ways to play doctor. |

Total: about 1,820 views across 11 posts with data.

### By model (posts with at least a day of data)

| Model | Posts | Mean views | Notes |
|---|---|---|---|
| Case | 2 | 228 | 217 if Priya (20 h) is included. The most consistent model: every Case post with a day of data is above 190. |
| Broke to Rich | 4 | 166 | 209 without the very first post, which went out to an account with no history. Holds the best likes (10) and the longest watch time (10.1 s on the photo set). |
| Full Game | 2 | 188 | Has the single best post and the weakest mature one; its photo set was trailing at 89 after 12 h. |

### What this says, and how sure it is

- The differences are small and the sample is tiny (two to four posts per model), so treat this as a first read, not a verdict. Nothing has broken out: every post is in the 130–240 range once it has a day of data.
- 6am posts hold three of the top three places. That may be the slot rather than the content; worth watching next week.
- Best performers to model on: "Same doctor. Two futures." (best engagement), "Your next patient" Case videos (most consistent), "163 patients. One doctor." (most views).
- Weakest model: Full Game, narrowly, once the first-ever post is set aside (mean 188, and the least consistent). It gives up two slots this week to the extras above. If its newer posts ("4 ways to play doctor", "Think you could run an ER?", "Now hiring") do well, the next review should reverse this.
