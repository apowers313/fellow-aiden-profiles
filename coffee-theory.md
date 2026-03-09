# A Theory of Coffee Profile Design for the Fellow Aiden

A systematic framework for creating brew profiles that produce balanced, sweet,
chocolatey cups from any bean -- on the first try. Revised 2026-03-08 after testing
against 63 real-world profiles and tasting feedback.

## Table of Contents

1. [Core Principles](#core-principles)
2. [The Extraction Model](#the-extraction-model)
3. [Profile Parameters and Their Effects](#profile-parameters-and-their-effects)
4. [How Parameters Interact](#how-parameters-interact)
5. [Bean Properties and Their Impact](#bean-properties-and-their-impact)
6. [The Decision Framework](#the-decision-framework)
7. [Baseline Profiles](#baseline-profiles)
8. [Taste-Based Adjustment Protocol](#taste-based-adjustment-protocol)
9. [Reference Tables](#reference-tables)
10. [Patterns from Real-World Examples](#patterns-from-real-world-examples)

---

## Core Principles

### Principle 1: Extraction Is Sequential

Coffee compounds dissolve in a predictable order:

1. **Acids and salts** -- dissolve first and fastest (sour, bright, salty)
2. **Sugars and lipids** -- dissolve next (sweetness, body, chocolate)
3. **Bitter compounds and tannins** -- dissolve last (bitterness, astringency, dryness)

A balanced, chocolatey cup requires extracting well into the sugar/lipid zone (the
"sweet spot") while minimizing penetration into the bitter zone. This means targeting
**19-21% extraction yield** -- the upper-middle of the SCA's 18-22% range, where
sweetness and body are fully developed but bitterness has not yet dominated.

### Principle 2: Every Parameter Is an Extraction Lever

Each profile parameter either increases or decreases total extraction. The art is
combining them so they collectively land in the sweet spot. The levers are:

| Lever | Increases Extraction | Decreases Extraction |
|-------|---------------------|----------------------|
| Temperature | Hotter | Cooler |
| Ratio | Higher (more water) | Lower (less water) |
| Pulse count | More pulses | Fewer pulses |
| Pulse interval | Longer intervals | Shorter intervals |
| Bloom duration | Longer | Shorter |
| Bloom ratio | Higher | Lower |

### Principle 3: Bean Properties Determine Starting Position

Two beans can require very different extraction strategies:

- **Dense beans** (light roasts, high altitude origins) are hard to extract. They need
  more aggressive parameters to reach the sweet spot.
- **Porous beans** (dark roasts, low altitude origins) extract easily. They need gentler
  parameters to avoid overshooting into bitterness.

The roast level is the single best predictor of how aggressively to extract, and it is
usually printed on the bag or visually obvious.

### Principle 4: Temperature Consistency Is More Important Than Decline

The Aiden's ability to set a different temperature for each pulse is a powerful feature,
but **real-world data shows that most successful profiles use near-flat temperature
curves**, not steep declines. Analysis of 63 profiles from Fellow, professional
roasters, and experienced brewers reveals:

- **Fellow's own default profiles** use 0 C decline (completely flat)
- **Fellow Drops** (roaster-designed) average only 1.6 C total decline
- **Over half of high-trust profiles** use completely flat temperatures
- **Only the most aggressive light-roast profiles** exceed 3 C decline

A **gentle or flat temperature profile** maintains consistent extraction energy
throughout the brew. A steep decline (>3 C) risks under-extracting the later pulses,
producing thin, underdeveloped cups that lack sweetness and body.

**Guideline:** Use a 0-3 C total decline at most. Start with a flat profile and only
introduce a mild decline if the cup shows late-stage bitterness.

### Principle 5: One-Shot Design, Taste-Based Refinement

Without a refractometer, we cannot measure extraction yield directly. Instead, we:

1. Use bean properties (roast level, origin, processing) to select a baseline profile
2. Brew once
3. Use a simple taste diagnostic to identify if we are under- or over-extracted
4. Make one targeted adjustment
5. Brew again (should be dialed in within 2-3 days)

---

## The Extraction Model

### What We Are Targeting

For balanced, chocolatey cups:

- **Extraction yield**: 19-21% (by taste -- sweet, full-bodied, clean finish)
- **TDS/strength**: Moderate (not watery, not syrupy)
- **Flavor balance**: Sweetness and body dominate; acidity is present but supportive;
  bitterness is minimal and pleasant (dark chocolate, not ash)

### The Three Zones of Extraction (by taste)

**Under-extracted (below ~18%):**
- Sour or sharp acidity that dominates the cup
- Salty or mineral aftertaste
- Thin, watery body
- Lacking sweetness -- the cup feels "empty"
- Short finish that disappears quickly

**Well-extracted (18-22%, sweet spot at 19-21%):**
- Balanced acidity that adds brightness without sourness
- Pronounced sweetness (caramel, chocolate, fruit)
- Full, round body
- Clean, pleasant finish that lingers
- Distinct flavor notes from the bean's origin

**Over-extracted (above ~22%):**
- Harsh bitterness (ash, burnt rubber)
- Astringent, drying sensation (like over-steeped tea)
- Woody or papery off-flavors
- Hollow, empty character despite being strong
- Long, unpleasant aftertaste

---

## Profile Parameters and Their Effects

Each parameter controls a different aspect of the brew. Understanding what each one
does -- and how much impact it has -- is essential for building good profiles.

### Brew Type

- **profileType: 0** (hot brew) for all standard brewing
- **profileType: 1** (cold brew) is outside the scope of this theory

### Temperature (bloom and pulse temps): The Primary Lever

Temperature is the **single most impactful parameter**. It controls the rate and
completeness of extraction more than any other variable. Higher temperatures increase
the solubility of coffee compounds and the speed at which they dissolve.

**What temperature does to the cup:**
- **Higher temperature (96-99 C):** Extracts more sugars, acids, and body compounds.
  Produces a fuller, sweeter cup -- but risks bitterness if pushed too far. Light roasts
  need this energy to unlock their dense cell structure.
- **Lower temperature (89-93 C):** Slower, gentler extraction. Produces a cleaner cup
  with less body. Dark roasts benefit from this restraint because they already have
  pre-formed bitter compounds that extract easily.
- **Flat temperature across pulses:** Maintains consistent extraction energy throughout
  the brew. This is what most professional roasters use (52% of high-trust profiles use
  0 C decline). Produces reliable, well-balanced cups.
- **Gentle decline (1-2 C):** A subtle refinement that slightly reduces late-stage
  extraction. Appropriate for medium and light roasts where you want to protect against
  the last pulses pulling bitter compounds.
- **Steep decline (>3 C):** Dangerous. The later pulses contribute significantly less
  extraction, often resulting in a thin, under-developed cup. Our own testing confirmed
  this: a 6 C decline produced a "light and lacking nuance" cup.

**Bloom temperature** specifically controls the initial pre-wetting phase. It should
be hot enough to efficiently release CO2 (minimum 85 C) and generally match or slightly
exceed the first pulse temperature. Professional profiles average 95-96 C for light
roasts and 93-95 C for medium/dark.

**Temperature ranges by roast (from 63 example profiles):**

| Roast | Bloom Temp | Pulse Start Temp | Max Decline |
|-------|-----------|-----------------|-------------|
| Light | 95-99 C | 96-99 C | 0-3 C |
| Medium | 94-96 C | 94-96 C | 0-2 C |
| Dark | 89-95 C | 89-95 C | 0-2 C |

### Brew Ratio (1:14 to 1:20): Strength and Extraction

The ratio controls **strength** (concentration) most directly, and **extraction**
secondarily (more water = more solvent passing through the bed). It is the second most
impactful parameter after temperature.

**What ratio does to the cup:**

| Ratio | Strength | Extraction | Character |
|-------|----------|------------|-----------|
| 1:14-15 | High | Lower | Bold, concentrated, can mask nuance |
| 1:16 | Medium-high | Medium | Full-bodied, balanced for dark roasts |
| 1:17 | Medium | Medium-high | Balanced, good clarity, versatile |
| 1:18 | Medium-low | Higher | Clean, clear, highlights origin character |
| 1:19-20 | Low | Highest | Light, tea-like, very transparent |

Higher ratios produce a weaker-tasting but more extracted cup. Lower ratios produce a
stronger but potentially under-extracted cup. This is a common source of confusion:
a cup can taste "weak" (low strength) while actually being well-extracted, or taste
"strong" (high strength) while being under-extracted.

**For balanced/chocolatey preference:** 1:16 to 1:17 is the sweet spot. From our
examples, washed coffees average 1:16.8 and naturals average 1:16.2.

### Bloom Parameters: Preparing the Bed

The bloom pre-wets the coffee bed and releases trapped CO2 from roasting. Skipping
bloom causes uneven extraction from gas pockets repelling water. The bloom is a
**setup step** -- it has moderate impact on the final cup but significantly affects
extraction evenness.

**Bloom enabled:** Always yes for hot brew. There is no reason to skip it.

**Bloom ratio (1x to 3x coffee weight):**
- Coffee grounds absorb approximately 2x their weight in water
- **2x** is the standard -- sufficient to fully saturate the bed
- **2.5-3x** for very fresh beans (under 7 days from roast) with more CO2 to expel,
  or for light roasts that benefit from more aggressive initial saturation
- **1x** is insufficient for full saturation; avoid

From our examples: light roasts average 2.6x bloom ratio, medium roasts average 2.2x.

**Bloom duration (1-120 seconds):**
- **30 seconds** is the standard for beans 7-14 days post-roast
- **35-45 seconds** for beans under 7 days, light roasts, or high-altitude beans
- **20-25 seconds** for beans over 14 days post-roast
- Beyond 45 seconds provides diminishing returns

From our examples: light roasts average 39s bloom, medium roasts average 33s.

**Bloom temperature (50-99 C):**
- Must be hot enough to efficiently release CO2 (minimum 85 C)
- **93-99 C** is the working range (from examples)
- Most common bloom temp across all profiles: 95-96 C
- The bloom temperature should generally match or slightly exceed the first pulse temp

### Pulse Count (1-10): Extraction Evenness

Pulse count controls how many separate pours of water pass through the coffee bed.
It has a **moderate impact** on extraction -- more important for even extraction than
for total extraction amount.

**What pulse count does to the cup:**

| Pulses | Pour Size | Agitation | Brew Time | Best For |
|--------|-----------|-----------|-----------|----------|
| 1-2 | Very large | Very high | Short | Quick brews, simple profiles |
| 3-4 | Large | Moderate | Medium | Most profiles (the industry standard) |
| 5-6 | Medium | Low-moderate | Longer | Thorough, even extraction |
| 7-10 | Small | Low | Long | Maximum evenness, specialty light roasts |

More pulses keep the water level in the basket more consistent (preventing deep
immersion) and provide more uniform wetting of the coffee bed. From our examples,
**3 batch pulses is the most common count** (used by ~40% of profiles), followed by
4 pulses. Washed coffees average 3.5 pulses while naturals average 2.8.

### Pulse Interval (5-60 seconds): Drain and Brew Time

The time between pours controls how much the coffee bed drains between pulses. It has
a **smaller but meaningful impact** on extraction -- primarily through total brew time.

**What interval does to the cup:**

| Interval | Drain Level | Total Time | Effect |
|----------|-------------|------------|--------|
| 10-20s | Minimal drain | Shorter | Continuous-like, more immersion character |
| 25-35s | Partial drain | Medium | Standard pour-over character |
| 40-60s | Full drain | Longer | Maximum extraction, pulse-drain cycle |

**30 seconds is the dominant standard.** From our examples, batch intervals are almost
universally 30 seconds across all trust levels and roast types. There is very little
variation here -- it is essentially a constant.

---

## How Parameters Interact

Parameters do not work in isolation. Understanding their interactions is key to
building balanced profiles.

### Temperature x Ratio: The Core Tradeoff

Temperature and ratio are the two strongest levers and they interact directly:

- **High temp + high ratio** = very aggressive extraction. Risk of over-extraction
  (bitterness). Only appropriate for the densest light roasts.
- **High temp + low ratio** = strong, well-extracted cup. Good for medium roasts where
  you want body and sweetness.
- **Low temp + high ratio** = gentle, clean cup. Good for dark roasts to avoid
  bitterness while maintaining adequate extraction.
- **Low temp + low ratio** = under-extracted risk. The cup may be strong (high
  concentration) but lacking in sweetness and complexity.

When adjusting, move these in the same direction to change extraction, or in opposite
directions to change strength without changing extraction.

### Temperature x Pulse Count: Extraction Time

Higher pulse counts extend total brew time. Combined with temperature:

- **Hot + many pulses** = maximum extraction. For dense light roasts.
- **Cool + few pulses** = minimum extraction. For porous dark roasts.
- **Hot + few pulses** = fast, aggressive extraction. Can produce bold cups but risks
  unevenness in large batches.
- **Cool + many pulses** = gentle, thorough extraction. Good for delicate naturals.

### Bloom x Everything: The Foundation

The bloom sets up the coffee bed for the main extraction. A poorly saturated bed
(low bloom ratio, short duration) will cause channeling regardless of other settings.
Think of bloom as the foundation -- it does not directly determine flavor, but it
determines whether the other parameters can work as intended.

- **Aggressive bloom (3x, 45s, hot)** compensates for dense beans, fresh beans, or
  large batches where even saturation is harder to achieve.
- **Standard bloom (2x, 30s, moderate)** is the safe default for most situations.

### Interval x Pulse Count: Total Brew Time

These multiply together to determine total brew time:
- 3 pulses x 30s interval = ~90s of pour phases
- 6 pulses x 30s interval = ~180s of pour phases

Longer total brew times increase extraction. If you add pulses, you may want to
shorten intervals to keep total brew time similar (or accept the extra extraction).

---

## Bean Properties and Their Impact

Different beans respond differently to the same profile. Understanding why helps
predict what adjustments to make.

### Roast Level: The Primary Variable

Roast level is the strongest predictor of what profile settings to use. It determines
bean density, pre-formed flavor compounds, and extraction speed.

| Roast | Visual Cue | Oil on Surface | Typical Label |
|-------|-----------|----------------|---------------|
| Light | Light brown, no oil | None | "Light", "Blonde", "Cinnamon" |
| Medium-light | Medium brown, no oil | None | "Medium", sometimes unlabeled |
| Medium | Rich brown | Slight sheen | "Medium", "Full City" |
| Medium-dark | Dark brown | Some oil | "Medium-dark", "Vienna" |
| Dark | Very dark brown to black | Oily | "Dark", "French", "Italian" |

**Why roast level matters so much:**

Roasting transforms green coffee beans through Maillard reaction, caramelization, and
Strecker degradation. These processes:

- **Break down cell walls** -- making the bean more porous and easier to extract
- **Develop bitter compounds** -- chlorogenic acid lactones and phenylindanes increase
  with roast level
- **Caramelize sugars** -- converting sharp acids into rounded caramel/chocolate notes
- **Reduce density** -- beans expand and lose moisture

A dark roast has: more pre-formed bitter compounds (lower extraction threshold),
more porous structure (faster extraction rate), and already-developed caramel/chocolate
notes (less extraction needed for sweetness).

A light roast has: fewer bitter compounds (higher extraction threshold), denser
structure (slower extraction rate), and more locked-in sugars and acids (more extraction
needed to access them).

**From our examples, roast level correlates with:**

| Metric | Light Roast | Medium Roast | Dark Roast |
|--------|------------|-------------|------------|
| Avg ratio | 16.1 | 15.6 | 15.5 |
| Avg start temp | 94.8 C | 94.8 C | 89-93 C |
| Avg temp decline | 2.1 C | 0.2 C | 0-2 C |
| Avg bloom duration | 39s | 33s | 25-30s |
| Avg bloom ratio | 2.6x | 2.2x | 2.0x |

### Processing Method: Flavor Character

Processing determines how the coffee cherry is removed from the bean. It has a
significant impact on flavor character and therefore how aggressively to extract.

**Washed (wet process):**
- The cherry is fully removed before drying, producing clean, bright, acidic flavors
- These clean flavors benefit from thorough extraction -- you can push harder without
  muddying the cup
- From examples: avg ratio 16.8, avg start temp 96.1 C, avg decline 0.9 C, avg 3.6
  pulses
- **Adjustment: +1 C all temps, +1 pulse**

**Natural (dry process):**
- The bean dries inside the cherry, producing fruity, sweet, heavy-bodied flavors
- These complex fruit compounds can become harsh or fermented if over-extracted
- From examples: avg ratio 16.2, avg start temp 95.3 C, avg decline 1.9 C, avg 2.4
  pulses
- **Adjustment: -1 C all temps, -1 pulse**

**Honey (semi-washed):**
- Some cherry mucilage remains during drying, producing a balance of clean and fruity
- Falls between washed and natural in extraction needs
- **Adjustment: no change from baseline**

**Anaerobic / experimental fermentation:**
- These specialty processes create intense, complex flavors that can easily become
  over-extracted or harsh
- From examples: avg start temp 91.5 C (much cooler than other processes)
- **Adjustment: -2 C all temps, use gentle extraction**

### Origin Altitude: Bean Density

Altitude is a secondary density signal. Beans grown at higher elevations develop more
slowly, producing denser beans with more complex sugar structures.

**From our examples:**

| Altitude | Avg Ratio | Avg Start Temp | Avg Decline |
|----------|----------|---------------|-------------|
| High (>1500m) | 16.8 | 96.4 C | 2.2 C |
| Medium (1000-1500m) | 16.0 | 94.8 C | 0.8 C |

High-altitude beans receive noticeably hotter temperatures (+1.6 C) and slightly more
temperature variation than medium-altitude beans.

| Altitude | Density | Adjustment |
|----------|---------|------------|
| High (>1500m): Ethiopia, Kenya, Colombia, Honduras | Dense | +1 C start temp |
| Medium (1000-1500m): Guatemala, Costa Rica | Medium | No adjustment |
| Low (<1000m): Brazil, Indonesia, Hawaii | Less dense | -1 C start temp |

### Common Origins and Their Characteristics

| Origin | Typical Altitude | Typical Processing | Profile Tendency |
|--------|-----------------|-------------------|-----------------|
| Ethiopia | 1800-2400m | Washed or natural | High temp, light roast treatment |
| Colombia | 1200-2200m | Washed | Moderate-high temp, clean extraction |
| Honduras | 1200-1800m | Washed | Medium-high temp, balanced |
| Kenya | 1400-2000m | Washed | High temp, high acidity management |
| Brazil | 600-1400m | Natural or pulped natural | Lower temp, body-focused |
| Indonesia | 900-1800m | Wet-hulled | Lower temp, heavy body |
| Burundi | 1700-2100m | Washed | High temp, flat profiles common |

---

## The Decision Framework

When you have a new bag of beans, answer three questions to select your profile:

### Question 1: What is the roast level?

This is the primary variable. It determines your temperature range, pulse count, and
ratio. Select the matching baseline profile from the Baseline Profiles section.

### Question 2: What is the processing method?

If known, this fine-tunes temperature and pulse count. If unknown, skip this step and
use the roast-level defaults.

| Processing | Character | Adjustment |
|------------|-----------|------------|
| Washed | Clean, bright, acidic | +1 C all temps, +1 pulse |
| Natural | Fruity, sweet, heavy body | -1 C all temps, -1 pulse |
| Honey | Between washed and natural | No adjustment (use defaults) |
| Anaerobic | Intense, complex | -2 C all temps |

### Question 3: What is the origin altitude?

If known, this provides a secondary density signal. If unknown, rely on roast level
alone.

| Altitude | Density | Adjustment |
|----------|---------|------------|
| High (>1500m): Ethiopia, Kenya, Colombia | Dense | +1 C start temp |
| Medium (1000-1500m): Guatemala, Costa Rica | Medium | No adjustment |
| Low (<1000m): Brazil, Indonesia, Hawaii | Less dense | -1 C start temp |

---

## Baseline Profiles

These are starting-point profiles for batch brewing (9 cups). Temperature arrays use
flat or near-flat curves, validated against 63 real-world profiles from professional
roasters and Fellow's own recommendations.

### Light Roast Baseline

```json
{
    "profileType": 0,
    "title": "Light Roast Baseline",
    "ratio": 17.0,
    "bloomEnabled": true,
    "bloomRatio": 2.5,
    "bloomDuration": 35,
    "bloomTemperature": 97.0,
    "ssPulsesEnabled": false,
    "ssPulsesNumber": 1,
    "ssPulsesInterval": 30,
    "ssPulseTemperatures": [97.0],
    "batchPulsesEnabled": true,
    "batchPulsesNumber": 5,
    "batchPulsesInterval": 30,
    "batchPulseTemperatures": [97.0, 97.0, 96.5, 96.5, 96.0]
}
```

**Rationale:** Light roasts are dense and hard to extract. We use:
- Higher ratio (1:17) for more water to pass through
- High temperature (97 C) to break into the dense cell structure
- Bloom ratio 2.5 for thorough initial saturation of dense grounds
- 5 pulses for even extraction across the flat-bottom bed
- Only 1 C total decline -- consistent extraction energy throughout
- 30s intervals (industry standard)

### Medium Roast Baseline

```json
{
    "profileType": 0,
    "title": "Medium Roast Baseline",
    "ratio": 16.5,
    "bloomEnabled": true,
    "bloomRatio": 2.0,
    "bloomDuration": 30,
    "bloomTemperature": 96.0,
    "ssPulsesEnabled": false,
    "ssPulsesNumber": 1,
    "ssPulsesInterval": 30,
    "ssPulseTemperatures": [95.0],
    "batchPulsesEnabled": true,
    "batchPulsesNumber": 4,
    "batchPulsesInterval": 30,
    "batchPulseTemperatures": [96.0, 95.5, 95.5, 95.0]
}
```

**Rationale:** Medium roasts are the most forgiving. We use:
- Ratio of 1:16.5 -- slightly stronger for body and chocolate notes
- Temperature of 96 C centered on the SCA sweet spot
- 4 pulses (the most common count in professional profiles after 3)
- Only 1 C total decline -- nearly flat for consistent extraction
- 30s intervals

### Dark Roast Baseline

```json
{
    "profileType": 0,
    "title": "Dark Roast Baseline",
    "ratio": 16.0,
    "bloomEnabled": true,
    "bloomRatio": 2.0,
    "bloomDuration": 25,
    "bloomTemperature": 93.0,
    "ssPulsesEnabled": false,
    "ssPulsesNumber": 1,
    "ssPulsesInterval": 30,
    "ssPulseTemperatures": [92.0],
    "batchPulsesEnabled": true,
    "batchPulsesNumber": 3,
    "batchPulsesInterval": 30,
    "batchPulseTemperatures": [93.0, 93.0, 92.0]
}
```

**Rationale:** Dark roasts are porous and extract easily. We need restraint:
- Lower ratio (1:16) for a fuller-bodied, concentrated cup
- Lower temperatures (93-92 C) to avoid pulling bitter compounds
- Only 3 pulses -- the industry standard count, keeps brew time short
- 1 C total decline -- dark roasts need consistent but gentle extraction
- Shorter bloom (25s) since dark roasts off-gas faster
- 30s intervals (no reason to deviate from standard)

### Medium-Light and Medium-Dark Interpolation

For roasts that fall between the three baselines, interpolate:

**Medium-light:** Average the light and medium baselines.
- Ratio: 17.0, Pulses: 5, Start temp: 97.0 C, End temp: 96.0 C

**Medium-dark:** Average the medium and dark baselines.
- Ratio: 16.0, Pulses: 3-4, Start temp: 94.0 C, End temp: 93.0 C

---

## Taste-Based Adjustment Protocol

After brewing with a baseline profile, taste the coffee and diagnose using this
flowchart. **Make only one adjustment at a time** so you can isolate the effect.

### Step 1: Identify the Primary Issue

| Symptom | Diagnosis | Go To |
|---------|-----------|-------|
| Sour, sharp, thin, salty, short finish, lacking nuance | Under-extracted | Step 2A |
| Bitter, astringent, dry, harsh, lingering bad aftertaste | Over-extracted | Step 2B |
| Good balance but too weak/watery | Under-strength | Step 2C |
| Good balance but too strong/intense | Over-strength | Step 2D |
| Good strength, good balance | Done! | -- |

### Step 2A: Fix Under-Extraction

Try these adjustments in order (each one independently, not all at once):

1. **Raise all pulse temperatures by 1-2 C** -- most effective single lever. If your
   profile has a decline >2 C, flatten it first before raising temps.
2. **Add 1 more pulse** -- increases total extraction time and evenness
3. **Increase pulse interval by 10 seconds** -- more drain time = more extraction
4. **Increase ratio by 0.5** -- more water passing through the bed

### Step 2B: Fix Over-Extraction

Try these adjustments in order:

1. **Lower all pulse temperatures by 1-2 C** -- reduces total extraction energy
2. **Remove 1 pulse** -- shorter total extraction
3. **Decrease pulse interval by 5 seconds** -- less drain time = less extraction
4. **Decrease ratio by 0.5** -- less water passing through

### Step 2C: Fix Under-Strength (good flavor, too watery)

- **Decrease ratio by 0.5 to 1.0** -- more coffee relative to water
- Do NOT increase temperature (this changes extraction, not strength)

### Step 2D: Fix Over-Strength (good flavor, too intense)

- **Increase ratio by 0.5 to 1.0** -- more water relative to coffee
- Do NOT decrease temperature

### Compound Issues

Sometimes coffee is both sour AND bitter (both under- and over-extracted). This
indicates **channeling** -- water is finding fast paths through the bed, over-extracting
some grounds while under-extracting others. The fix is more even extraction:

- **Add 1-2 more pulses** (smaller, gentler pours)
- **Increase bloom ratio to 2.5 or 3** (better initial saturation)
- Consider grinding slightly coarser (outside the Aiden's control, but important)

---

## Reference Tables

### Quick Profile Selector

| Roast | Ratio | Bloom Temp | Bloom Dur | Bloom Ratio | Pulses | Start Temp | End Temp |
|-------|-------|------------|-----------|-------------|--------|------------|----------|
| Light | 17.0 | 97 C | 35s | 2.5x | 5 | 97.0 C | 96.0 C |
| Med-Light | 17.0 | 97 C | 33s | 2.5x | 5 | 97.0 C | 96.0 C |
| Medium | 16.5 | 96 C | 30s | 2.0x | 4 | 96.0 C | 95.0 C |
| Med-Dark | 16.0 | 94 C | 28s | 2.0x | 3-4 | 94.0 C | 93.0 C |
| Dark | 16.0 | 93 C | 25s | 2.0x | 3 | 93.0 C | 92.0 C |

All profiles use 30s batch intervals (the industry standard).

### Processing Method Adjustments (apply on top of roast baseline)

| Processing | Temp Adjust | Pulse Adjust | Bloom Adjust | Notes |
|------------|-------------|--------------|--------------|-------|
| Washed | +1 C all | +1 pulse | -- | Thorough extraction for clean flavors |
| Natural | -1 C all | -1 pulse | -- | Gentle extraction to preserve fruit |
| Honey | No change | No change | -- | Use roast-level defaults |
| Anaerobic | -2 C all | No change | -- | Protect delicate fermentation flavors |

### Origin Altitude Adjustments (apply on top of roast baseline)

| Altitude | Temp Adjust | Bloom Adjust | Notes |
|----------|-------------|--------------|-------|
| High (>1500m) | +1 C start | +0.5x bloom ratio | Denser beans need more energy |
| Medium (1000-1500m) | No change | No change | -- |
| Low (<1000m) | -1 C start | No change | Less dense, extract easier |

### Freshness Adjustments

| Days Since Roast | Bloom Ratio | Bloom Duration |
|------------------|-------------|----------------|
| 3-7 days | 2.5-3.0 | 40s |
| 7-14 days | 2.0-2.5 | 30s |
| 14-21 days | 2.0 | 25s |
| 21+ days | 2.0 | 20s |

### Temperature Curve Calculator

To calculate individual pulse temperatures for a gentle decline:

```
step = (start_temp - end_temp) / (num_pulses - 1)
pulse_n_temp = start_temp - (n * step)
```

Example: 4 pulses, start 96.0, end 95.0 (1 C decline):
- Step = (96.0 - 95.0) / 3 = 0.33
- Temps: 96.0, 95.5, 95.5, 95.0
- Rounded to 0.5 steps: 96.0, 95.5, 95.5, 95.0

For flat profiles, simply use the same temperature for all pulses.

### Common Constants

These values remain the same across all profiles:

| Parameter | Value | Rationale |
|-----------|-------|-----------|
| profileType | 0 | Hot brew |
| bloomEnabled | true | Always bloom |
| batchPulsesInterval | 30s | Industry standard, rarely varied |
| ssPulsesEnabled | false | We brew batch, not single-serve |

---

## Patterns from Real-World Examples

Our examples/ directory contains 63 profiles from Fellow defaults, Fellow Drops
(roaster partnerships), coffee reviewers, and community members. Here are the key
patterns discovered by analyzing them.

### Temperature Decline by Trust Level

| Trust Level | Avg Decline | Range | Notes |
|-------------|------------|-------|-------|
| High (Fellow, Drops) | 1.6 C | 0-5.5 C | 52% are completely flat |
| Medium (reviewers) | 5.0 C | 4.5-5.5 C | More aggressive, less validated |
| Low (custom/brewer) | 2.7 C | 1-6.7 C | Mixed quality |

**Takeaway:** The most trusted sources use the flattest profiles. Steep declines are
a hallmark of less-validated profiles.

### Batch Pulse Count Distribution

| Count | % of Profiles | Notes |
|-------|--------------|-------|
| 1 | 18% | Fellow defaults, simple profiles |
| 2 | 14% | Quick brews |
| 3 | 41% | **Most common** -- the industry standard |
| 4 | 14% | Balanced |
| 5-7 | 14% | Thorough extraction, specialty light roasts |

### Interval Consistency

Batch intervals are **almost universally 30 seconds**. This is the single most
consistent parameter across all profiles. There is no benefit to varying it unless
diagnosing a specific extraction problem.

### Notable Example Profiles

**Flower Child, Burundi Remera** (high trust, light roast, washed):
- Completely flat at 99 C across 5 batch pulses
- Ratio 17.0, bloom 99 C / 60s / 2.0x
- Shows that professionals trust flat, high-temp profiles for dense washed beans

**Fellow Medium Roast Default** (high trust):
- Completely flat at 96 C, 1 batch pulse
- Ratio 16.0, bloom 96 C / 30s / 2.0x
- The simplest possible profile -- proves that flat works

**Cat & Cloud, Honduras Nelin Guzman** (high trust, washed Honduras):
- Near-flat: 98 C, 96.5 C (1.5 C decline) across 2 batch pulses
- Ratio 17.0, bloom 96.5 C / 30s / 2.0x
- Very similar bean to our Joconte Estate -- good reference profile

**Sightseer, Space Cowboy** (high trust, natural):
- Completely flat at 94.5 C across 2 batch pulses
- Ratio 16.5, bloom 94.5 C / 30s / 3.0x
- Shows the lower-temp approach for natural process beans

---

## Putting It All Together: A Worked Example

**Scenario:** New bag of beans. Label says "Ethiopia Yirgacheffe, washed, light roast."

### Step 1: Select roast baseline
Light roast baseline profile (ratio 17, 97 C, 5 pulses, 1 C decline).

### Step 2: Apply processing adjustment
Washed: +1 C all temperatures, +1 pulse (5 -> 6 pulses).

### Step 3: Apply origin adjustment
Ethiopia = high altitude (>1500m): +1 C starting temperature.

### Step 4: Calculate final profile
- Ratio: 17.0
- Bloom: 99 C (97 base + 1 washed + 1 altitude), 35s, 2.5x
- Pulses: 6 (5 base + 1 washed)
- Interval: 30s
- Start temp: 99.0 C (97 base + 1 washed + 1 altitude; cap at 99)
- End temp: 98.0 C (96 base + 1 washed + 1 altitude)
- Temps: 99.0, 99.0, 98.5, 98.5, 98.0, 98.0

### Step 5: Brew and taste
If sour/thin: already at max temp, so add another pulse or increase interval to 35s.
If bitter/dry: lower all temps by 1-2 C.

---

## Limitations and Future Work

- **Grind size** is a major extraction variable that the Aiden does not control. This
  theory assumes a medium-coarse grind appropriate for batch drip. Adjusting grind is
  often more effective than adjusting profile parameters, but requires a separate
  grinder with repeatable settings.

- **Water chemistry** (mineral content, pH) significantly affects extraction. This
  theory assumes standard filtered water. If using highly mineralized or very soft
  water, extraction behavior will differ.

- **Elevation** (our brewer is at 270 ft) affects boiling point negligibly at this
  altitude. No compensation is needed.

- **Dose** (grams of coffee) is determined by the ratio and the number of cups. The
  Aiden handles this automatically based on the water volume and ratio setting.

- **This theory is taste-optimized, not measurement-optimized.** Without a
  refractometer, we rely on sensory evaluation. The adjustment protocol compensates
  for this by providing clear taste-to-diagnosis mappings.

- **Individual pulse temperatures must be rounded to 0.5 C steps** per the Aiden API
  constraints. The temperature curve calculator should round to the nearest 0.5.

- **Future refinement:** As we brew more beans and record outcomes, we can build a
  database of bean-to-profile mappings that improves our first-try accuracy over time.

---

## Revision History

- **2026-03-08 v2:** Major revision. Temperature decline recommendations reduced from
  4-7 C to 0-3 C based on analysis of 63 example profiles showing that high-trust
  professional profiles average only 1.6 C decline (52% completely flat). Confirmed by
  tasting: our original Joconte profile with 6 C decline produced a "light and lacking
  nuance" cup (under-extracted). Added parameter interaction section, bean property
  patterns from examples, and real-world example analysis.

- **2026-03-08 v1:** Initial theory based on research of extraction science and SCA
  standards. Recommended 4-7 C declining temperature profiles.
