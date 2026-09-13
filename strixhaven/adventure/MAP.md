# The Complete Map

**⚠ This file spoils every branch and every ending.** Play first; map later.

Scene nodes are files in each campaign folder. `✦` marks where a mark is gained;
`[MARK]` on an edge means that choice requires the mark. Endings are diamonds.

## Campaign 1 — The Grave of Titans (47 scenes, 9 endings)

```mermaid
flowchart TD
    S01[01 Letters Home] --> S02[02 The Oracle on the Hill ✦ Jadzi's Regard]
    S01 --> S03[03 The Gift Shops]
    S01 --> S04[04 Ink and Friendship]
    S02 --> S05[05 Toadstool Copse]
    S03 --> S05
    S04 --> S05
    S05 -->|follow the glow| S06[06 The Mapmakers]
    S05 -->|survey with the class| S07[07 By the Book]
    S05 -->|ruins, alone| S08[08 Hollow Ground ✦ Unready]
    S06 --> S09[09 Not Worth Studying]
    S07 -->|accept service| S10[10 The Clever Cricket]
    S07 -->|slip away| S08
    S09 -->|press Fel| S11[11 Thorns ✦ Frayed]
    S09 -->|swallow it| S12[12 What Do You Hear?]
    S09 -->|write to Kirol ✦ Steadied| S12
    S10 -->|answer the recall| S12
    S10 -->|stay in Ribtruss| E1{{The Clever Cricket}}
    S11 --> S12
    S12 --> S13[13 Graze or Reap]
    S13 -->|the knife| S14[14 The Reaping ✦ Hunted]
    S13 -->|the retort| S15[15 Ink, Not Blood ✦ Composed]
    S13 -->|walk away| S16[16 The Long Way Round ✦ Guided]
    S14 --> S17[17 The Chamber of Hands]
    S15 --> S17
    S16 --> S17
    S08 --> S17
    S17 -->|sketch it| S18[18 Caught at the Rim]
    S17 -->|hide and memorize ✦ the Chant| S19[19 The Weave Remembered]
    S17 -->|step forward ✦ the Vision| S20[20 The Offered Hand]
    S18 -->|tell Fel ✦ Fel's Regard| S21[21 Fel's Regard]
    S18 -->|withhold| S22[22 What Would You Tell Yourself?]
    S19 --> S22
    S20 --> S22
    S21 --> S23[23 The Serpent Rings]
    S22 --> S23
    S23 -->|ask her ✦ the Question| S24[24 The Question]
    S23 -->|snoop ✦ the Secret| S25[25 The Scrying Bowl]
    S23 -->|say nothing| S26[26 Tea at Dawn]
    S24 --> S26
    S25 -->|promise silence ✦ the Promise| S26
    S25 -->|tell the others ✦ the Rift| S26
    S26 -->|step out ✦ Spoken| S27[27 The Oracle Listens]
    S26 -->|stay hidden| S28[28 Nightfall]
    S27 --> S29[29 Code Oona]
    S28 --> S29
    S29 --> S30[30 Green Smoke]
    S30 --> S31[31 The Shattered]
    S31 -->|vouch for Ajani| S32[32 Asunder]
    S31 -->|side with Chandra ✦ Kindled| S33[33 The Candle Hears]
    S32 --> S34[34 Beneath the Ribs]
    S33 --> S34
    S34 -->|scout with Kirol| S35[35 Lulu and Kiki ✦? the Tether]
    S34 -->|stay with Tam| S36[36 The Face in the Water ✦? the Confession]
    S34 -->|go alone| S37[37 Alone in the Dark]
    S35 --> S38[38 The Glowing Road]
    S36 --> S38
    S37 -->|call for the others| S39[39 The Daemogoth]
    S37 -->|face it alone| E2{{Rootbound}}
    S38 --> S39
    S39 -->|hold on| S40[40 The Green Tide]
    S39 -->|take the bargain ✦ the Bargain| S41[41 The Price, Named Later]
    S39 -->|tell them to let go ✦ Held| S42[42 Not Without You]
    S40 --> S43[43 Fel's Promise]
    S41 --> S43
    S42 --> S43
    S43 --> S44[44 The Skull of the World]
    S44 --> S45[45 The Moment]
    S44 -->|"[Kindled] help her end it"| E3{{Ashes of the Future}}
    S45 -->|"[Question/Secret/Confession] intercept Tam"| S46[46 What You Were Made For]
    S45 -->|"[Kindled] the signal"| E4{{The Candle Held}}
    S45 -->|"[Bargain] spend it"| E5{{The Debt Garden}}
    S45 -->|stay at Jadzi's side| S47[47 The Push]
    S46 -->|"[the Chant] weave together"| E6{{A New Constant}}
    S46 -->|hold her| E7{{Indivisible}}
    S47 -->|jump after them| E8{{The Stowaway}}
    S47 -->|turn to the archaic| E9{{Together as One}}
```

