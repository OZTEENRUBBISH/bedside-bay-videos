# bedside.bay performance

Last weekly review: **2026-12-21** (Monday, Sydney time). Next review: first run on or after Monday 2026-12-28.

## Planned extras from this review (read before choosing models for a day)

| Slot (Sydney) | Replaces | Extra to make | Status |
|---|---|---|---|
| Sun 27 Dec, 6:00am | Broke to Rich video | Case video in the style of "Sean, 45, just asked you a question." (655 views) and "Ben, 22, just said this. You get 5 seconds." (525): the quote on screen from the first frame, put to the viewer as a question or a challenge. Use the patient posted longest ago. 27 Dec then has Case at 6am and 2pm: different patients and treatments. | Done 24 Dec: Mark Duval, "Mark, 42, just said this. Were you listening?" (a two-question quiz on his own words); 2pm is the Lucy Grant photo set |

All other slots follow the normal rotation in CLAUDE.md. For Broke to Rich's own video slots this week, prefer a continuous or new treatment ("Watch this room. Don't blink." 647, "Rich doctor: loading..." 457) over another "one object at every rank" cut (pet 198, pen 200 after a day).

**TikTok photo posts work again (from 22 Dec).** The 2pm photo sets of 19, 20 and 21 Dec all ended with Buffer status error ("TikTok is currently experiencing issues with publishing photo posts") and were not posted; they were left in Buffer as they are (not deleted, not recreated): Full Game "Day 1. Your pager won't stop." (6b221352ff6a6920646c02ad), Broke to Rich "Dr John Smith's TV. Every rank." (6b2608ca87352906befd40b3), Case "Nina, 30, just said this. You get ONE question." (6b2608cc87352906befd40b6). The 22 Dec 2pm photo set (fine print) was **sent** (checked 22 Dec), so the run of 22 Dec went back to one photo set a day (25 Dec 2pm, Full Game recipe). 24 Dec has no photo set (its 2pm Case post was made as a video on 21 Dec). Each run: check that the latest photo set was sent; if photo posts fail again, make that day's 2pm post a video and say so in the report. The three unposted photo sets have never been published, so their files may be used as new posts (without deleting the errored ones); none has been scheduled yet.

**Photo sets.** The slot test of 3–9 Dec showed the gap to videos is the format, not the slot; the daily photo set follows the rotation Full Game, Broke to Rich, Case, in that model's normal slot (29 Dec was Broke to Rich, "Dr John Smith's mail. Every rank.", at 2pm, so 30 Dec is Case; the 26 Dec photo set was sent, checked 26 Dec). See the note for Max in the 7–13 Dec review.

**Case patients.** Every patient in `kit/cases.json` has had a Case post. Second round so far: Graham Peters (8 Dec), Megan Lewis (9 Dec), Priya Sharma (10 Dec 6am, "She just skipped the whole line."), Clive Dunn (11 Dec 10pm, "9 words. That's all you get."), Chloe Marsh (12 Dec 6am extra, "Just walked in. Listen."), Nicole Barnes (12 Dec 2pm photo set, "3 patients. All Triage 2. Who do you see first?", with Graham Peters and Clive Dunn as the other two cards), Jack Thompson (13 Dec 6am, "Which word do you ask about first?"), Paul Morgan (14 Dec 10pm, "Just dropped this on you."), Tom Silva (15 Dec 2pm photo set, "Straight from the gym. Then he said this."), Victor Petrov (16 Dec 6am, "Triage 1. One word at a time."), Sean Murphy (17 Dec 10pm, "Just asked you a question."), Rita Alvarez (18 Dec 2pm photo set, "Fill in the blank."), Ben Taylor (19 Dec 6am, "You get 5 seconds."), Nina Castillo (20 Dec 6am extra, "Now read it again."), Mark Ellis (20 Dec 10pm, "Comes in waves."), Nina Kaur (21 Dec 2pm photo set, "You get ONE question."), Zoe Martin (22 Dec 6am, "Lights down."), Joan Harper (23 Dec 10pm, "Scratch it off."), Ethan Brooks (24 Dec 2pm, "Write it down."), Kai Tanaka (25 Dec 6am, "Now look up."), Josh Nguyen (26 Dec 10pm, "Guess the triage. 1 to 5."), Mark Duval (27 Dec 6am extra, "Were you listening?"), Lucy Grant (27 Dec 2pm photo set, "Easiest case in the ER?"). Bob Harris (28 Dec 6am, "Pause to pick your first move."). The second round is complete. Third round so far: Graham Peters (29 Dec 10pm, "How worried are you? 1 to 10."); next is the patient posted longest ago (Megan Lewis, then Priya Sharma, Clive Dunn, ...). More cases from the game's library would help: ask Max.

