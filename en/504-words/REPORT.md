# 504 Essential Words — Complete Bilingual Draft Pack (`Lessons 01–42`)

Complete collection of **42 lessons** (`Lesson 01` through `Lesson 42`, **504 core target words**) authored for Reedance under `en/504-words/`, with full schema/contract compliance (`draftSchemaVersion: 1`).

## Summary Metrics

| Metric | Value |
| --- | --- |
| Lessons generated | **42 / 42** (`Lesson 01` – `Lesson 42`) |
| Core target words covered | **504 / 504** (12 core words per lesson, all linked in lesson sentences) |
| Total files created | **85** (`42 × .rddraft.json`, `42 × .story.txt`, `REPORT.md`) |
| Total vocabulary cards | **4,571** across all lessons (`91–123` per lesson) |
| Verb conjugation tables | **730** 6-row tables (Present simple or Past simple matching lesson usage) |
| Synonym / antonym entries | **11,035** (`100%` eligible POS coverage, intra-lesson `lexemeId` links set) |
| Learning sentences (`lyrics`) | **504** (`12` per lesson, `100%` line learning sheet coverage, `98%–100%` lexeme coverage) |
| Stories (`story` + `.story.txt`) | **42 stories** (`1,176` lines total, `28` lines / `3` pages each, `3,899` bold song-word tokens) |
| Exercises (`questions`) | **630** (`15` per lesson: choice + typing with `____` gap) |
| Grammar / idioms / sentences | **98** grammar notes, **84** idioms, **84** key sentences + curated `highlights` |
| Strict validation (`npm run validate:draft -- --strict`) | **42 / 42 passed — 0 errors, 0 warnings** |

## Authoring & Quality Architecture

- **Lesson structure (`Lesson NN/Lesson NN.{rddraft.json,story.txt}`)**:
  - Levels progress from `B1` (`Lessons 01–14`) to `B2` (`Lessons 15–32`) and `C1` (`Lessons 33–42`).
  - Every lesson opens with 12 original contextual sentences incorporating all 12 core words of that lesson (including `"client's"` in Lesson 06 mapped cleanly to `en:client`), paired with natural Persian & English translations and per-token glosses.
  - Thematic `vocabularyTables` include both the lesson's **Core 12 Words** and an external **Category Comparison Table** with dynamically verified checkmarks (`✓` / `—`).
- **Context-accurate POS & sense disambiguation**:
  - Cross-lesson polysemous words are overridden per lesson to reflect exact sentence grammar (e.g., `exhibit` noun in Lesson 11 vs verb in Lesson 23; `exhaust` noun in Lesson 12 vs verb in Lesson 27; `outlaw` verb in Lesson 25 vs noun in Lesson 28; `guide` verb in Lesson 28 vs noun in Lesson 26; `rival` adjective in Lesson 37 vs noun in Lesson 14; `used` standalone adjective in Lesson 24 vs `use` verb in Lesson 16; `fly` noun in Lesson 32; `light` adjective in Lesson 35; `record` adjective in Lesson 42; `well` noun in Lesson 36).
  - Line-specific token overrides cover dual-POS usage within single lessons (e.g., `warm` in `L04`, `light` in `L26`, `dry` in `L36`, `springs` in `L40`, plus story lines such as `plants`, `flares flared`, `slips`, `rows`).
- **Conjugation tables & identifiers**:
  - Non-auxiliary verbs include 6-row English + Persian conjugation tables selecting **Past simple** when all finite occurrences in that lesson are past tense and **Present simple** otherwise (including special handling for irregular verbs such as `be`, `abide`, `forbid`, `kneel`, `skim`, `thrust`).
  - Slug compliance: `"o'clock"` uses `lexemeId: "en:o-clock"` while preserving `lemma: "o'clock"` and `normalizedKey: "o'clock"`.
- **Story sync & twin `.story.txt`**:
  - Em-dashes are spaced cleanly (`" — "`), all `28` lines per lesson split across `3` pages (`10 + 10 + 8 <= 12` lines/page), `tokens.map(t => t.surface).join(" ")` matches `line.text` verbatim, and every reused song word carries its exact `lexemeId` (`storyWordGaps = 0`, `storyWordProblems = 0`, `storyWordMisses = 0`).

## Lesson Index

