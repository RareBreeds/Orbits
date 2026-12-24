*Eugene* is a [Euclidean rhythm](https://en.wikipedia.org/wiki/Euclidean_rhythm) generator.
A Euclidean rhythm spreads a number of *hits* as evenly as possible over a number of *steps*, which produces many of the rhythms found in music around the world: 3 hits in 8 steps is the Cuban tresillo, and 5 in 8 the cinquillo.

![Eugene, Dark theme](images/RareBreeds_Orbits_Eugene-dark.png)

Patch a clock into **CLK**. Each clock pulse plays the next step of the rhythm, and **OUT** sends a signal on every step that's a hit.

The **LENGTH** knob sets the number of steps in the rhythm, from 1 to 32.

The **HITS** knob sets how many of those steps are hits, from none to all of them.
It's a proportion of the length, so the rhythm keeps the same density as the length changes: at 50%, a 16-step rhythm has 8 hits and a 7-step rhythm 4 (3.5, rounded up).
Its tooltip shows the number of hits being played, e.g. "5 / 16".

The **SHIFT** knob rotates the rhythm clockwise by up to 31 steps, wrapping around at the length. For example, on an 8-step rhythm, a shift of 8 is the same as 0.
Rotating it changes which part of the pattern plays first.

Rhythms always start at the first step, at 12 o'clock on the display.
A trigger on the **SYNC** input, or pressing the button below it, restarts the rhythm there, so it can be kept in time with another sequencer or a reset signal. Nothing plays on the sync itself: the next clock plays the first step.
If the length is shortened past the current step, the rhythm also restarts.

**REV** plays the rhythm backwards (anticlockwise); after a restart it starts from the last step.
**INV** swaps hits and rests: the steps that were hits are silent and the rest play.

#### Display

![Eugene's display](images/eugene-display.png)

Each step is a circle around the display: hits are large circles and rests small dots.
When inverted, hits are shown as outlines instead.
The step that has just played is circled, and the triangle shows the shift: it marks where the start of the pattern has moved to, at 12 o'clock with no shift and moving clockwise as SHIFT is turned up.
In the middle are the number of hits (top) and the length (bottom), with an arrow showing the direction of play.

#### CV

LENGTH, HITS and SHIFT each have a CV input and an attenuator knob above it.
The input takes ±5V, which is scaled by the attenuator (0% to 100%) and added to the knob:
at 100%, +5V adds the knob's whole range (31 steps of length or shift, or all of the steps as hits) and -5V takes it away.
For example, with the knob at its minimum and the attenuator at 100%, 0V to 5V sweeps the whole range.
The knobs' tooltips show the value being played, including CV.

The CV inputs next to REV and INV are gates that override their buttons while patched: 1V or above turns reverse or invert on, and 0V or below turns it off.

A trigger on the **RND** input randomizes the module, the same as Rack's *Randomize* (Ctrl/Cmd+R).

#### Outputs

**OUT** sends 10V on each hit, shaped by **Beat Mode** in the context menu:

- **Pulse** (default): a 1 ms trigger on each hit.
- **Gate**: high from each hit until the next step, with a 1 ms gap at the start of each hit so that consecutive hits retrigger.
- **Hold**: high from each hit until the next rest, staying high through consecutive hits.

**EOC** (end of cycle) sends a 1 ms trigger once per cycle of the rhythm. Its timing is set by **EOC Mode** in the context menu:

- **On Repeat** (default): when the rhythm loops round from its last step to its first. It doesn't trigger when the rhythm first starts or after a sync trigger part way through.
- **First**: on the first step of every cycle, including after a restart.
- **Last**: on the last step of every cycle.

When reversed, the first and last steps are those in the direction of play.

#### Settings

Right-click the panel for these settings, as well as the Theme and Light boost settings described in the [Orbits manual](plugin.md).

- **Beat Mode** and **EOC Mode**: see Outputs above.
- **Randomize Filter**: chooses which controls Randomize and the RND input change: the LENGTH, HITS and SHIFT knobs, their CV attenuators, and the REV and INV buttons. All are on by default.

#### Presets

Eugene comes with factory presets of rhythms from around the world and from well-known songs, such as Bossa Nova, Samba, Tresillo and Take Five. Find them under *Preset* in the context menu.

#### Videos and patches

- [Omri Cohen: 5 New Modules to experiment with in VCV Rack in January 2021](https://www.youtube.com/watch?v=LTSPj2sUYtg&t=1590s), from 26:30.
- [Omri Cohen: What do Euclidean Sequencers have to do with Polyrhythms and Polymeters?](https://www.youtube.com/watch?v=TSYzCZTIFaY&t=360s), from 6:00.
- [Your Pal Rob: Instant Rhythms](https://www.youtube.com/watch?v=hbN5FpP-Q7k), a quick tour of Eugene.
- [VCV Rack Ideas: Semi-generative patch from scratch with new Euclidean Sequencer](https://www.youtube.com/watch?v=dcKi_-m3S_0), a patch built around Eugene.
- [Synthetic Sound Exploration: Eugene swings](https://www.youtube.com/watch?v=YSuX5vXm8a4), Eugene on a swung clock driving another sequencer ([patch](https://patchstorage.com/eugene-swings/)).

For more patch ideas, see [patches using Eugene](https://patchstorage.com/platform/vcv-rack/?search_query=eugene) on PatchStorage, including the entries to VCV Patching Challenge #59, which was built around Eugene.