**Buffer media (from 10 Dec).** The Buffer `create_post` tool now takes media by asset id: after the push, call `upload_asset` with each raw GitHub URL (Buffer copies the file), then pass the returned ids in `assets`. The 13 Dec posts were made this way.

The 25 Nov 2pm post ("Done watching medical dramas?", Buffer id 6b026f69d5eabfb8cc808042) is still in Buffer with status error and was left as it is.

## Review of 14–20 Dec (metrics from Buffer, updated 2026-12-20 11:31 UTC)

19 posts went out and 2 photo sets failed (see above); about 6,420 views in total (the week before: about 7,040 across 21 posts when it was reviewed). Buffer's numbers were about a day old at this review, so the two newest posts (20 Dec 6am and 10pm) had under a day of data and are listed but left out of the averages. The 21 Dec 6am post had no data yet.

| Rank | Views | Likes | Avg watch | Posted (Sydney) | Model | Format | Hook |
|---|---|---|---|---|---|---|---|
| 1 | 683 | 1 | 7.8 s | 15 Dec 2pm | Case | photos | Straight from the gym. Then Tom, 27, said this. (Tom Silva) |
| 2 | 655 | 2 | 5.5 s | 17 Dec 10pm | Case | video | Sean, 45, just asked you a question. (Sean Murphy) |
| 3 | 647 | 18 | 6.1 s | 16 Dec 10pm | Broke to Rich | video | Watch this room. Don't blink. |
| 4 | 525 | 3 | 6.5 s | 19 Dec 6am | Case | video | Ben, 22, just said this. You get 5 seconds. (Ben Taylor) |
| 5 | 497 | 5 | 6.1 s | 18 Dec 10pm | Broke to Rich | video | Dr John Smith's stethoscope at every rank. |
| 6 | 457 | 3 | 5.9 s | 18 Dec 6am | Broke to Rich | video | Rich doctor: loading... |
| 7 | 446 | 8 | 4.1 s | 14 Dec 6am | Full Game | video | Spin the wheel. What's your shift tonight? |
| 8 | 414 | 3 | 6.6 s | 15 Dec 10pm | Full Game | video | This is 1 patient. Easy, right? |
| 9 | 396 | 2 | 3.4 s | 17 Dec 6am | Full Game | video | 2 truths. 1 lie. Spot the lie. |
| 10 | 272 | 5 | 3.9 s | 16 Dec 6am | Case | video | Victor, 58. Triage 1. One word at a time. (Victor Petrov) |
| 11 | 236 | 0 | 3.9 s | 18 Dec 2pm | Case | photos | Fill in the blank. Rita, 59, just told you: (Rita Alvarez) |
| 12 | 200 | 1 | 6.7 s | 19 Dec 10pm | Broke to Rich | video | Dr John Smith's pen at every rank. About a day of data |
| 13 | 198 | 2 | 6.0 s | 15 Dec 6am | Broke to Rich | video | Dr John Smith's pet at every rank. |
| 14 | 189 | 2 | 2.8 s | 14 Dec 10pm | Case | video | Paul, 58, just dropped this on you. (Paul Morgan) |
| 15 | 181 | 3 | 4.4 s | 20 Dec 6am | Case | video | Nina, 34, just said this. Now read it again. (Nina Castillo). About 17 h of data |
| 16 | 166 | 0 | 3.6 s | 16 Dec 2pm | Full Game | photos | 4 doors. Pick one. Comment A, B, C or D. |
| 17 | 140 | 0 | 2.7 s | 14 Dec 2pm | Broke to Rich | photos | Dr John Smith's day off. Every rank. |
| 18 | 106 | 0 | 2.4 s | 17 Dec 2pm | Broke to Rich | photos | Dr John Smith's birthday. Every rank. |
| 19 | 11 | 0 | 2.0 s | 20 Dec 10pm | Case | video | Mark, 38, just said: ... Comes in waves. (Mark Ellis). Under an hour of data |
| – | not posted | | | 19 Dec 2pm | Full Game | photos | Day 1. Your pager won't stop. (Buffer error) |
| – | not posted | | | 20 Dec 2pm | Broke to Rich | photos | Dr John Smith's TV. Every rank. (Buffer error) |