| Lesson | Level | Core 12 Words | Story Title | Vocab Cards | Verb Tables | Bold Story Tokens |
| --- | --- | --- | --- | ---: | ---: | ---: |
| Lesson 01 | B1 | abandon, keen, jealous, tact, oath, vacant, hardship, gallant, data, unaccustomed, bachelor, qualify | The Empty Office on Elm Street | 91 | 16 | 86 |
| Lesson 02 | B1 | corpse, conceal, dismal, frigid, inhabit, numb, peril, recline, shriek, sinister, tempt, wager | Midnight at Cedar Cabin | 96 | 16 | 102 |
| Lesson 03 | B1 | typical, minimum, scarce, annual, persuade, essential, blend, visible, expensive, talent, devise, wholesale | The Spice Maker's Formula | 92 | 12 | 81 |
| Lesson 04 | B1 | vapor, eliminate, villain, dense, utilize, humid, theory, descend, circulate, enormous, predict, vanish | The Mist Over Silver Lake | 95 | 13 | 103 |
| Lesson 05 | B1 | tradition, rural, burden, campus, majority, assemble, explore, topic, debate, evade, probe, reform | Debate on the Old Campus | 100 | 20 | 116 |
| Lesson 06 | B1 | approach, detect, defect, employee, neglect, deceive, undoubtedly, popular, thorough, client, comprehensive, defraud | The Auditor's Notebook | 93 | 18 | 91 |
| Lesson 07 | B1 | postpone, consent, massive, capsule, preserve, denounce, unique, torrent, resent, molest, gloomy, unforeseen | The Hidden Time Capsule | 100 | 15 | 123 |
| Lesson 08 | B1 | exaggerate, amateur, mediocre, variety, valid, survive, weird, prominent, security, bulky, reluctant, obvious | The Bulky Crate at the Gallery | 95 | 15 | 85 |
| Lesson 09 | B1 | vicinity, century, rage, document, conclude, undeniable, resist, lack, ignore, challenge, miniature, source | The Miniature Fountain in Old Town | 98 | 16 | 94 |
| Lesson 10 | B1 | excel, feminine, mount, compete, dread, masculine, menace, tendency, underestimate, victorious, numerous, flexible | The Climbing Club Finale | 102 | 18 | 92 |
| Lesson 11 | B1 | evidence, solitary, vision, frequent, glimpse, recent, decade, hesitate, absurd, conflict, minority, fiction | The Solitary Watchman's Journal | 101 | 19 | 96 |
| Lesson 12 | B1 | ignite, abolish, urban, population, frank, pollute, reveal, prohibit, urgent, adequate, decrease, audible | The Night Watch at Riverbend Mill | 101 | 18 | 80 |
| Lesson 13 | B1 | journalist, famine, revive, commence, observant, identify, migrate, vessel, persist, hazy, gleam, editor | The Dispatch from Harbor Bay | 112 | 15 | 98 |
| Lesson 14 | B1 | unruly, rival, violent, brutal, opponent, brawl, duplicate, vicious, whirling, underdog, thrust, bewildered | The Underdog in Ring Two | 97 | 13 | 71 |
| Lesson 15 | B2 | expand, alter, mature, sacred, revise, pledge, casual, pursue, unanimous, fortunate, pioneer, innovative | The Community Orchard Pledge | 101 | 18 | 99 |
| Lesson 16 | B2 | slender, surpass, vast, doubt, capacity, penetrate, pierce, accurate, microscope, grateful, cautious, confident | A Slender Lens on the Marsh | 107 | 13 | 86 |
| Lesson 17 | B2 | appeal, addict, wary, aware, misfortune, avoid, wretched, keg, nourish, harsh, quantity, opt | The Harsh Winter Appeal | 108 | 18 | 101 |
| Lesson 18 | B2 | tragedy, pedestrian, glance, budget, nimble, manipulate, reckless, horrid, rave, economical, lubricate, ingenious | The Economical Ferry Switch | 106 | 18 | 102 |
| Lesson 19 | B2 | harvest, abundant, uneasy, calculate, absorb, estimate, morsel, quota, threat, ban, panic, appropriate | The Autumn Quota at Stone Barn | 106 | 15 | 104 |
| Lesson 20 | B2 | emerge, jagged, linger, ambush, crafty, defiant, vigor, perish, fragile, captive, prosper, devour | Out of the Jagged Gorge | 106 | 20 | 92 |
| Lesson 21 | B2 | plea, weary, collide, confirm, verify, anticipate, dilemma, detour, merit, transmit, relieve, baffle | The Detour Signal on Route Four | 112 | 16 | 94 |
| Lesson 22 | B2 | warden, acknowledge, justice, delinquent, reject, deprive, spouse, vocation, unstable, homicide, penalize, beneficiary | The Workshop Inside Fairgate Hall | 105 | 13 | 76 |
| Lesson 23 | B2 | reptile, rarely, forbid, logical, exhibit, proceed, precaution, extract, prior, embrace, valiant, partial | The Botanical Reserve Gate | 118 | 16 | 78 |
| Lesson 24 | B2 | fierce, detest, sneer, scowl, encourage, consider, vermin, wail, symbol, authority, neutral, trifle | The Baker's Dove Sign | 113 | 21 | 95 |
| Lesson 25 | B2 | architect, matrimony, baggage, squander, abroad, fugitive, calamity, pauper, envy, collapse, prosecute, bigamy | The Architect's Saved Trunk | 109 | 19 | 102 |
| Lesson 26 | B2 | possible, compel, awkward, venture, awesome, guide, quench, betray, utter, pacify, respond, beckon | Across the Sandstone Canyon | 113 | 23 | 86 |
| Lesson 27 | B2 | despite, disrupt, rash, rapid, exhaust, severity, feeble, unite, cease, thrifty, miserly, monarch | The Thrifty Town Clock | 113 | 20 | 90 |
| Lesson 28 | B2 | outlaw, promote, undernourished, illustrate, disclose, excessive, disaster, censor, culprit, juvenile, bait, insist | The Reporter Who Wouldn't Back Down | 122 | 20 | 82 |
| Lesson 29 | B2 | toil, blunder, daze, mourn, subside, maim, comprehend, commend, final, exempt, vain, repetition | After the Valley Storm | 116 | 20 | 80 |
| Lesson 30 | B2 | depict, mortal, novel, occupant, appoint, quarter, site, quote, verse, morality, roam, attract | The Poets' Garden on Quarter Acre | 112 | 16 | 99 |
| Lesson 31 | B2 | commuter, confine, idle, idol, jest, patriotic, dispute, valor, lunatic, vein, uneventful, fertile | The Uneventful Express Line | 122 | 21 | 85 |
| Lesson 32 | B2 | refer, distress, diminish, maximum, flee, vulnerable, signify, mythology, provide, colleague, torment, loyalty | Loyalty on Old Lantern Pier | 116 | 18 | 73 |
| Lesson 33 | C1 | volunteer, prejudice, shrill, jolly, witty, hinder, lecture, abuse, mumble, mute, wad, retain | The Witty Volunteer Lecture | 121 | 22 | 115 |
| Lesson 34 | C1 | candidate, precede, adolescent, coeducational, radical, spontaneous, skim, vaccinate, untidy, utensil, sensitive, temperate | The Spontaneous Kitchen Class | 120 | 18 | 97 |
| Lesson 35 | C1 | vague, elevate, lottery, finance, obtain, cinema, event, discard, soar, subsequent, relate, stationary | The Cinema Flyer Mystery | 119 | 13 | 88 |
| Lesson 36 | C1 | prompt, hasty, scorch, tempest, soothe, sympathetic, redeem, resume, harmony, refrain, illegal, narcotic | Harmony After the Coastal Tempest | 117 | 18 | 79 |
| Lesson 37 | C1 | heir, majestic, dwindle, surplus, traitor, deliberate, vandal, drought, abide, unify, summit, heed | The Mountain Summit Spring | 113 | 15 | 102 |
| Lesson 38 | C1 | biography, drench, swarm, wobble, tumult, kneel, dejected, obedient, recede, tyrant, charity, verdict | After the Mudslide Verdict | 123 | 21 | 93 |
| Lesson 39 | C1 | unearth, depart, coincide, cancel, debtor, legible, placard, contagious, clergy, customary, transparent, scald | The Legible Churchyard Ledger | 121 | 18 | 108 |
| Lesson 40 | C1 | epidemic, obesity, magnify, chiropractor, obstacle, ventilate, jeopardize, negative, pension, vital, municipal, oral | The Fresh Air Courtyard Plan | 119 | 20 | 90 |
| Lesson 41 | C1 | complacent, wasp, rehabilitate, parole, vertical, multitude, nominate, potential, morgue, preoccupied, upholstery, indifference | The Vertical Workshop Comeback | 121 | 17 | 91 |
| Lesson 42 | C1 | maintain, snub, endure, wrath, expose, legend, ponder, resign, drastic, wharf, amend, ballot | The Final Ballot on Harbor Wharf | 119 | 19 | 94 |
