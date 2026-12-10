# Barron's 1100 Words You Need to Know (7th Edition) — Complete Bilingual Draft Pack (`Weeks 01–46`)

Complete collection of **184 daily lessons** (`Week 01 - Day 1` through `Week 46 - Day 4`, covering all **46 weeks**, **920 daily target word slots** / **912 unique headwords**, and all **184 official daily idioms**) authored for Reedance under `en/1100-words/`, with full schema and strict validator compliance (`draftSchemaVersion: 1`).

## Summary Metrics

| Metric | Value |
| --- | --- |
| Lessons generated | **184 / 184** (`Week 01 - Day 1` – `Week 46 - Day 4`) |
| Core target words covered | **920 / 920 slots** (**912 unique headwords**, 5 core words per day, 100% linked in sentences) |
| Official daily idioms | **184 / 184** (7th Edition, anchored cleanly in `line-6`) |
| Total files created | **369** (`184 × .rddraft.json`, `184 × .story.txt`, `REPORT.md`) |
| Total vocabulary cards | **17,013** across all lessons (`83–100` per lesson, avg `92.5`) |
| Verb conjugation tables | **2,956** 6-row English + Persian tables (Present simple or Past simple matched to lesson usage, `0` fallback rows) |
| Synonym / antonym entries | **42,319** (`100%` eligible POS coverage with intra-lesson `lexemeId` links) |
| Learning sentences (`lyrics`) | **1,472** (`8` per lesson, `100%` line learning sheet coverage, `98%–100%` lexeme coverage) |
| Stories (`story` + `.story.txt`) | **184 stories** (`4,968` lines total, `27` lines / `3` pages each, `15,044` bold song-word tokens) |
| Exercises (`questions`) | **2,760** (`15` per lesson: choice + typing with `____` gap) |
| Grammar / idioms / sentences | **552** grammar notes, **184** idioms, **368** key sentences + curated `highlights` |
| Strict validation (`npm run validate:draft -- --strict`) | **184 / 184 passed — 0 errors, 0 warnings** |

## Authoring & Quality Architecture

- **Curriculum & Edition Alignment (7th Edition)**:
  - Verified week-by-week and day-by-day against Barron's *1100 Words You Need to Know* (7th Edition), covering all 46 weeks × 4 days = 184 lessons (`Week WW - Day D/Week WW - Day D.{rddraft.json,story.txt}`).
  - Levels progress cleanly across CEFR stages: `B2` (`Weeks 01–15`, 60 lessons), `C1` (`Weeks 16–32`, 68 lessons), and `C2` (`Weeks 33–46`, 56 lessons).
  - Multi-word phrases (`bona fide`, `au courant`, `sine qua non`, `quid pro quo`, `status quo`, `ad infinitum`, `de facto`, `raison d'etre`, etc.) are tokenized atomically so every daily target links intact.
- **Line & Vocabulary Craft**:
  - Lines `1–5` introduce the 5 daily target words naturally; `line-6` weaves the official 7th-edition daily idiom with a dedicated bilingual idiom card and historical/cultural `contextFa` / `contextEn` notes; lines `7–8` reinforce the scene in varied clause structures (`line-1..3`, `line-4..5`, `line-6..8` covered 100% across 3 grammar cards).
  - Context-sensitive POS and surface disambiguation covers cross-lesson polysemy (`countenance` verb vs noun, `flay` verb, `wince`/`burgeoned` verb tables, `may` modal verb, capitalized `March` month vs lowercase/inflected `march`/`marching`/`marched` verb, `saw` past verb vs `saw` tool noun).
  - Every `example` sentence is original and disjoint from its lesson's lyric lines, uses exact American English (`en-US`), and includes IPA + Persian phonetic reading (`faReading`) with zero gaps.
- **Verb Conjugation & Story Integrity**:
  - Full Persian auxiliary/causative conjugation covers regular `-یدن`, causative `-اندن`, compound preverb stems, and irregular Persian stems (`0` `[first]*6` fallback rows across all 2,956 tables).
  - Stories span `3` pages × `9` lines (`27` lines) paired verbatim with `.story.txt`, with `100%` `storyWords` sync (`storyWordGaps = 0`, `storyWordProblems = 0`, `storyWordMisses = 0`) and clean full glossing (`0` tautological glosses, `0` attached em-dashes).

## Lesson Index (`Week 01 - Day 1` – `Week 46 - Day 4`)

