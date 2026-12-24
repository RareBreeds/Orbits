*Polygene* is a polyphonic rhythm generator: it plays up to 16 rhythms at once, one per channel of a polyphonic cable.
Like [Eugene](RareBreeds_Orbits_Eugene.md), each rhythm spreads a number of *hits* over a number of *steps* as a [Euclidean rhythm](https://en.wikipedia.org/wiki/Euclidean_rhythm), and the **VARIATION** knob gives other, less even ways to spread them.

![Polygene, Dark theme](images/RareBreeds_Orbits_Polygene-dark.png)

Patch a clock into **CLK**. Each channel of the clock plays its own rhythm: a clock pulse on a channel plays that rhythm's next step, and **OUT** and **EOC** have one channel per clock channel.
A mono clock plays only channel 1. To play more rhythms, give the clock as many channels as you need, for example by patching it into several inputs of *VCV Merge*, or with a polyphonic clock module.

#### Editing a channel

The **channel knob** at the bottom left of the display chooses which channel the knobs and buttons edit, from 1 to 16; its number is shown next to it.
Turning it moves the knobs to that channel's settings. Each channel keeps its own settings, whether or not it's clocked.

The **LENGTH** knob sets the number of steps in the rhythm, from 1 to 32.

The **HITS** knob sets how many of those steps are hits, as a proportion of the length: at 50%, a 16-step rhythm has 8 hits and a 7-step rhythm 4 (3.5, rounded up).
Its tooltip shows the number of hits being played, e.g. "5 / 16".

The **SHIFT** knob rotates the rhythm clockwise by up to 31 steps, wrapping around at the length. For example, on an 8-step rhythm, a shift of 8 is the same as 0.
Rotating it changes which part of the pattern plays first.

The **VARIATION** knob chooses between the different ways of spreading the hits over the steps.
Fully anticlockwise is variation 1, the even Euclidean rhythm.
Each variation after that moves a single hit by one step, so neighbouring variations sound alike.
No variation is a rotation of another.
The number of variations, up to 32, depends on the length and hits, and the tooltip shows which is playing, e.g. "4 / 12".

**REV** plays the channel's rhythm backwards (anticlockwise); after a restart it starts from the last step.
**INV** swaps its hits and rests.

Every rhythm starts at the first step, at 12 o'clock. A trigger on a channel of the **SYNC** input restarts that channel's rhythm there, and the button below the input restarts every channel. Nothing plays on the sync itself: the next clock plays the first step.
If a channel's length is shortened past its current step, it also restarts.

The **RND** button randomizes the channel being edited. Hold it to keep randomizing: after half a second it repeats 20 times a second. It can be undone.
Rack's *Randomize* (Ctrl/Cmd+R) randomizes every channel.

#### Display

Each channel is a ring of the display, channel 1 on the outside and channel 16 nearest the middle.
Each hit is a dash, and a dot shows where the channel is in its rhythm.
The channel being edited is in the accent colour (red in the Dark theme, light blue in the Light), channels that are clocked are white, and the rest are grey.
In the middle are the edited channel's number of hits (top) and length (bottom).

#### CV

Every CV input is polyphonic, one channel per rhythm.

LENGTH, HITS, SHIFT and VARIATION each have a CV input below the knob, which takes ±5V and adds it to the knob:
+5V adds the knob's whole range (31 steps of length or shift, all of the steps as hits, or every variation) and -5V takes it away.
For example, with the knob at its minimum, 0V to 5V sweeps the whole range.
The knobs' tooltips show the edited channel's value, including CV.

The CV inputs next to REV and INV are gates that override the buttons while patched: 1V or above turns reverse or invert on, and 0V or below turns it off.

A trigger on a channel of the **RND input**, to the right of the display, randomizes that channel. Unlike the button, this doesn't add to the undo history.

Following Rack's polyphony standard, a mono cable patched into a polyphonic input controls every channel.
Use **Mono Input Behavior** in the context menu to make a mono cable control only channel 1 instead, separately for Sync, Length, Hits, Shift, Variation and Random.

#### Outputs

**OUT** sends 10V on each hit, shaped by **Beat Mode** in the context menu:

- **Pulse** (default): a 1 ms trigger on each hit.
- **Gate**: high from each hit until the next step, with a 1 ms gap at the start of each hit so that consecutive hits retrigger.
- **Hold**: high from each hit until the next rest, staying high through consecutive hits.

**EOC** (end of cycle) sends a 1 ms trigger on each channel once per cycle of its rhythm. Its timing is set by **EOC Mode** in the context menu:

- **On Repeat** (default): when the rhythm loops round from its last step to its first. It doesn't trigger when the rhythm first starts or after a sync trigger part way through.
- **First**: on the first step of every cycle, including after a restart.
- **Last**: on the last step of every cycle.

When reversed, the first and last steps are those in the direction of play.

#### Settings

Right-click the panel for these settings, as well as the Theme and Light boost settings described in the [Orbits manual](plugin.md).

- **Beat Mode** and **EOC Mode**: see Outputs above.
- **Randomize Filter**: chooses which settings the RND button, the RND input and Randomize change: Length, Hits, Shift, Variation, Reverse and Invert. All are on by default.
- **Mono Input Behavior**: see CV above.

#### Presets

Polygene comes with the same factory presets as Eugene, which set the channel being edited, and *[Poly]* presets, which set several channels at once:

- **Standard8thNoteGroove** and **Standard16thNoteGroove**: kick, snare and hi-hat on channels 1 to 3.
- **FourOnTheFloor** and **Samba**: drum patterns on channels 1 to 4.
- **TriggerEachChannel**: one hit in 32 steps on every channel, each two steps after the last, so with a 16-channel clock the channels trigger in turn.

Channels a preset doesn't set keep their settings. Find the presets under *Preset* in the context menu.

#### Videos and patches

- [Your Pal Rob: Instant Rhythms 2](https://www.youtube.com/watch?v=R40nj87Iscs), a tour of Polygene.
- [VCV Rack Ideas: PolyGene, powerful 16 track euclidean sequencer](https://www.youtube.com/watch?v=5q7ujPrInZo), a patch built from scratch around Polygene.

For more patch ideas, see [patches using Polygene](https://patchstorage.com/platform/vcv-rack/?search_query=polygene) on PatchStorage.