The posts of 13 Dec 2pm and 10pm (81 and 100 views at the last review) were not re-read this time.

### By model (17 posts with about a day of data or more)

| Model | Posts | Mean views | Median | Notes |
|---|---|---|---|---|
| Case | 6 | 427 | 398 | The week's two best posts (Tom's gym-bag photo set 683, Sean's question 655) and Ben's 5 seconds (525); Victor (272) and Paul (189) missed. Its four videos average 410. |
| Full Game | 4 | 356 | 405 | Three steady videos (446, 414, 396; mean 419), no hit and no miss; the doors photo set got 166. |
| Broke to Rich | 7 | 321 | 200 | The room glow-up (647, and 18 likes, the most of the week), the stethoscope (497) and loading (457) did well; the pet (198) and pen (200 after a day) did not; both photo sets were the week's weakest (140, 106). Its five videos average 400. |

### By format and slot (same 17 posts)

| Group | Posts | Mean views | Median |
|---|---|---|---|
| Videos | 12 | 408 | 430 |
| Photo sets | 5 | 266 | 166 |
| 6am (all videos) | 6 | 382 | 421 |
| 2pm (all photo sets) | 5 | 266 | 166 |
| 10pm (all videos) | 6 | 434 | 456 |

### What this says, and how sure it is