| Lesson | Level | Core 5 Words | Official Idiom | Story Title | Vocab Cards | Verb Tables | Bold Story Tokens |
| --- | --- | --- | --- | --- | ---: | ---: | ---: |
| Week 01 - Day 1 | B2 | voracious, indiscriminate, eminent, steeped, replete | eat humble pie | The Cedar Shelf Mystery | 100 | 16 | 115 |
| Week 01 - Day 2 | B2 | abound, technology, prognosticate, abode, automaton | a pig in a poke | Lanterns Inside the Sealed Crate | 92 | 13 | 65 |
| Week 01 - Day 3 | B2 | paradox, realm, annals, compound, tinge | a flash in the pan | Ink in the Brass Compass | 95 | 11 | 77 |
| Week 01 - Day 4 | B2 | badger, implore, drudgery, interminable, perceive | get one's ducks in a row | Morning at the Ferry Pier | 97 | 18 | 78 |
| Week 02 - Day 1 | B2 | laconic, throng, intrepid, accost, reticent | sword of Damocles | Silent Guide of the White Ridge | 94 | 18 | 72 |
| Week 02 - Day 2 | B2 | furtive, felon, plethora, hapless, irate | Pyrrhic victory | Too Late at the Honey Orchard | 100 | 19 | 67 |
| Week 02 - Day 3 | B2 | pretext, fabricate, adroit, gesticulate, vigilant | wet blanket | The Clockshop Watchman | 96 | 15 | 57 |
| Week 02 - Day 4 | B2 | avid, cajole, rudimentary, enhance, nuance | the stars align | Violin Strings Under April Skies | 94 | 19 | 97 |
| Week 03 - Day 1 | B2 | loathe, reprimand, lackluster, caustic, wrest | crocodile tears | Cold Rain on the Stage Timber | 98 | 20 | 68 |
| Week 03 - Day 2 | B2 | infamous, jostle, dupe, incipient, inadvertent | carry the day | Brass Lanterns in the Market Lane | 93 | 13 | 63 |
| Week 03 - Day 3 | B2 | ominous, tremulous, repudiate, cessation, bristle | paint oneself into a corner | Smoke Over the Stone Bridge | 90 | 11 | 64 |
| Week 03 - Day 4 | B2 | euphemism, mundane, incongruous, condolence, stipulate | go up in smoke | Lanterns After the Fire | 98 | 19 | 74 |
| Week 04 - Day 1 | B2 | alacrity, disdain, belligerent, intimidate, feint | throw down the gauntlet | Chalk Challenge at the Ferry Dock | 91 | 22 | 66 |
| Week 04 - Day 2 | B2 | pugnacious, promulgate, brash, scoff, belittle | feeling no pain | Chimes Over the Apple Press | 88 | 17 | 77 |
| Week 04 - Day 3 | B2 | tangible, laceration, castigate, sordid, octogenarian | Hobson's choice | Two Choices at the Cedar Gate | 91 | 17 | 70 |
| Week 04 - Day 4 | B2 | solace, aspirant, dregs, frenzy, scurrilous | rule the roost | Calm Dawn in the Tea Garden | 92 | 16 | 87 |
| Week 05 - Day 1 | B2 | rampant, inane, ethics, concur, clandestine | stock-in-trade | Night Signals by the Salt Mill | 90 | 19 | 79 |
| Week 05 - Day 2 | B2 | flagrant, admonish, duress, culprit, inexorable | take down a peg | Storm Warning on the Ridge | 93 | 16 | 68 |
| Week 05 - Day 3 | B2 | egregious, distraught, duplicity, acrimonious, paucity | pass the buck | Whose Signature on the Ledger? | 93 | 13 | 66 |
| Week 05 - Day 4 | B2 | elicit, pernicious, tolerate, construe, impunity | lionize a person | Applause at the Library Steps | 91 | 18 | 61 |
| Week 06 - Day 1 | B2 | affluent, feasible, discern, sally, consternation | meat and potatoes | Bread and Broth at the Quarry | 96 | 14 | 62 |
| Week 06 - Day 2 | B2 | precocious, perfunctory, chagrin, perverse, deride | red-letter day | Chalk Letters on Blue Slate | 93 | 11 | 65 |
| Week 06 - Day 3 | B2 | disparage, laudable, fiasco, masticate, eschew | let sleeping dogs lie | Quiet Peace Under Elm Shadows | 96 | 18 | 97 |
| Week 06 - Day 4 | B2 | quell, verbose, confidant, obsolescence, dubious | thumbs down | Lantern Votes in Town Hall | 91 | 18 | 71 |
| Week 07 - Day 1 | B2 | implacable, paroxysm, untoward, jurisdiction, skirmish | cause célèbre | Cold Wind at the Lock Gate | 89 | 18 | 74 |
| Week 07 - Day 2 | B2 | harass, monolithic, arbitrary, indigent, fray | for a song | Cedar Violins at Fair Price | 95 | 20 | 82 |
| Week 07 - Day 3 | B2 | stymie, effigy, flout, cognizant, turbulent | a bitter pill to swallow | Cold Apples in the Orchard Crate | 96 | 19 | 70 |
| Week 07 - Day 4 | B2 | terminate, forthwith, exacerbate, revert, oust | ax to grind | Keys at the Guild Meeting | 91 | 20 | 81 |
| Week 08 - Day 1 | B2 | emaciated, surge, tranquil, sanctuary, ascend | sour grapes | Cold Winter in the Sanctuary | 91 | 17 | 65 |
| Week 08 - Day 2 | B2 | malnutrition, afflict, besiege, privation, sinister | change horses in midstream | Winter Relief Over High Passes | 91 | 15 | 76 |
| Week 08 - Day 3 | B2 | ubiquitous, remote, thwart, harbinger, malignant | cool one's heels | Waiting at the Cedar Desk | 90 | 20 | 71 |
| Week 08 - Day 4 | B2 | excruciating, respite, reverberating, fretful, succumb | a red herring | Tracks Beyond the Garden Gate | 95 | 17 | 68 |
| Week 09 - Day 1 | B2 | impresario, extortion, adverse, asset, bigot | spill the beans | Lanterns Behind the Opera Curtain | 94 | 17 | 85 |
| Week 09 - Day 2 | B2 | blatant, entourage, virulent, venom, spew | keep a stiff upper lip | Cold Air Over the Harbor Pier | 98 | 15 | 69 |
| Week 09 - Day 3 | B2 | loath, solicit, astute, advocate, ineffectual | have cold feet | Lantern Steps at Dawn | 94 | 16 | 79 |
| Week 09 - Day 4 | B2 | scrutinize, nefarious, amicable, vexatious, malady | look a gift horse in the mouth | Gears Inside the Old Pine Wagon | 93 | 15 | 80 |
| Week 10 - Day 1 | B2 | inclement, peruse, premonition, desist, recoil | pay the piper | Lanterns Through the Winter Pass | 96 | 20 | 74 |
| Week 10 - Day 2 | B2 | pertinent, mastiff, obsess, doleful, wan | call on the carpet | Muddy Prints on the Hall Rug | 90 | 17 | 88 |
| Week 10 - Day 3 | B2 | histrionics, elusive, frustrate, symptomatic, interject | show one's hand | Cards on the Cedar Bench | 90 | 14 | 62 |
| Week 10 - Day 4 | B2 | inert, salient, imminent, squeamish, engrossed | tilt at windmills | Chasing Paper Dragons | 94 | 16 | 71 |
| Week 11 - Day 1 | B2 | poignant, inundate, fruitless, garbled, sanguine | feather one's nest | Blankets Over the Orchard | 92 | 15 | 71 |
| Week 11 - Day 2 | B2 | phlegmatic, corroborate, comprehensive, zealous, coerce | fair-weather friends | Lanterns Through the Stormy Alley | 93 | 15 | 53 |
| Week 11 - Day 3 | B2 | elapse, meticulous, domicile, lax, sporadic | sow one's wild oats | Chores Around the Cider Mill | 96 | 20 | 71 |
| Week 11 - Day 4 | B2 | rash, conjecture, obviate, lurid, quip | windfall | Bells Beyond the Ridge | 91 | 21 | 65 |
| Week 12 - Day 1 | B2 | diatribe, inhibition, fortuitous, incoherent, ilk | wear one's heart on one's sleeve | Tea Beside the Press Yard | 97 | 17 | 110 |
| Week 12 - Day 2 | B2 | prestigious, placard, integral, remuneration, nominal | air one's dirty laundry in public | Painted Boards on Market Square | 96 | 15 | 83 |
| Week 12 - Day 3 | B2 | expunge, flamboyant, anathema, schism, utopia | save face | Painted Masks at the Guild Hall | 92 | 16 | 78 |
| Week 12 - Day 4 | B2 | timorous, truncated, jaunty, fractious, ostentatious | Indian summer | Warm Sunlight Past Late October | 95 | 12 | 83 |
| Week 13 - Day 1 | B2 | importune, incontrovertible, surreptitious, haven, subjugate | take the bull by the horns | Keys at the Stone Harbor | 93 | 15 | 75 |
| Week 13 - Day 2 | B2 | ultimate, eventuate, emit, subterranean, viable | the lion's share | Cold Springs Beneath the Ridge | 94 | 17 | 102 |
| Week 13 - Day 3 | B2 | premise, jeopardize, incredulous, permeate, propitious | out of the frying pan and into the fire | Lantern Oil and Quiet Caution | 98 | 18 | 95 |
| Week 13 - Day 4 | B2 | surmise, curtail, repress, cryptic, inchoate | keep the pot boiling | Soup Kettles and Coded Chalk | 94 | 18 | 87 |
| Week 14 - Day 1 | B2 | aspire, inveigh, nettle, overt, relegate | bury the hatchet | Two Boatbuilders at the River Dock | 97 | 17 | 88 |
| Week 14 - Day 2 | B2 | supine, mammoth, repulse, havoc, raze | Philadelphia lawyer | Walls Above the Muddy Valley | 91 | 20 | 85 |
| Week 14 - Day 3 | B2 | lethal, scurry, incisive, precipitate, stereotype | gild the lily | Painted Vases and Sharp Pencils | 98 | 14 | 67 |
| Week 14 - Day 4 | B2 | stentorian, singular, valor, bias, sinecure | steal one's thunder | Voices Across the Town Balcony | 95 | 19 | 82 |
| Week 15 - Day 1 | B2 | complicity, liquidation, recant, culpable, accomplice | put oneself in someone's shoes | Boots in the Orchard Snow | 94 | 16 | 80 |
| Week 15 - Day 2 | B2 | abrogate, alleged, access, invalidate, preclude | whitewash | Locked Gates on the Canal Bank | 93 | 16 | 97 |
| Week 15 - Day 3 | B2 | persevere, landmark, extrinsic, declaim, fetter | break the ice | Cold Stone and First Warm Tea | 95 | 10 | 75 |
| Week 15 - Day 4 | B2 | paragon, nomadic, asperity, epithet, controversial | the grapevine | Whispers Along the Caravan Path | 84 | 11 | 74 |
| Week 16 - Day 1 | C1 | indigenous, gregarious, habitat, cursory, interloper | beeline | Wild Cranes Along the Reed Marsh | 87 | 14 | 86 |
| Week 16 - Day 2 | C1 | prolific, bulwark, sedentary, frugal, antithesis | last straw | Stone Walls and Winter Harvest | 99 | 21 | 64 |
| Week 16 - Day 3 | C1 | altruistic, embellish, cache, coterie, cupidity | get a taste of one's own medicine | Locked Chests Behind the Tea House | 89 | 12 | 84 |
| Week 16 - Day 4 | C1 | virtuosity, temerity, amorous, progeny, saturate | have the upper hand | Strings in the Moonlight Courtyard | 92 | 20 | 78 |
| Week 17 - Day 1 | C1 | perpetrate, consummate, subterfuge, concoct, fallacious | draw in one's horns | Painted Clocks at the Brass Shop | 91 | 23 | 81 |
| Week 17 - Day 2 | C1 | manifold, assiduous, impeccable, fraught, resourceful | put the cart before the horse | Pine Sleds on the Mountain Trail | 91 | 18 | 91 |
| Week 17 - Day 3 | C1 | murky, component, hoax, labyrinth, evaluate | turn the tables | Mist Over the Old Mill Maze | 90 | 14 | 95 |
| Week 17 - Day 4 | C1 | exult, attest, gullible, deploy, enigma | a chip off the old block | Brass Gears at Grandpa's Bench | 92 | 18 | 99 |
| Week 18 - Day 1 | C1 | abortive, modify, accommodate, spontaneous, innate | under the wire | Lanterns Before the Last Bell | 94 | 18 | 65 |
| Week 18 - Day 2 | C1 | veneer, myriad, urbane, crave, irrelevant | be at large | Smooth Hats and Missing Pearls | 95 | 14 | 62 |
| Week 18 - Day 3 | C1 | deem, inherent, buff, romp, latent | go against the grain | Cedar Logs and Hidden Sparks | 96 | 15 | 93 |
| Week 18 - Day 4 | C1 | tortuous, itinerant, peregrination, conjugal, barometer | wink at | Winding Roads and Quiet Clocks | 91 | 13 | 71 |
| Week 19 - Day 1 | C1 | megalomania, profligate, strife, legion, coup | play possum | Foxes Around the Winter Barn | 88 | 11 | 67 |
| Week 19 - Day 2 | C1 | amnesty, expatriate, exonerate, fiat, mendacious | it's an ill wind that blows no good | Snowflakes Over the Old Border | 94 | 17 | 93 |
| Week 19 - Day 3 | C1 | parsimonious, pecuniary, dismantle, sumptuous, underwrite | know the ropes | Cold Hearths and Velvet Coats | 88 | 17 | 68 |
| Week 19 - Day 4 | C1 | restrictive, balk, blunt, nostalgia, rife | behind the eight ball | Narrow Doors and Old Songs | 95 | 15 | 89 |
| Week 20 - Day 1 | C1 | reviled, derogatory, indict, nebulous, pesky | left holding the bag | Empty Sacks Beside the Ferry Gate | 92 | 15 | 70 |
| Week 20 - Day 2 | C1 | redolent, repose, omnivorous, disparate, abstemious | the whole nine yards | Cedar Tea After Long Roads | 90 | 17 | 97 |
| Week 20 - Day 3 | C1 | extant, vicissitudes, edifice, sultry, trenchant | tongue in cheek | Stone Arches Through the Summer Heat | 96 | 14 | 78 |
| Week 20 - Day 4 | C1 | puissant, unabated, maudlin, levity, lugubrious | take the wind out of one's sails | Cold Bells and Cheerful Lanterns | 94 | 16 | 86 |
| Week 21 - Day 1 | C1 | scion, indoctrinate, opulence, obsequious, fulsome | piece of cake | Silver Trays and Plain Oats | 91 | 13 | 77 |
| Week 21 - Day 2 | C1 | lush, destitution, ponder, supplication, decadence | on tenter hooks | Green Moss and Winter Bread | 91 | 19 | 87 |
| Week 21 - Day 3 | C1 | penance, ascetic, desultory, disciple, metamorphosis | the fat is in the fire | Pottery Kilns and Autumn Change | 93 | 17 | 85 |
| Week 21 - Day 4 | C1 | bona fide, salvation, materialism, nurture, nirvana | like Caesar's wife | Olive Groves and Pure Gold Seals | 89 | 13 | 89 |
| Week 22 - Day 1 | C1 | juxtapose, plight, covert, cope, incompatibility | plea bargain | Two Neighbors and the Quiet Fence | 90 | 16 | 79 |
| Week 22 - Day 2 | C1 | incapacitated, fabricate, connubial, demur, appellation | in apple pie order | Neat Ledgers in the Cedar Kitchen | 84 | 13 | 65 |
| Week 22 - Day 3 | C1 | escalation, indifference, potential, cumulative, recondite | apple polishing | Silent Ink Over Steep Stairs | 87 | 14 | 70 |
| Week 22 - Day 4 | C1 | palliate, delude, prelude, chimerical, acknowledge | Draconian laws | Cold Bells and Fair Rules | 89 | 18 | 71 |
| Week 23 - Day 1 | C1 | heterogeneous, gamut, perspicacious, analogous, maladjusted | cut the mustard | Voices Across the Market Choir | 90 | 17 | 76 |
| Week 23 - Day 2 | C1 | phenomenon, mortality, decade, susceptible, neurotic | bite the bullet | Clear Lamps in the Cold Ward | 93 | 18 | 102 |
| Week 23 - Day 3 | C1 | pedagogue, enunciate, inordinate, irascible, introspective | get one's back up | Chalkboards Under the Elm Shade | 92 | 17 | 95 |
| Week 23 - Day 4 | C1 | perpetuate, mandate, compensatory, neutralize, catastrophic | bring home the bacon | River Gates and Safe Barns | 92 | 17 | 93 |
| Week 24 - Day 1 | C1 | anthropologist, bizarre, inanimate, artifact, fetish | get down off one's high horse | Clay Relics Beside the Old Shrine | 95 | 20 | 83 |
| Week 24 - Day 2 | C1 | taboo, imprudent, prohibition, imperative, taint | cream of the crop | Fresh Springs and Clear Rules | 89 | 13 | 102 |
| Week 24 - Day 3 | C1 | universal, contemptuous, superstition, absurd, abhorrent | dyed-in-the-wool | Owls, Lanterns, and Calm Sense | 90 | 12 | 75 |
| Week 24 - Day 4 | C1 | vulnerable, entreaty, tradition, originate, inviolable | blue chip | Cedar Roots and Trusted Bonds | 86 | 13 | 71 |
| Week 25 - Day 1 | C1 | awesome, eruption, puny, debris, dispersed | six of one, half a dozen of the other | Ash Clouds Above the Stone Ridge | 96 | 10 | 110 |
| Week 25 - Day 2 | C1 | obliterate, deplorable, initiate, conflagration, rue | blow hot and cold | Sparks Beside the Cedar Sawmill | 90 | 20 | 86 |
| Week 25 - Day 3 | C1 | congenial, hoard, sage, aegis, detriment | in the doldrums | Winter Hearth and Warm Counsel | 86 | 11 | 104 |
| Week 25 - Day 4 | C1 | longevity, imbibe, virile, senile, doddering | burn the midnight oil | Midnight Lamps in the Cedar Study | 90 | 13 | 74 |
| Week 26 - Day 1 | C1 | lethargic, prevalent, paramount, remiss, hostile | to split hairs | Brisk Steps Along the Mill Canal | 92 | 16 | 83 |
| Week 26 - Day 2 | C1 | rebuke, aversion, evince, vogue, superficial | strike while the iron is hot | Warm Iron at the Village Forge | 95 | 18 | 88 |
| Week 26 - Day 3 | C1 | jettison, inevitable, lucrative, tussle, intrinsic | once in a blue moon | Cold Waves and Heavy Freight | 92 | 15 | 75 |
| Week 26 - Day 4 | C1 | acute, gist, transient, terse, cogent | sleep on it | Sharp Questions in Morning Sunlight | 87 | 15 | 66 |
| Week 27 - Day 1 | C1 | pinnacle, array, obscure, ardent, culminate | at the drop of a hat | Lanterns Atop the Cedar Summit | 91 | 16 | 102 |
| Week 27 - Day 2 | C1 | constrict, bereft, falter, exultation, prodigy | loaded for bear | Cold Strings and Brave Hearts | 89 | 16 | 84 |
| Week 27 - Day 3 | C1 | vitriolic, invective, besmirch, voluminous, retrospect | bring down the house | Applause Beyond Angry Ink | 88 | 16 | 91 |
| Week 27 - Day 4 | C1 | egotist, humility, pungent, inveterate, adamant | pull one's weight | Garlic Soup and Quiet Teamwork | 92 | 17 | 74 |
| Week 28 - Day 1 | C1 | vulnerable, bedlam, cacophony, exploit, propinquity | white elephant | Quiet Market and the Brass Bell | 97 | 14 | 76 |
| Week 28 - Day 2 | C1 | disgruntled, infallible, panacea, eradicate, impede | lock, stock, and barrel | Clean Medicine and Honest Roots | 93 | 20 | 87 |
| Week 28 - Day 3 | C1 | sedate, equanimity, compatible, serenity, revere | feather in one's cap | Quiet Steps Through the Garden | 91 | 13 | 72 |
| Week 28 - Day 4 | C1 | irrational, avarice, insatiable, nadir, moribund | out on a limb | Cold Coins and High Bridges | 87 | 17 | 74 |
| Week 29 - Day 1 | C1 | lithe, burly, adherent, bliss, forlorn | spur of the moment | Grace Over the River Stones | 94 | 11 | 94 |
| Week 29 - Day 2 | C1 | exhort, apathy, fracas, inebriated, adversary | fly in the ointment | Quiet Bench After Loud Rain | 94 | 14 | 92 |
| Week 29 - Day 3 | C1 | indolent, gusto, garrulous, banal, platitude | miss the boat | Early Morning at the Ferry Pier | 92 | 16 | 85 |
| Week 29 - Day 4 | C1 | pique, dilettante, atypical, nondescript, wane | in the arms of Morpheus | Evening Lanterns and Quiet Study | 96 | 14 | 86 |
| Week 30 - Day 1 | C1 | extinct, idyllic, galvanize, encumbrance, gaudy | forty winks | Quiet Meadows Beyond Town Dust | 95 | 17 | 84 |
| Week 30 - Day 2 | C1 | condescend, candor, mortify, jocose, malign | from pillar to post | Straight Words in the Town Hall | 89 | 19 | 98 |
| Week 30 - Day 3 | C1 | omnipotent, zenith, fledgling, peremptory, precedent | think on one's feet | Sharp Thinking Under the Flood | 93 | 21 | 87 |
| Week 30 - Day 4 | C1 | wheedle, rustic, jubilant, decorum, charlatan | Achilles' heel | Smooth Talk at the Herb Stall | 89 | 12 | 61 |
| Week 31 - Day 1 | C1 | heresy, prudent, ostensible, fervid, spurious | give one the cold shoulder | Cold Air Outside the Clock Shop | 92 | 13 | 71 |
| Week 31 - Day 2 | C1 | propagate, anomaly, innocuous, surfeit, milieu | without rhyme or reason | Green Shoots Inside Calm Air | 90 | 13 | 97 |
| Week 31 - Day 3 | C1 | strident, concomitant, lassitude, deleterious, efficacy | swan song | Quiet Steps Beyond the Old Stage | 90 | 18 | 77 |
| Week 31 - Day 4 | C1 | dissent, ferment, attenuated, arbiter, incumbent | get the sack | Cold Keys Behind Closed Doors | 92 | 12 | 67 |
| Week 32 - Day 1 | C1 | profound, alleviate, prodigious, celerity, expedite | ivory tower | Cold Books and Warm Hands | 91 | 18 | 72 |
| Week 32 - Day 2 | C1 | bizarre, usurp, paltry, trivial, condone | fill someone's shoes | Old Chairs and True Honor | 92 | 18 | 64 |
| Week 32 - Day 3 | C1 | venerable, menial, succinct, ambiguous, extraneous | the writing on the wall | Clear Signs Along the Market Wall | 96 | 16 | 93 |
| Week 32 - Day 4 | C1 | archaic, rabid, emulate, facetious, salubrious | on the bandwagon | Fresh Air Along the Garden Trail | 88 | 15 | 80 |
| Week 33 - Day 1 | C2 | complacent, somber, debilitate, impetuous, occult | hit the nail on the head | Locked Chests Inside Quiet Winter Barns | 94 | 16 | 99 |
| Week 33 - Day 2 | C2 | discreet, foment, glean, quarry, slovenly | on the dot | Seven Sharp Clocks Beside Calm Hedges | 89 | 13 | 78 |
| Week 33 - Day 3 | C2 | abjure, reproach, penitent, evanescent, tantamount | take under one's wing | Fresh Wings Above the Orchard Path | 92 | 18 | 95 |
| Week 33 - Day 4 | C2 | propensity, wary, allay, deter, connoisseur | out of one's depth | Deep Currents Beside River Docks | 93 | 15 | 62 |
| Week 34 - Day 1 | C2 | site, vigil, cumbersome, interrogate, divulge | take a leaf out of someone's book | Quiet Watch Beside the Meadow Well | 90 | 15 | 92 |
| Week 34 - Day 2 | C2 | fluctuate, unmitigated, commodious, antiquated, disheveled | brass tacks | Solid Facts Inside Wide Workshop Walls | 94 | 15 | 81 |
| Week 34 - Day 3 | C2 | tenacious, façade, asinine, calumny, grimace | hook, line, and sinker | Cracked Paint Behind Smiling Masks | 90 | 14 | 72 |
| Week 34 - Day 4 | C2 | pittance, fastidious, au courant, noisome, unkempt | lily-livered | Fresh Streams Past Clean Kitchen Steps | 92 | 21 | 74 |
| Week 35 - Day 1 | C2 | parable, whimsical, lampoon, countenance, sanctimonious | pull up stakes | Kind Stories Beneath Warm Lanterns | 91 | 18 | 84 |
| Week 35 - Day 2 | C2 | equanimity, effrontery, nonentity, flabbergasted, debacle | raise Cain | Steady Poise Inside the Fallen Tent | 91 | 21 | 63 |
| Week 35 - Day 3 | C2 | vivacious, gaunt, mien, hirsute, refute | leave no stone unturned | Bright Footsteps Along Missing Stones | 90 | 15 | 81 |
| Week 35 - Day 4 | C2 | pensive, whet, stupor, wince, cliché | jump the gun | Sharp Tools Before the Start Bell | 95 | 15 | 102 |
| Week 36 - Day 1 | C2 | genre, candid, unsavory, degrade, venial | crack one up | Laughing Over Honest Ink Pages | 93 | 13 | 82 |
| Week 36 - Day 2 | C2 | epitome, dexterity, grotesque, compassion, repugnant | throw the book at someone | Steady Hands Beyond Angry Judges | 83 | 18 | 84 |
| Week 36 - Day 3 | C2 | acme, copious, vehemently, depict, naive | terra firma | Safe Ground After Roaring Waves | 91 | 11 | 83 |
| Week 36 - Day 4 | C2 | perfidious, covet, ingratiate, penury, ignominious | in seventh heaven | Warm Lights High Above Empty Tricks | 95 | 18 | 78 |
| Week 37 - Day 1 | C2 | confront, antipathy, servile, volition, sojourn | tighten one's belt | Brave Steps Through a Lean Winter Stay | 88 | 11 | 71 |
| Week 37 - Day 2 | C2 | austere, felicitous, halcyon, tenable, superfluous | off the beaten path | Quiet Calm Far Beyond Busy Roads | 92 | 19 | 83 |
| Week 37 - Day 3 | C2 | motivate, rationalize, therapy, nascent, iconoclast | a square peg in a round hole | Right Tools in Willing Hands | 94 | 15 | 89 |
| Week 37 - Day 4 | C2 | erudite, phobia, germane, vertigo, conducive | upset the apple cart | Steady Feet on High Timber Beams | 94 | 16 | 93 |
| Week 38 - Day 1 | C2 | glib, homogeneous, malleable, legerdemain, trend | by hook or by crook | Real Skill Outshines Smooth Tricks | 87 | 16 | 90 |
| Week 38 - Day 2 | C2 | stagnant, fatal, passé, procrastinate, facet | get up on the wrong side of the bed | Fresh Ripples Along Sleepy Garden Ponds | 96 | 18 | 109 |
| Week 38 - Day 3 | C2 | foist, stigmatize, capitulate, audacity, tantalize | castles in the air | Solid Stones Under Real Roofs | 91 | 17 | 108 |
| Week 38 - Day 4 | C2 | retort, reticent, tacit, chicanery, obliging | maintain the status quo | Kind Answers Behind Quiet Doors | 90 | 21 | 95 |
| Week 39 - Day 1 | C2 | saga, belated, decrepit, imperturbable, vacillate | sacred cow | New Bridge Beside Old Pride | 91 | 17 | 75 |
| Week 39 - Day 2 | C2 | staunch, opprobrium, Machiavellian, unconscionable, pandemonium | through thick and thin | True Loyalty Amid Loud Trouble | 86 | 14 | 91 |
| Week 39 - Day 3 | C2 | flay, demeanor, delineation, vindicate, heinous | take something or someone by storm | Kind Truth Wins the Crowded Square | 97 | 20 | 90 |
| Week 39 - Day 4 | C2 | turpitude, infraction, callous, redress, vituperation | in fine fettle | Clear Fairness Inside Healing Walls | 93 | 17 | 64 |
| Week 40 - Day 1 | C2 | rhetoric, clique, extol, mentor, facile | live in a fool's paradise | Real Roots Outside Smooth Promises | 92 | 15 | 73 |
| Week 40 - Day 2 | C2 | cant, umbrage, magnanimous, vilify, elucidate | the sum and substance | Kind Clarity Beyond Sharp Pride | 92 | 13 | 91 |
| Week 40 - Day 3 | C2 | vapid, unwieldy, proximity, lassitude, vitiate | on pins and needles | Fresh Breeze Along Crowded Halls | 91 | 17 | 90 |
| Week 40 - Day 4 | C2 | augment, fatuous, contort, repertoire, imperceptible | have at one's fingertips | Sharp Notes Ready on Command | 92 | 16 | 84 |
| Week 41 - Day 1 | C2 | curry, pall, succulent, satiety, intrinsic | a fine kettle of fish | Real Taste Beyond Sweet Flattery | 99 | 16 | 127 |
| Week 41 - Day 2 | C2 | potpourri, sanction, denote, allude, insidious | acid test | Pure Gold Under Real Testing | 99 | 16 | 87 |
| Week 41 - Day 3 | C2 | propriety, advent, impious, proffer, spate | a blind alley | Open Roads Beyond Wrong Turns | 93 | 16 | 112 |
| Week 41 - Day 4 | C2 | shibboleth, bogus, substantiate, nutritive, raucous | twist around one's finger | Real Nourishment Beyond Empty Slogans | 91 | 15 | 82 |
| Week 42 - Day 1 | C2 | quandary, callous, expedient, negligible, blasé | do one's heart good | Kind Choices Beyond Cold Hurry | 96 | 22 | 84 |
| Week 42 - Day 2 | C2 | ennui, comely, frenetic, artifice, diversity | worth one's weight in gold | Lively Gardens Worth Solid Gold | 96 | 19 | 95 |
| Week 42 - Day 3 | C2 | qualm, begrudge, artless, gratuity, expurgate | make the best of a bad bargain | Cheerful Care After Tough Storms | 94 | 10 | 96 |
| Week 42 - Day 4 | C2 | manifest, delve, capricious, requisite, replenish | make ends meet | Steady Supplies Through Fickle Skies | 90 | 19 | 105 |
| Week 43 - Day 1 | C2 | roster, stunted, atrophy, maim, ameliorate | loose cannon | Steady Hands Inside Safe Work Teams | 95 | 17 | 90 |
| Week 43 - Day 2 | C2 | cynic, unctuous, benevolent, subservient, iniquity | lay one's cards on the table | Plain Cards Upon Honest Tables | 90 | 13 | 90 |
| Week 43 - Day 3 | C2 | largess, criterion, repent, mollify, mercenary | a bolt from the blue | Kind Gifts Beyond Greedy Plans | 95 | 17 | 76 |
| Week 43 - Day 4 | C2 | activism, aloof, pragmatic, vestige, guise | tell tales out of school | Practical Hands Beneath Calm Truth | 99 | 15 | 88 |
| Week 44 - Day 1 | C2 | nullify, deluge, futility, carnage, pathetic | build on sand | Solid Foundations Above Shifting Sand | 95 | 19 | 88 |
| Week 44 - Day 2 | C2 | libel, defamatory, plaintiff, canard, deprecate | sixth sense | Calm Sense Beyond False Rumors | 90 | 15 | 88 |
| Week 44 - Day 3 | C2 | reputed, frail, potent, excoriate, devout | toe the mark | Steady Rules Inside Honest Walls | 93 | 14 | 79 |
| Week 44 - Day 4 | C2 | diminutive, profuse, dulcet, impromptu, malevolent | to be under a cloud | Clear Sunlight Lifting Unfair Clouds | 86 | 16 | 73 |
| Week 45 - Day 1 | C2 | wistful, raiment, brigand, corpulent, rail | flog a dead horse | Warm Hearts Beneath Simple Cloaks | 93 | 16 | 91 |
| Week 45 - Day 2 | C2 | raconteur, sullen, rift, emissary, ruminate | the die is cast | Brave Steps Across Old Bridges | 90 | 19 | 92 |
| Week 45 - Day 3 | C2 | taut, livid, martinet, yen, bagatelle | smell a rat | Sharp Eyes Behind Tight Ropes | 98 | 16 | 88 |
| Week 45 - Day 4 | C2 | callow, appalled, penchant, decapitate, divergent | coup de grâce | Steady Hands Beyond Rash Stumbles | 100 | 17 | 81 |
| Week 46 - Day 1 | C2 | ascertain, dormant, burgeoned, potentate, disseminate | straight from the shoulder | Open Truth Across Growing Fields | 88 | 14 | 76 |
| Week 46 - Day 2 | C2 | derived, prerogative, nepotism, dearth, internecine | rub someone the wrong way | Fair Paths Without Favoritism | 97 | 15 | 109 |
| Week 46 - Day 3 | C2 | tyro, sophistry, factitious, encomium, obloquy | icing on the cake | Honest Praise Above Shiny Tricks | 92 | 14 | 89 |
| Week 46 - Day 4 | C2 | hyperbole, munificent, prevarication, charisma, genocide | throw cold water | Warm Truth Guarding Living Memory | 94 | 13 | 79 |
