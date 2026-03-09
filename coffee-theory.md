# A Theory of Coffee Profile Design for the Fellow Aiden

A systematic framework for creating brew profiles that produce balanced, sweet,
chocolatey cups from any bean -- on the first try.

## Table of Contents

1. [Core Principles](#core-principles)
2. [The Extraction Model](#the-extraction-model)
3. [Profile Parameters and Their Effects](#profile-parameters-and-their-effects)
4. [The Decision Framework](#the-decision-framework)
5. [Baseline Profiles](#baseline-profiles)
6. [Taste-Based Adjustment Protocol](#taste-based-adjustment-protocol)
7. [Reference Tables](#reference-tables)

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

### Principle 4: Temperature Profiling Is the Secret Weapon

The Aiden's ability to set a different temperature for each pulse is its most powerful
feature. A **declining temperature profile** -- starting hot and finishing cool --
mirrors the sequential extraction model:

- Hot early pulses aggressively extract acids and sugars
- Cooler later pulses gently finish extraction without pulling bitter compounds

This produces cups that are sweeter and more balanced than flat-temperature brews,
because the brewer is effectively "turning down the heat" right as extraction
approaches the bitter zone.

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

### Brew Type

- **profileType: 0** (hot brew) for all standard brewing
- **profileType: 1** (cold brew) is outside the scope of this theory

### Brew Ratio (1:14 to 1:20)

The ratio controls **strength** (concentration) most directly, and **extraction**
secondarily (more water = more solvent passing through the bed).

| Ratio | Strength | Extraction | Character |
|-------|----------|------------|-----------|
| 1:14-15 | High | Lower | Bold, concentrated, can mask nuance |
| 1:16 | Medium-high | Medium | Full-bodied, balanced for dark roasts |
| 1:17 | Medium | Medium-high | Balanced, good clarity, versatile |
| 1:18 | Medium-low | Higher | Clean, clear, highlights origin character |
| 1:19-20 | Low | Highest | Light, tea-like, very transparent |

**For balanced/chocolatey preference:** 1:16 to 1:17 is the sweet spot. This provides
enough body and sweetness without becoming thin or overly bright.

### Bloom Parameters

The bloom pre-wets the coffee bed and releases trapped CO2 from roasting. Skipping
bloom causes uneven extraction from gas pockets repelling water.

**Bloom enabled:** Always yes for hot brew. There is no reason to skip it.

**Bloom ratio (1x to 3x coffee weight):**
- Coffee grounds absorb approximately 2x their weight in water
- **2x** is the standard -- sufficient to fully saturate the bed
- **2.5-3x** for very fresh beans (under 7 days from roast) with more CO2 to expel
- **1x** is insufficient for full saturation; avoid

**Bloom duration (1-120 seconds):**
- **30 seconds** is the standard for beans 7-14 days post-roast
- **45 seconds** for beans under 7 days post-roast (more CO2 to release)
- **20-25 seconds** for beans over 14 days post-roast
- Beyond 45 seconds provides diminishing returns

**Bloom temperature (50-99 C):**
- Must be hot enough to efficiently release CO2 (minimum 85 C)
- **92-96 C** is the working range
- Hotter bloom (95-96 C) for light roasts -- jump-starts extraction of dense beans
- Cooler bloom (92-93 C) for dark roasts -- avoids pulling bitter compounds early
- The bloom temperature should generally match or slightly exceed the first pulse
  temperature

### Pulse Parameters (Batch Mode)

Since we brew 9 cups daily, we use the **batch** configuration (flat-bottom basket).
The flat-bottom geometry distributes water more evenly across a wider bed, which is
important for even extraction at larger volumes.

**Number of pulses (1-10):**

Each pulse delivers a portion of the total brew water. More pulses means each pour is
smaller and gentler.

| Pulses | Pour Size | Agitation | Brew Time | Best For |
|--------|-----------|-----------|-----------|----------|
| 2-3 | Large | High | Shorter | Dark roasts (quick, gentle extraction) |
| 4-5 | Medium | Moderate | Medium | Medium roasts (balanced) |
| 5-7 | Small | Low-moderate | Longer | Light roasts (thorough, even extraction) |

More pulses keep the water level in the basket more consistent (preventing deep
immersion that can cause over-extraction) and provide more uniform wetting of the
coffee bed.

**Pulse interval (5-60 seconds):**

The time between pours controls how much the coffee bed drains between pulses. This
affects total brew time and the agitation cycle.

| Interval | Drain Level | Total Time | Effect |
|----------|-------------|------------|--------|
| 10-20s | Minimal drain | Shorter | Continuous-like, more immersion character |
| 25-35s | Partial drain | Medium | Standard pour-over character |
| 40-60s | Full drain | Longer | Maximum extraction, pulse-drain cycle |

**For balanced cups:** 25-35 second intervals provide the pour-over clarity we want
without the risk of over-extraction from extended brew times.

**Pulse temperatures (50-99 C each):**

This is where the Aiden's temperature profiling capability comes in. Each pulse can be
set independently, enabling declining temperature profiles.

**Temperature guidelines by roast:**

| Roast | Starting Temp | Ending Temp | Decline |
|-------|--------------|-------------|---------|
| Light | 96-99 C | 90-93 C | 5-7 C drop |
| Medium | 94-96 C | 90-92 C | 4-5 C drop |
| Dark | 90-93 C | 86-89 C | 4-5 C drop |

The decline should be roughly linear across pulses. For example, with 5 pulses and a
light roast: 98, 96, 94, 92, 90.

---

## The Decision Framework

When you have a new bag of beans, answer three questions to select your profile:

### Question 1: What is the roast level?

This is the primary variable. It determines your temperature range, pulse count, and
ratio.

| Roast | Visual Cue | Oil on Surface | Typical Label |
|-------|-----------|----------------|---------------|
| Light | Light brown, no oil | None | "Light", "Blonde", "Cinnamon" |
| Medium-light | Medium brown, no oil | None | "Medium", sometimes unlabeled |
| Medium | Rich brown | Slight sheen | "Medium", "Full City" |
| Medium-dark | Dark brown | Some oil | "Medium-dark", "Vienna" |
| Dark | Very dark brown to black | Oily | "Dark", "French", "Italian" |

### Question 2: What is the processing method?

If known, this fine-tunes agitation and temperature. If unknown, skip this step and
use the roast-level defaults.

| Processing | Character | Adjustment |
|------------|-----------|------------|
| Washed | Clean, bright, acidic | Slightly higher temp (+1 C), more pulses (+1) |
| Natural | Fruity, sweet, heavy body | Slightly lower temp (-1 C), fewer pulses (-1) |
| Honey | Between washed and natural | No adjustment (use defaults) |

**Rationale:** Washed coffees have cleaner flavors that benefit from thorough
extraction. Natural coffees have complex fruit compounds that can become harsh or
fermented if over-extracted.

### Question 3: What is the origin altitude?

If known, this provides a secondary density signal. If unknown, rely on roast level
alone.

| Altitude | Density | Adjustment |
|----------|---------|------------|
| High (>1500m): Ethiopia, Kenya, Colombia | Dense | +1 C starting temp |
| Medium (1000-1500m): Guatemala, Costa Rica | Medium | No adjustment |
| Low (<1000m): Brazil, Indonesia, Hawaii | Less dense | -1 C starting temp |

---

## Baseline Profiles

These are starting-point profiles for batch brewing (9 cups). The temperature arrays
use a declining profile to maximize sweetness and minimize bitterness.

### Light Roast Baseline

```python
{
    "profileType": 0,
    "title": "Light Roast Baseline",
    "ratio": 17.0,
    "bloomEnabled": True,
    "bloomRatio": 2.0,
    "bloomDuration": 30,
    "bloomTemperature": 97.0,
    "ssPulsesEnabled": False,
    "ssPulsesNumber": 1,
    "ssPulsesInterval": 30,
    "ssPulseTemperatures": [96.0],
    "batchPulsesEnabled": True,
    "batchPulsesNumber": 6,
    "batchPulsesInterval": 30,
    "batchPulseTemperatures": [98.0, 96.5, 95.0, 93.5, 92.0, 90.5],
}
```

**Rationale:** Light roasts are dense and hard to extract. We use:
- Higher ratio (1:17) for more water to pass through
- High starting temperature (98 C) to break into the dense cell structure
- 6 pulses for thorough, even extraction across the large flat-bottom bed
- 7.5 C total decline to avoid bitterness in later extraction stages
- 30s intervals for standard pour-over clarity

### Medium Roast Baseline

```python
{
    "profileType": 0,
    "title": "Medium Roast Baseline",
    "ratio": 16.5,
    "bloomEnabled": True,
    "bloomRatio": 2.0,
    "bloomDuration": 30,
    "bloomTemperature": 95.0,
    "ssPulsesEnabled": False,
    "ssPulsesNumber": 1,
    "ssPulsesInterval": 30,
    "ssPulseTemperatures": [94.0],
    "batchPulsesEnabled": True,
    "batchPulsesNumber": 5,
    "batchPulsesInterval": 30,
    "batchPulseTemperatures": [95.5, 94.0, 92.5, 91.5, 90.5],
}
```

**Rationale:** Medium roasts are the most forgiving. We use:
- Ratio of 1:16.5 -- slightly stronger for body and chocolate notes
- Standard temperature range (95.5 to 90.5 C) centered on the SCA sweet spot
- 5 pulses for moderate extraction thoroughness
- 5 C total decline
- 30s intervals

### Dark Roast Baseline

```python
{
    "profileType": 0,
    "title": "Dark Roast Baseline",
    "ratio": 16.0,
    "bloomEnabled": True,
    "bloomRatio": 2.0,
    "bloomDuration": 25,
    "bloomTemperature": 92.0,
    "ssPulsesEnabled": False,
    "ssPulsesNumber": 1,
    "ssPulsesInterval": 30,
    "ssPulseTemperatures": [91.0],
    "batchPulsesEnabled": True,
    "batchPulsesNumber": 4,
    "batchPulsesInterval": 25,
    "batchPulseTemperatures": [92.0, 90.5, 89.0, 87.5],
}
```

**Rationale:** Dark roasts are porous and extract easily. We need restraint:
- Lower ratio (1:16) for a fuller-bodied, concentrated cup
- Lower temperatures throughout (92 to 87.5 C) to avoid pulling bitter compounds
- Only 4 pulses -- fewer pour cycles means less total extraction
- Shorter bloom (25s) since dark roasts off-gas faster
- Shorter intervals (25s) to reduce total brew time

### Medium-Light and Medium-Dark Interpolation

For roasts that fall between the three baselines, interpolate:

**Medium-light:** Average the light and medium baselines.
- Ratio: 17.0, Pulses: 5-6, Start temp: 96.5 C, End temp: 90.5 C

**Medium-dark:** Average the medium and dark baselines.
- Ratio: 16.0, Pulses: 4-5, Start temp: 94.0 C, End temp: 89.0 C

---

## Taste-Based Adjustment Protocol

After brewing with a baseline profile, taste the coffee and diagnose using this
flowchart. **Make only one adjustment at a time** so you can isolate the effect.

### Step 1: Identify the Primary Issue

| Symptom | Diagnosis | Go To |
|---------|-----------|-------|
| Sour, sharp, thin, salty, short finish | Under-extracted | Step 2A |
| Bitter, astringent, dry, harsh, lingering bad aftertaste | Over-extracted | Step 2B |
| Good balance but too weak/watery | Under-strength | Step 2C |
| Good balance but too strong/intense | Over-strength | Step 2D |
| Good strength, good balance | Done! | -- |

### Step 2A: Fix Under-Extraction

Try these adjustments in order (each one independently, not all at once):

1. **Increase starting temperature by 2 C** -- most effective single lever
2. **Add 1 more pulse** -- increases total extraction time and evenness
3. **Increase pulse interval by 10 seconds** -- more drain time = more extraction
4. **Increase ratio by 0.5** -- more water passing through the bed

### Step 2B: Fix Over-Extraction

Try these adjustments in order:

1. **Decrease ending temperature by 2 C** -- reduces late-stage bitter extraction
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

| Roast | Ratio | Bloom Temp | Bloom Duration | Pulses | Interval | Start Temp | End Temp |
|-------|-------|------------|----------------|--------|----------|------------|----------|
| Light | 17.0 | 97 C | 30s | 6 | 30s | 98.0 C | 90.5 C |
| Med-Light | 17.0 | 96 C | 30s | 5-6 | 30s | 96.5 C | 90.5 C |
| Medium | 16.5 | 95 C | 30s | 5 | 30s | 95.5 C | 90.5 C |
| Med-Dark | 16.0 | 93 C | 28s | 4-5 | 28s | 94.0 C | 89.0 C |
| Dark | 16.0 | 92 C | 25s | 4 | 25s | 92.0 C | 87.5 C |

### Processing Method Adjustments (apply on top of roast baseline)

| Processing | Temp Adjust | Pulse Adjust | Notes |
|------------|-------------|--------------|-------|
| Washed | +1 C all | +1 pulse | Thorough extraction for clean flavors |
| Natural | -1 C all | -1 pulse | Gentle extraction to preserve fruit, avoid ferment |
| Honey | No change | No change | Use roast-level defaults |

### Origin Altitude Adjustments (apply on top of roast baseline)

| Altitude | Temp Adjust | Notes |
|----------|-------------|-------|
| High (>1500m) | +1 C start | Denser beans need more energy |
| Medium (1000-1500m) | No change | -- |
| Low (<1000m) | -1 C start | Less dense, extract easier |

### Freshness Adjustments

| Days Since Roast | Bloom Ratio | Bloom Duration |
|------------------|-------------|----------------|
| 3-7 days | 2.5 | 40s |
| 7-14 days | 2.0 | 30s |
| 14-21 days | 2.0 | 25s |
| 21+ days | 2.0 | 20s |

### Temperature Decline Calculator

To calculate individual pulse temperatures for a declining profile:

```
step = (start_temp - end_temp) / (num_pulses - 1)
pulse_n_temp = start_temp - (n * step)
```

Example: 5 pulses, start 95.5, end 90.5:
- Step = (95.5 - 90.5) / 4 = 1.25
- Temps: 95.5, 94.25, 93.0, 91.75, 90.5
- Rounded to 0.5 steps: 95.5, 94.0, 93.0, 91.5, 90.5

### Common Constants

These values remain the same across all profiles:

| Parameter | Value | Rationale |
|-----------|-------|-----------|
| profileType | 0 | Hot brew |
| bloomEnabled | True | Always bloom |
| bloomRatio | 2.0 | Standard saturation (adjust for freshness) |
| ssPulsesEnabled | False | We brew batch, not single-serve |

---

## Theoretical Foundations

### Why Declining Temperature Works for Balanced Cups

The sequential extraction model predicts that a declining temperature profile will
produce a sweeter, more balanced cup than a flat temperature. Here is why:

1. **Early high temperature** extracts acids and sugars aggressively. These are the
   compounds we want -- brightness, sweetness, body, chocolate. Dense light-roast beans
   especially need this thermal energy to unlock their sugars.

2. **Late low temperature** slows extraction right as the brew approaches the bitter
   zone. The remaining solubles in the coffee bed at this stage are predominantly
   bitter compounds and tannins. By reducing temperature, we extract less of them.

3. **The net effect** is a cup that has fully developed sweetness and body (from
   aggressive early extraction) with minimal bitterness (from restrained late
   extraction). This is exactly the balanced/chocolatey profile we are targeting.

A flat-temperature brew at the same average temperature would extract less sugar early
(temperature too low) and more bitterness late (temperature too high), resulting in a
less balanced cup.

### Why Roast Level Is the Primary Variable

Roasting transforms green coffee beans through a series of chemical reactions
(Maillard reaction, caramelization, Strecker degradation) that:

- **Break down cell walls** -- making the bean more porous and easier to extract
- **Develop bitter compounds** -- chlorogenic acid lactones and phenylindanes increase
  with roast level
- **Caramelize sugars** -- converting sharp acids into rounded caramel/chocolate notes
- **Reduce density** -- beans expand and lose moisture

This means a dark roast has: more pre-formed bitter compounds (lower extraction
threshold before bitterness), more porous structure (faster extraction rate), and
already-developed caramel/chocolate notes (less extraction needed for sweetness).

Conversely, a light roast has: fewer bitter compounds (higher extraction threshold),
denser structure (slower extraction rate), and more locked-in sugars and acids (more
extraction needed to access them).

This is why roast level predicts extraction needs better than any other single
variable.

### Why Batch Pulse Count Matters for 9-Cup Brews

With a large batch in the flat-bottom basket, the coffee bed is wide and deep. A
single large pour creates:

- Deep water pooling above the bed (immersion-like, less clarity)
- Uneven flow through the wide bed (channeling risk)
- High agitation that can dislodge fines and clog the filter

Multiple smaller pulses keep the water level shallow and consistent, promote even
flow across the full width of the bed, and provide controlled agitation that refreshes
extraction without disrupting the bed structure. For 9-cup brews, 4-6 pulses is the
optimal range depending on roast level.

---

## Putting It All Together: A Worked Example

**Scenario:** New bag of beans. Label says "Ethiopia Yirgacheffe, washed, light roast."

### Step 1: Select roast baseline
Light roast baseline profile.

### Step 2: Apply processing adjustment
Washed: +1 C all temperatures, +1 pulse (6 -> 7 pulses).

### Step 3: Apply origin adjustment
Ethiopia = high altitude: +1 C starting temperature.

### Step 4: Calculate final profile
- Ratio: 17.0
- Bloom: 99 C (97 base + 1 washed + 1 altitude), 30s, 2.0x
- Pulses: 7 (6 base + 1 washed)
- Interval: 30s
- Start temp: 99.0 C (98 base + 1 altitude; washed +1 already applied to all)
  - Note: 99 C is the Aiden's max. If adjustments push above 99, cap at 99.
- End temp: 92.5 C (90.5 base + 1 washed + 1 altitude)
- Decline: 99.0, 97.5, 96.0, 95.0, 93.5, 93.0, 92.5

### Step 5: Brew and taste
If sour/thin: increase start temp (already at max), so add another pulse or increase
interval to 35s.
If bitter/dry: decrease end temp by 2 C (to 90.5 C).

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
  constraints. The temperature decline calculator should round to the nearest 0.5.

- **Future refinement:** As we brew more beans and record outcomes, we can build a
  database of bean-to-profile mappings that improves our first-try accuracy over time.