- Views per post with a full day of data held at about 365 (360 to 380 in the three weeks before). The total fell because two photo sets were never posted and the newest numbers were a day old. Still under 20 posts, so these are leads, not rules.
- The three models' videos are level: Full Game 419, Case 410, Broke to Rich 400. What separates posts is the hook, not the model.
- A photo set was the best post of the week for the first time (Tom, 683 views, 7.8 s average watch, the longest of the week): a quote over a flat-lay of his gym bag. The other four photo sets got 106 to 236, so photo sets as a whole are still well behind videos (266 against 408).
- Case quote videos work best when the viewer is asked to do something with the quote (answer his question 655, read it in 5 seconds 525) and less when the quote is only animated (one word at a time 272, dropped 189).
- Broke to Rich: the continuous-shot room (647) beat every "one object at every rank" cut this week. Those cuts still work for a status object (stethoscope 497) and miss otherwise (pet 198, pen 200, after wallet 160 the week before).
- Full Game as a game put to the viewer is steady at about 400 to 450 (wheel 446, 2 truths 396) but has not repeated "True or false?" (645).
- Weakest model: Broke to Rich by mean (321), because of its two photo sets and two object cuts. It gives up one video slot to the Case extra above; a second extra is not planned because the models' videos are this close.
- The extras from the 14 Dec review: the stethoscope video got 497 (above the model's video average); the Nina Castillo quote video had 181 views after about 17 hours.

### Extras planned at the 14 Dec review (all done)

| Slot (Sydney) | Replaces | Extra to make | Status |
|---|---|---|---|
| Fri 18 Dec, 10:00pm | Full Game video | Broke to Rich video in the style of "Dr John Smith's watch at every rank." (854 views) and "alarm at every rank" (551), with a new object. | Done: "Dr John Smith's stethoscope at every rank." (497 views) |
| Sun 20 Dec, 6:00am | Full Game video | Case video in the style of "9 words. That's all you get." (556 views) and "She just skipped the whole line." (550). | Done: "Nina, 34, just said this. Now read it again." (Nina Castillo, 181 views after about 17 h) |

## Review of 7–13 Dec (metrics from Buffer, updated 2026-12-13 18:24 UTC)

21 posts, about 7,040 views in total (the week before: about 7,780 across 21 posts when it was reviewed). The two newest posts (13 Dec 2pm and 10pm) had under a day of data and are listed but left out of the averages. The 14 Dec posts had no data yet.

| Rank | Views | Likes | Avg watch | Posted (Sydney) | Model | Format | Hook |
|---|---|---|---|---|---|---|---|
| 1 | 854 | 17 | 5.9 s | 7 Dec 10pm | Broke to Rich | video | Dr John Smith's watch at every rank. |
| 2 | 645 | 9 | 5.4 s | 11 Dec 6am | Full Game | video | True or false? ER edition. |
| 3 | 556 | 3 | 7.3 s | 11 Dec 10pm | Case | video | Clive, 69, just said: 9 words. That's all you get. (Clive Dunn) |
| 4 | 551 | 11 | 6.8 s | 10 Dec 10pm | Broke to Rich | video | Dr John Smith's alarm at every rank. |
| 5 | 550 | 8 | 6.2 s | 10 Dec 6am | Case | video | She just skipped the whole line. Triage 1. (Priya Sharma) |
| 6 | 459 | 11 | 4.8 s | 8 Dec 10pm | Case | video | They just called your name. "Dr John Smith to Bay 2." (Graham Peters) |
| 7 | 424 | 4 | 4.8 s | 13 Dec 6am | Case | video | Jack, 30, just said this. Which word do you ask about first? (Jack Thompson) |
| 8 | 386 | 4 | 5.3 s | 7 Dec 6am | Full Game | video | Read the monitor. That's your whole job. |
| 9 | 382 | 3 | 4.9 s | 8 Dec 6am | Full Game | video | The ER vending machine. Everything in it is free. |
| 10 | 364 | 0 | 5.4 s | 7 Dec 2pm | Full Game | photos | 5 things nobody tells you before Day 1 in the ER. |
| 11 | 360 | 1 | 5.5 s | 12 Dec 6am | Case | video | Chloe, 28, just walked in. Listen. (Chloe Marsh) |
| 12 | 277 | 1 | 5.5 s | 12 Dec 2pm | Case | photos | 3 patients. All Triage 2. Who do you see first? (Nicole Barnes) |
| 13 | 177 | 1 | 2.5 s | 9 Dec 2pm | Case | photos | Triage just messaged you. (Megan Lewis) |
| 14 | 173 | 3 | 5.7 s | 8 Dec 2pm | Broke to Rich | photos | Where Dr John Smith sits after a shift. Every rank. |
| 15 | 161 | 2 | 6.3 s | 11 Dec 2pm | Broke to Rich | photos | Guess his rank. Dr John Smith just emptied his pockets. |
| 16 | 160 | 2 | 4.2 s | 9 Dec 6am | Broke to Rich | video | Dr John Smith's wallet at every rank. |
| 17 | 146 | 0 | 3.5 s | 10 Dec 2pm | Full Game | photos | Which doctor are you? Pick your first move. |
| 18 | 120 | 0 | 3.2 s | 12 Dec 10pm | Full Game | video | Unboxing an entire ER. |
| 19 | 110 | 1 | 3.7 s | 9 Dec 10pm | Full Game | video | Bored tonight? Here's your prescription. |
| 20 | 100 | 1 | 6.7 s | 13 Dec 10pm | Full Game | video | Memory test. 4 numbers. No pausing.. About 7 h of data |
| 21 | 81 | 0 | 5.4 s | 13 Dec 2pm | Full Game | photos | 5 badges on the table. Which one would you reach?. About 15 h of data |

Late numbers for the week before: the Bob Harris photo set "Half an hour. Still bleeding." (6 Dec 2pm) grew from 410 to 765 views, the plant video (6 Dec 6am) from 396 to 628, and "One hospital. Four floors." (6 Dec 10pm) from 127 to 499. Posts keep gaining for several days, so the newest rows above will rise.

### By model (19 posts with about a day of data or more)

| Model | Posts | Mean views | Median | Notes |
|---|---|---|---|---|
| Case | 7 | 400 | 424 | The steadiest model: all five videos between 360 and 556 (mean 470). Its two photo sets got 177 and 277. |
| Broke to Rich | 5 | 380 | 173 | The best post so far (watch, 854) and the alarm (551), but the wallet video missed (160) and both photo sets were low (173, 161). Its three videos average 522. |
| Full Game | 7 | 308 | 364 | "True or false?" did well (645); the monitor and vending machine were middling (386, 382); the prescription (110) and unboxing (120) videos missed. |

### By format and slot (same 19 posts)

| Group | Posts | Mean views | Median |
|---|---|---|---|
| Videos | 13 | 427 | 424 |
| Photo sets | 6 | 216 | 175 |
| 6am (all videos) | 7 | 415 | 386 |
| 2pm (all photo sets) | 6 | 216 | 175 |
| 10pm (all videos) | 6 | 442 | 505 |

### What this says, and how sure it is

- Views per post held at about 360 to 380 for the third week. Still about 20 posts a week, so these are leads, not rules.
- Videos again got about twice the views of photo sets (427 against 216), for the third week running. Asking the viewer a question over a flat-lay did not lift this week's photo sets (5 things 364, three patients 277, pockets 161, which doctor 146). **For Max:** the one change most likely to lift total views is making the daily photo set every second or third day instead. That is a change to CLAUDE.md, so it is left as it is until you say.
- Broke to Rich "one thing at every rank" videos are still the account's best single format when the object is a status object people recognise (watch 854, alarm 551, plant 628 after a week); the wallet (160) shows it is not automatic.
- Case quote-first videos are the most reliable: five out of five between 360 and 556, with the longest watch time on "9 words" (7.3 s).
- Full Game works as a quiz with an answer ("True or false?" 645) and misses when it is the four numbers placed inside an object (prescription 110, unboxing 120, vending machine 382).
- Weakest model: Full Game (mean 308 against 380 and 400). It gives up two video slots to the extras above.
- The extras from the 7 Dec review: the Chloe Marsh quote video got 360 (below the Case video average); the memory test had 100 views after about 7 hours.

### Extras planned at the 7 Dec review (all done)

| Slot (Sydney) | Replaces | Extra to make | Status |
|---|---|---|---|
| Sat 12 Dec, 6:00am | Broke to Rich video | Case video in the style of "Someone in bed 7 just said this." (646 views) and "He said one sentence." (640), with Chloe Marsh. | Done 9 Dec: "Chloe, 28, just walked in. Listen." (360 views) |
| Sun 13 Dec, 10:00pm | Broke to Rich video | Full Game video in the style of "The whole game in 12 seconds. Go." (610 views) and "How far would you get in the ER?" (607). | Done 10 Dec: "Memory test. 4 numbers. No pausing." (100 views after about 7 h) |

## Review of 30 Nov–6 Dec (metrics from Buffer, updated 2026-12-07 01:17 UTC)

21 posts, about 7,780 views in total (the week before: about 6,320 across 18 posts). The newest post (6 Dec 10pm) had about 14 hours of data and is listed but left out of the averages. The 7 Dec posts had little or no data yet.

| Rank | Views | Likes | Avg watch | Posted (Sydney) | Model | Format | Hook |
|---|---|---|---|---|---|---|---|
| 1 | 646 | 8 | 4.7 s | 1 Dec 6am | Case | video | Someone in bed 7 just said this. (Kai Tanaka) |
| 2 | 640 | 6 | 4.8 s | 30 Nov 2pm | Case | video | He said one sentence. (Ethan Brooks) |
| 3 | 610 | 18 | 6.2 s | 2 Dec 6am | Full Game | video | The whole game in 12 seconds. Go. |
| 4 | 607 | 14 | 6.0 s | 1 Dec 2pm | Full Game | video | How far would you get in the ER? |
| 5 | 603 | 17 | 7.5 s | 2 Dec 2pm | Broke to Rich | video | Dr John Smith's shoes at every rank. |
| 6 | 601 | 10 | 7.4 s | 4 Dec 10pm | Broke to Rich | video | The broke Intern looks in the mirror. |
| 7 | 484 | 8 | 5.8 s | 3 Dec 10pm | Full Game | video | Your locker is ready. Day 1, Dr John Smith. |
| 8 | 432 | 4 | 6.7 s | 5 Dec 10pm | Case | video | How it started: Lucy was making the bed. How it's going: Bay 9. Your ER. (Lucy Grant) |
| 9 | 410 | 7 | 5.3 s | 6 Dec 2pm | Case | photos | Half an hour. Still bleeding. (Bob Harris) |
| 10 | 396 | 8 | 6.2 s | 6 Dec 6am | Broke to Rich | video | Dr John Smith's plant at every rank. |
| 11 | 390 | 6 | 6.2 s | 3 Dec 2pm | Case | video | Bay 6 just pressed the call button. (Josh Nguyen) |
| 12 | 376 | 1 | 5.5 s | 1 Dec 10pm | Broke to Rich | photos | What's in Dr John Smith's bag? Every rank. |
| 13 | 327 | 1 | 5.4 s | 4 Dec 6am | Broke to Rich | video | Dr John Smith's desk at every rank. |
| 14 | 190 | 3 | 4.6 s | 3 Dec 6am | Broke to Rich | photos | Dr John Smith's front door. Every rank. |
| 15 | 183 | 1 | 4.0 s | 5 Dec 6am | Full Game | video | Four drawers. The whole job is inside. |
| 16 | 177 | 2 | 4.1 s | 2 Dec 10pm | Case | photos | How urgent is this? Triage 1 to 5. Guess. (Mark Duval) |
| 17 | 172 | 2 | 2.5 s | 30 Nov 6am | Broke to Rich | video | Dr John Smith's wish list. Day 1. |
| 18 | 150 | 2 | 2.9 s | 30 Nov 10pm | Full Game | photos | 4 numbers. One job. Can you guess them? |
| 19 | 138 | 0 | 4.4 s | 4 Dec 2pm | Full Game | photos | Day 1 in the ER. Here's the map. |
| 20 | 127 | 2 | 3.9 s | 6 Dec 10pm | Full Game | video | One hospital. Four floors. Tonight it's all yours. About 14 h of data |
| 21 | 121 | 0 | 3.4 s | 5 Dec 2pm | Broke to Rich | photos | Dr John Smith's keys. Every rank. |

Late numbers for the week before: "Same 24 hours. Intern vs ED Director." (29 Nov 2pm) grew from 206 to 714 views, which makes it that week's second-best post; "3 clues. 1 patient." (29 Nov 10pm) grew from 74 to 230.

### By model (20 posts with about a day of data or more)

| Model | Posts | Mean views | Median | Notes |
|---|---|---|---|---|
| Case | 6 | 449 | 421 | The two best posts of the week (646, 640), both quote-first videos. Its four videos average 527; its two photo sets 294. |
| Full Game | 6 | 362 | 334 | Three videos above 480 (12 seconds 610, corridor 607, locker 484) and the most likes and the only shares; the cart drawers video missed (183) and both photo sets were the week's weakest (150, 138). |
| Broke to Rich | 8 | 348 | 352 | Shoes (603) and the mirror (601) did well; the wish list (172) and two of three photo sets (190, 121) did not. Its five videos average 420. |

### By format and slot (same 20 posts)

| Group | Posts | Mean views | Median |
|---|---|---|---|
| Videos | 13 | 469 | 484 |
| Photo sets | 7 | 223 | 177 |
| 6am | 7 | 361 | 327 |
| 2pm | 7 | 416 | 410 |
| 10pm | 6 | 370 | 404 |
| 6am videos | 6 | 389 | 362 |
| 2pm videos | 4 | 560 | 605 |
| 10pm videos | 3 | 506 | 484 |

### What this says, and how sure it is

- Views per post rose again, from about 350 to about 380, and six posts passed 600 (two did the week before). Still 20 posts, so these are leads, not rules.
- The format gap is now clear of the slot: videos average about twice what photo sets do in every slot. With photo sets taken out, the three slots are close (389, 560, 506), and 6am is no longer the best slot.
- Case led for the first time. What the two winners share is the patient's quote on screen from the first frame with almost nothing else ("Someone in bed 7 just said this.", "He said one sentence."). Case videos that open on a device instead (call button 390, how it started 432) did less.
- Full Game works when it challenges the viewer and keeps moving (12 seconds, How far would you get: both about 610 with 14 to 18 likes). A static object holding the four numbers was hit and miss (locker 484, cart drawers 183).
- Broke to Rich "one thing at every rank" is settling lower than its early highs: shoes 603, plant 396, desk 327 (after window 771 and eats 773). The mirror video (601), a different treatment, matched the best of them. Vary the treatment more often rather than only the object.
- Weakest model: Broke to Rich, narrowly (mean 348 against 362 for Full Game), and mostly because it carried three photo sets. It gives up two video slots to the extras above. If the models stay this close next week, skip the swap.
- The extras from the 30 Nov review: the desk video got 327 (below the model's video average); the monitor video (7 Dec 6am) had 83 views after about six hours.

### Extras planned at the 30 Nov review (all done)

| Slot (Sydney) | Replaces | Extra to make | Status |
|---|---|---|---|
| Fri 4 Dec, 6:00am | Case video | Broke to Rich video in the style of "The view from his window at every rank" (771 views), with a new place or object. | Done 1 Dec: "Dr John Smith's desk at every rank" (327 views) |
| Mon 7 Dec, 6:00am | Case video | Full Game video in the style of "The board is full" (561 views) and "Your ER just opened" (478). | Done 5 Dec: "Read the monitor. That's your whole job." (`kit/variants/fullgame_20_monitor.py`) |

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