**Endings:** The Clever Cricket · Rootbound · Ashes of the Future · The Candle
Held · The Debt Garden · A New Constant · Indivisible · The Stowaway · Together
as One

## Campaign 2 — Off the Record (16 scenes, 6 endings)

```mermaid
flowchart TD
    J01[01 Puff Piece] -->|cast the inquiry ✦ Bold| J02[02 The Spell-Burst]
    J01 -->|play it straight| J03[03 The Measured Interview]
    J01 -->|the archives first ✦ the Morgue File| J04[04 The Morgue File]
    J02 --> J05[05 A Special Project]
    J03 --> J05
    J04 --> J05
    J05 -->|accept, Esmun beside you| J06[06 Codie and the Void]
    J05 -->|accept, keep a second ledger ✦ Double Ledger| J06
    J05 -->|accept, send Esmun home ✦ Alone| J06
    J05 -->|decline| J07[07 Spiked]
    J06 -->|lend your power| J08[08 The Unredaction]
    J06 -->|ask who redacted it ✦ the Founder's Seal| J09[09 The Founder's Seal]
    J07 -->|let it go| F1{{The Story That Wasn't}}
    J07 -->|take it to Goldmane| J13[13 The Owl and the Axe]
    J08 --> J10[10 The Passcode]
    J09 --> J10
    J10 -->|go with her| J11[11 The Bone Maze]
    J10 -->|stay and warn Goldmane| J13
    J11 --> J12[12 The Vaults of Turrau]
    J12 -->|find her the tome| J14[14 Left for Dead]
    J12 -->|"[Morgue File or Double Ledger] the decoy"| J15[15 The Decoy]
    J12 -->|confront her| J16[16 The Mask Slips]
    J13 --> F2{{Star Witness}}
    J14 -->|"[Alone]"| F3{{Buried Ledes}}
    J14 -->|Esmun at your side| F4{{The Long Way Home}}
    J15 --> F5{{Front Page}}
    J16 -->|take her hand| F6{{The New Record}}
    J16 -->|refuse| J14
```

**Endings:** The Story That Wasn't · Star Witness · Buried Ledes · The Long Way
Home · Front Page · The New Record

## Campaign 3 — Down to the Lake, Alone (15 scenes, 4 endings)

```mermaid
flowchart TD
    B01[01 The Grey Bird] -->|watch the necropsy| B02[02 What the Body Says]
    B01 -->|walk ahead| B03[03 The Path Ahead]
    B01 -->|steady the wing ✦ Steady Hands| B04[04 Steady Hands]
    B02 --> B05[05 The First Knock]
    B03 --> B05
    B04 --> B05
    B05 -->|stay by the fire| B06[06 Night Watch]
    B05 -->|stand at Lorenin's shoulder ✦ Shoulder| B06
    B05 -->|speak out of turn ✦ Out of Turn| B07[07 The Mask Slips]
    B06 --> B08[08 Lakeside Morning]
    B07 --> B08
    B08 -->|open up ✦ the Ring Count| B09[09 The Second Knock]
    B08 -->|deflect| B09
    B09 -->|press Morphia ✦ What She Whispered| B10[10 The Third Knock]
    B09 -->|let it lie| B10
    B10 -->|take her hand| B11[11 Knee-Deep]
    B10 -->|refuse the door| B12[12 The Flood at the Door]
    B10 -->|"[Out of Turn or Ring Count] ask the question"| B14[14 What the Water Grieves]
    B11 -->|the green ray| B15[15 The Morning After]
    B11 -->|freeze| L1{{Down to the Lake}}
    B12 --> B13[13 The House Fight]
    B13 -->|the green ray| B15
    B13 -->|falter| L1
    B14 --> L2{{What the Water Grieves}}
    B15 -->|return the skull| L3{{The Skull Returned}}
    B15 -->|declare Witherbloom| L4{{Comfortable in Death's House}}
```

**Endings:** Down to the Lake · What the Water Grieves · The Skull Returned ·
Comfortable in Death's House
