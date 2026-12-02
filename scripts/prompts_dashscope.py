"""Image prompts for Builder Decade — DashScope Wan2.6-t2i.

Style: warm editorial, cinematic, "maker / workshop / build-in-the-AI-era"
imagery with amber/copper accents. NOT the navy/crimson gym-app look — this is
a long-form human-tech reading site. Each prompt is self-contained (no text
overlays — text is rendered by Hugo/CSS).

⚠️ ETHNICITY RULE (owner directive, 2026-08): any subject who is a PERSON must be
drawn as ethnically ambiguous — plausibly Asian, Western, or mixed heritage.
The audience spans markets (EN + ZH), so no single-ethnicity read. Always
include phrasing like "mixed East Asian and Western heritage, ambiguous
ethnicity" on any human subject.

⚠️ PALETTE: warm editorial (cream/ink/amber), NOT navy/crimson. The home hero
is a STOCK PHOTO (static/images/hero.jpg), not AI art. Post covers are the
cinematic AI art generated from these prompts.
"""
PROMPTS = {
    # Home hero — broad, "build in the AI era" theme
    # (Superseded: hero is a static/images/hero.jpg stock photo. Kept for
    #  reference only — do NOT regenerate without updating palette.)
    "hero": (
        "Cinematic wide shot of a maker's workshop bench at dusk, a craftsman "
        "of mixed East Asian and Western heritage with ambiguous ethnicity in "
        "his 40s assembling a small device by warm amber lamplight, a laptop "
        "with code and circuit boards beside a coffee mug, deep shadow, "
        "volumetric light rays, moody chiaroscuro, film grain, quiet focus, "
        "photorealistic, shallow depth of field, 16:9 composition, no text, "
        "no watermark"
    ),
    # Welcome / brand anchor — the decade-long building journey
    "welcome": (
        "A long workbench receding into warm darkness, each station lit by a "
        "small pool of amber lamplight, tools and half-finished projects at "
        "intervals, symbolizing years of consistent building. Warm charcoal "
        "and copper atmosphere, cinematic perspective, faint dust in the "
        "light, moody and contemplative, photorealistic, film grain, no "
        "people, no text, no watermark"
    ),
    # "Why build for a decade" — contrast between quick hack and long game
    "decade": (
        "Dramatic split composition: on the left a tangle of cracked, "
        "discarded circuit boards and broken prototype shells falling apart "
        "mid-air, on the right a solid finished device standing on a wooden "
        "bench, its glowing amber status light steady. Deep charcoal "
        "background with copper and amber glow, high contrast, cinematic "
        "lighting, photorealistic, moody, no text, no watermark"
    ),
    # "The one-person product team is real" — a single builder dwarfed by
    # the productive glow of one workstation, no teammates
    "one-person-team": (
        "A lone figure of mixed East Asian and Western heritage, ambiguous "
        "ethnicity, seated at a single workstation in a vast dark workshop, "
        "a solitary amber desk lamp carving the only pool of light, monitors "
        "glowing with code and product prototypes, the surrounding benches "
        "empty and unlit, conveying the scale of what one person can now "
        "produce alone. Deep charcoal and copper atmosphere, cinematic "
        "chiaroscuro, volumetric light, photorealistic, moody and "
        "contemplative, shallow depth of field, no text, no watermark"
    ),
    # "Solo founders are winning" — the outcome, not the solitude: a single
    # builder stepping back to survey a shipping, growing product
    "solo-founders-winning": (
        "A single builder of mixed East Asian and Western heritage, ambiguous "
        "ethnicity, seen from behind at a distance, standing and looking at a "
        "large glowing wall of monitors in a warm dark control-room-like "
        "space, each screen showing rising revenue charts, product dashboards "
        "and delivery-truck-style shipping containers, a quiet triumphant "
        "scale. The lone silhouetted figure is small against the productive "
        "glow, conveying that one person now carries the output of a team. "
        "Deep charcoal and copper amber atmosphere, cinematic volumetric "
        "light, photorealistic, moody and assured, wide composition, no text, "
        "no watermark"
    ),
    # "The AI coding stack I actually use" — one focused workstation, a single
    # terminal-centric toolchain, deliberate rather than a drawer of tools
    "ai-coding-stack": (
        "A clean single workstation at night, a laptop showing a focused "
        "terminal with a bright code editor and a subtle AI assistant panel, "
        "one warm amber desk lamp, a small notebook and a coffee mug beside it, "
        "the desk deliberately uncluttered — exactly the tools needed and "
        "nothing more, conveying focus and intent rather than tool sprawl. No "
        "person. Deep charcoal and copper amber atmosphere, cinematic "
        "chiaroscuro, volumetric light, photorealistic, moody and calm, "
        "shallow depth of field, no text, no watermark"
    ),
    # "What AI agents still can't do" — a workbench split between the part the
    # machine touches and the part only a human hand reaches
    "what-agents-cant-do": (
        "A moody split composition across a dark workbench: on the left, a "
        "glowing laptop and monitor displaying dense code and a terminal, all "
        "precise and automated, warm amber light; on the right, a single brass "
        "drafting compass, a hand-drawn sketch and a pencil resting on paper, "
        "human and imperfect, lit by a cooler shaft of light — the reach of "
        "the machine versus the reach of the hand. Deep charcoal and copper "
        "amber atmosphere, cinematic chiaroscuro, volumetric light, "
        "photorealistic, contemplative, no people, no text, no watermark"
    ),
    # "The real cost of shipping solo" — time and attention as the currency
    "cost-of-shipping-solo": (
        "A dark warm workbench seen from above at an angle, a pair of hands of "
        "mixed East Asian and Western heritage, ambiguous ethnicity, weighing "
        "an hourglass of glowing amber sand in one hand and a small stack of "
        "coins scattered beside a laptop in the other, conveying that the real "
        "cost is time and attention, not money. Deep charcoal and copper "
        "amber atmosphere, cinematic chiaroscuro, volumetric light, "
        "photorealistic, moody and contemplative, shallow depth of field, no "
        "text, no watermark"
    ),
    # "No-code vs vibe code vs real code" — three parallel paths, one choice
    "no-code-vibe-code": (
        "Three distinct workstations in a row receding into warm darkness, "
        "each lit by its own pool of amber light: the first with colorful "
        "drag-and-drop building blocks, the second with a stream of "
        "glowing AI-generated code streaming down a monitor, the third with a "
        "hand-written page of careful code next to a coffee mug. Conveying "
        "three different ways to build, equally valid, a deliberate choice "
        "between them. Deep charcoal and copper amber atmosphere, cinematic "
        "perspective, volumetric light, photorealistic, moody, no people, no "
        "text, no watermark"
    ),
    # "Week three" — the trough, a half-finished bench going dark
    "week-three": (
        "A half-finished project abandoned on a dark workbench, tools laid "
        "down mid-task, a soldering iron still warm with a thin curl of smoke, "
        "a half-assembled device and scattered notes, the amber desk lamp "
        "flickering as if about to go out, conveying the quiet stall that hits "
        "in the messy middle. Deep charcoal and copper amber atmosphere, "
        "cinematic chiaroscuro, volumetric light, photorealistic, moody and "
        "melancholic, no people, no text, no watermark"
    ),
    # "Ship one tiny thing" — a single finished object, small and complete
    "ship-one-tiny-thing": (
        "A single small, fully-finished object sitting alone on a dark wooden "
        "workbench under one warm amber lamp — a neatly assembled little device "
        "or crafted piece, complete and quietly perfect, beside a long row of "
        "identical empty spots receding into the dark suggesting many more to "
        "come. Conveying completion and repeatable craft. Deep charcoal and "
        "copper amber atmosphere, cinematic chiaroscuro, volumetric light, "
        "photorealistic, moody and calm, shallow depth of field, no people, no "
        "text, no watermark"
    ),
    # "Building hardware solo" — a single maker's bench, physical device
    "painting-finishing-3d-prints": (
        "A maker's paint and finishing bench at night, a small painted figurine standing "
        "on a turntable under a bright adjustable desk lamp, surrounded by tiny paint pots, "
        "a fine brush resting in a jar, sheets of wet sandpaper and a grey-primed unpainted "
        "twin figure beside it for comparison, the painted one visibly richer and more "
        "finished than the raw one, soft dust in the lamp beam, conveying the quiet "
        "transformative craft of turning a plastic print into an object worth keeping. "
        "Deep charcoal and copper amber atmosphere, cinematic chiaroscuro, volumetric light, "
        "photorealistic, macro detail, moody, no people, no text, no watermark"
    ),
    "building-hardware-solo": (
        "A solitary maker's electronics workbench at night, a single device "
        "half-assembled amid a microcontroller, wires, a multimeter and a "
        "soldering iron, a bright magnifier lamp casting warm amber light, "
        "schematic pages pinned behind, conveying the intimate focused craft "
        "of assembling a physical thing alone. Deep charcoal and copper amber "
        "atmosphere, cinematic chiaroscuro, volumetric light, photorealistic, "
        "moody, no people, no text, no watermark"
    ),
    # "Solo founder vs co-founder" — a fork in the road, a decision, not solitude
    "solo-founder-vs-cofounder": (
        "A single builder of mixed East Asian and Western heritage, ambiguous "
        "ethnicity, seen from behind, standing at a literal fork on a long dark "
        "workbench — the bench splitting into two diverging paths, the left going "
        "ahead alone into a narrow focused lane lit by one warm amber lamp, the "
        "right widening into a space of two empty chairs and a second unlit lamp, "
        "the builder paused between them weighing the choice. Conveying a "
        "deliberate decision rather than solitude or default. Deep charcoal and "
        "copper amber atmosphere, cinematic volumetric light, photorealistic, "
        "moody and contemplative, shallow depth of field, no text, no watermark"
    ),
    # "One year of building" — a long row of shipped things, a body of work
    "one-year-of-building": (
        "A long workbench receding into warm darkness, lined with many small "
        "finished objects and devices at regular intervals, each lit by its "
        "own faint pool of amber light, forming a row of completed work "
        "stretching toward the horizon, conveying the accumulation of a full "
        "year of small shipped things. Deep charcoal and copper amber "
        "atmosphere, cinematic one-point perspective, volumetric light, "
        "photorealistic, moody and contemplative, no people, no text, no "
        "watermark"
    ),
    # "How to get your first users" — quiet distribution: a single builder
    # showing a finished thing to a gathered crowd, the product speaking for
    # itself rather than the builder pitching. Show-don't-tell.
    "how-to-get-first-users-solo": (
        "A single builder of mixed East Asian and Western heritage, ambiguous "
        "ethnicity, standing quietly behind a small finished device glowing "
        "with warm amber light on a dark workbench, while a soft-focus crowd "
        "of varied faces (East Asian, South Asian, Black, Latino, Middle "
        "Eastern, Western — a genuine mix) gathers beyond the bench, drawn "
        "toward the object rather than the builder, the builder's hands resting "
        "calmly, not gesturing or pitching — the product speaking for itself, "
        "conveying quiet leverage and show-don't-tell rather than cold "
        "outreach. Deep charcoal and copper amber atmosphere, cinematic "
        "volumetric light, photorealistic, moody and assured, shallow depth "
        "of field, no text, no watermark"
    ),
    # "Reuse vs rebuild" — a fork in the road: one path you keep custody of,
    # the other path held/leased by someone else. Must show a REAL divergence,
    # not a single straight aisle.
    "reuse-vs-rebuild": (
        "A literal fork in a long dark workbench, the wood splitting into two "
        "clearly diverging paths: the left path a host of small readymade "
        "interchangeable components and identical off-the-shelf boxes arranged "
        "in neat rows, each labeled as if rented or leased, lit by a cooler "
        "pool of light suggesting someone else's ownership; the right path a "
        "single hand-crafted device glowing with warm amber light, uniquely "
        "yours, standing alone and permanent. A single builder of mixed East "
        "Asian and Western heritage, ambiguous ethnicity, seen from behind at "
        "the fork, paused weighing which path to take and which to keep. "
        "Conveying custody and ownership rather than mere cost. Deep charcoal "
        "and copper amber atmosphere, cinematic volumetric light, "
        "photorealistic, moody and contemplative, shallow depth of field, no "
        "text, no watermark"
    ),
    # "How to price a SaaS as a solo founder" — a pricing decision, weighing one
    # option against another on a scale or between two hands. Decision, not money.
    "solo-saas-pricing": (
        "Close-up of a workbench at night, a single builder of mixed East Asian "
        "and Western heritage, ambiguous ethnicity, seen only as a pair of hands, "
        "weighing two small objects in balance: in the left hand a single spent "
        "coin and a receipt, cool lit and transactional, in the right hand a small "
        "recurring glowing amber loop or an hourglass of flowing light, warm and "
        "compounding — the hands paused mid-decision between a one-time price and "
        "a recurring value. Conveying a deliberate pricing decision, not money "
        "greed. Deep charcoal and copper amber atmosphere, cinematic chiaroscuro, "
        "volumetric light, photorealistic, moody and contemplative, shallow depth "
        "of field, no text, no watermark"
    ),
    # "The one-person workweek" — six jobs, one seat: many hats hanging around a
    # single chair, the builder choosing to set most of them down. Scope-cutting.
    "one-person-workweek": (
        "A single wooden chair at an empty dark workbench under one warm amber "
        "lamp, several distinct hats — a builder's cap, a customer-service "
        "headset, a banker's visor, a marketer's cap — hanging on a row of pegs "
        "behind it, most of them shadowed and receding into darkness while one "
        "hat rests alone beside the chair in the light, conveying that a solo "
        "builder must set down five of six roles and keep only the one that "
        "matters, one lit hat resting beside it in the light. Conveying that a solo "
        "builder must set down five of six roles and keep only the one that "
        "matters. Deep charcoal and copper amber atmosphere, cinematic "
        "volumetric light, photorealistic, moody and calm, shallow depth of "
        "field, no people, no text, no watermark"
    ),
    # "Solo founder burnout" — a single lamp guttering low over an empty bench,
    # the quiet slide no one witnesses. Melancholic, not dramatic.
    "solo-founder-burnout": (
        "A single builder of mixed East Asian and Western heritage, ambiguous "
        "ethnicity, seen from behind, head bowed and hands resting flat on a dark "
        "workbench, a single amber desk lamp guttering low as if about to go out, "
        "its light just barely reaching the scattered tools and half-finished "
        "device before fading into deep shadow, the surrounding workshop empty "
        "and silent, conveying the quiet exhaustion and isolation of burning out "
        "alone with no one else to notice. Deep charcoal and copper amber "
        "atmosphere, cinematic chiaroscuro, volumetric light, photorealistic, "
        "moody and melancholic, shallow depth of field, no text, no watermark"
    ),
    # "SEO for indie hackers" — one focused query vs scattered noise: a single
    # glowing beacon/page casting ONE crisp amber beam across a dark bench,
    # while countless faint scattered papers/signals fade in the surrounding
    # shadow. Still-life, no person (avoids ethnicity + directionality).
    "seo-for-indie-hackers": (
        "A still-life on a dark wooden workbench at night: one single sheet of "
        "paper standing upright, glowing with warm amber light, casting a single "
        "crisp focused beam of light across the bench toward the viewer, while in "
        "the surrounding deep shadow dozens of faint scattered torn papers and "
        "dim unlit scraps recede into darkness, each too faint to matter — "
        "conveying the power of choosing ONE focused target over chasing many "
        "faint signals. Deep charcoal and copper amber atmosphere, cinematic "
        "chiaroscuro, volumetric light, photorealistic, moody and focused, "
        "shallow depth of field, no people, no text, no watermark"
    ),
    # "Leaving the corporate job" — the threshold: a glass office door on one
    # side, a warm workbench on the other, a single builder stepping through
    "leaving-corporate-job-build-solo": (
        "A single builder of mixed East Asian and Western heritage, ambiguous "
        "ethnicity, seen from behind stepping across a threshold between two "
        "worlds: on the left a glass-walled corporate office receding into "
        "cool grey-blue light, rows of identical desks and monitors, a lanyard "
        "door; on the right a warm dark workshop with a single amber desk lamp "
        "over a workbench and small tools, the lamp pooling warm light toward "
        "the builder as he crosses over, one foot leaving the office and one "
        "entering the workshop. Conveying a deliberate, quiet decision to walk "
        "away from the corporate job toward building alone. Deep charcoal and "
        "copper amber atmosphere, cinematic volumetric light, photorealistic, "
        "moody and contemplative, shallow depth of field, no text, no watermark"
    ),
    # "API vs MCP" — two routes to the same provider, one direct, one mediated:
    # a concrete direct wire on one side vs a standardized adapter layer on the
    # other, the builder choosing which to reach for. A deliberate decision
    # about whether the abstraction is worth the extra layer. Still-life-ish
    # fork, no person (avoids ethnicity + directionality).
    "api-vs-mcp": (
        "A still-life on a dark wooden workbench at night, split into two "
        "distinct routes toward the same faint glowing endpoint in the "
        "background: on the left a single direct, taut copper wire running "
        "straight from a laptop terminal to the endpoint — simple, direct, "
        "nothing in between, lit by one warm amber lamp; on the right a row of "
        "small standardized brass adapter blocks and labeled interface plugs "
        "chained together into a neat stack, also reaching the endpoint but "
        "through several intermediary layers. Conveying a deliberate choice "
        "between a direct path and an abstraction layer worth its weight only "
        "when the complexity justifies it. Deep charcoal and copper amber "
        "atmosphere, cinematic chiaroscuro, volumetric light, photorealistic, "
        "moody and focused, shallow depth of field, no people, no text, no "
        "watermark"
    ),
    # "The infinite task list" — an overfull queue that never drains: a desk
    # drowning in tasks/tickets while a single unglamorous bottleneck (one
    # person's attention) stands at the drain. Still-life, no person (avoids
    # ethnicity + directionality). The metaphor: capacity outruns attention.
    "infinite-task-list": (
        "A still-life on a dark wooden workbench at night, framing the tension "
        "between output and attention: on the right, an endless cascading pile "
        "of task cards, sticky notes and to-do tickets spilling over the bench "
        "edge, a few drifting into the air, all lit by a cold overhead light; on "
        "the left, a single small, tidy inbox with just one card in it, glowing "
        "warm amber under a single desk lamp — the one thing being chosen. The "
        "pile crowds and looms while the lit inbox stays calm and deliberate. "
        "Deep charcoal and copper amber atmosphere, cinematic chiaroscuro, "
        "volumetric light, photorealistic, moody and contemplative, shallow "
        "depth of field, no people, no text, no watermark"
    ),
    # "Vibe coding's hidden cost" — code that looks done but is quietly burning:
    # a stack of printed code pages on a workbench, one page smoldering. The
    # metaphor: apparent completion over a slow-burn maintenance bill.
    # Still-life, no person/hands (avoids ethnicity + directionality).
    "vibe-coding-hidden-cost": (
        "Cinematic still life on a dark wooden workbench in a warm workshop: a "
        "tall messy stack of printed code pages held together with a coffee mug "
        "as a paperweight, one page near the bottom smoldering and catching fire "
        "with a soft amber ember glow, faint copper-orange rim light on the edges "
        "of the paper, sawdust and a small screwdriver nearby suggesting a maker's "
        "bench, deep charcoal and warm amber palette, moody chiaroscuro, "
        "photorealistic-illustrative, film grain, 16:9 composition, no text, no "
        "watermark, no people, no hands"
    ),
    # "AI API cost creep" — the rate card vs the meter: an old analog voltage
    # gauge / meter with its needle climbing toward the red zone, sitting on a
    # workbench beside a small laptop, the needle the thing spiraling while a
    # faded price tag below it stays flat/falling. Still-life, no person
    # (avoids ethnicity + directionality). The metaphor = consumption, not price.
    "ai-api-cost-creep": (
        "Cinematic still life on a dark wooden workbench at night: a single "
        "old brass analog voltage gauge or meter standing upright at center, its "
        "needle visibly climbing toward a warm amber-red zone at the top of the "
        "dial, glowing faintly, while a small faded price tag pinned below the "
        "gauge sits flat and unloved — the needle rising while the price stays "
        "still or drifts lower. A small laptop with code, a coiled cable, and a "
        "few tokens or coins scattered nearby suggest the cost the meter is "
        "Deep charcoal and warm copper-amber palette, moody " \
        "chiaroscuro, volumetric light, photorealistic-illustrative, film grain, " \
        "16:9 composition, no text, no watermark, no people, no hands"
    ),
    # "Done is a claim, not a fact" — the verification ritual: a rubber "DONE"
    # stamp held above a workbench surface, and beside it a magnifying glass —
    # the claim of completion vs the act of inspection. Still-life, no
    # person/hands (avoids ethnicity + the directionality flip). The stamp is
    # NOT yet pressed down — suspended above the surface, implying the act of
    # checking comes before the mark is trusted.
    "done-is-a-claim": (
        "Cinematic still life on a dark wooden workbench in a warm maker's "
        "workshop: a single rubber stamp with the word DONE on its face "
        "suspended in the air just above the bench surface, not yet pressed "
        "down, hovering as if paused before contact, while beside it lies a "
        "large brass-framed magnifying glass with a warm amber glow reflecting "
        "off its lens, a few fragments of code printout and a small screwdriver "
        "scattered nearby. The suspended stamp suggests a claim about to be "
        "made; the magnifying glass suggests the inspection that must come "
        "first. Deep charcoal and warm copper-amber palette, moody "
        "chiaroscuro, volumetric light, photorealistic-illustrative, film "
        "grain, 16:9 composition, no text except the word DONE on the stamp "
        "face, no watermark, no people, no hands"
    ),
    # \"Memory is the product\" — the durable asset is the memory,rules,
    # ritual cabinet, not the interchangeable model. A small card-index
    # cabinet glowing amber in the foreground is the product; a generic,
    # unlit android/robot model fades into shadow behind it. Still-life,
    # no person/hands (avoids ethnicity + directionality) — the contrast
    # between the owned, artifact-like cabinet and the rented, commodity
    # model does the work.
    "memory-is-the-product": (
        "Cinematic still life on a dark wooden workbench in a warm maker's "
        "workshop: in the foreground, a small hand-crafted card-index cabinet "
        "with its shallow drawers pulled partway open, each drawer holding "
        "neat rows of handwritten index cards, tabs and small brass labels, "
        "glowing with warm amber lamplight and painted with a soft copper rim "
        "light — the object radiating permanence, curation and accumulated "
        "memory; in the background fading into deep shadow, a generic unlit "
        "grey humanoid robot model standing dim and out of focus, identical "
        "and interchangeable, clearly the commodity behind the crafted "
        "cabinet. Conveying that the memory and rules are the real product "
        "and the generic model is the rented thing in shadow. Deep charcoal "
        "and warm copper-amber palette, moody chiaroscuro, volumetric light, "
        "photorealistic-illustrative, film grain, 16:9 composition, no text, "
        "no watermark, no people, no hands"
    ),
    # "Your AI agent fails boringly" — the diagnosis discipline: a single
    # small punctuation mark (the one-line bug) lying on top of a printed
    # technical log, with a magnifying glass. The metaphor: the fix isn't
    # genius, it's reading the one wrong line. Still-life, no person/hands.
    "agents-fail-boringly": (
        "Cinematic still life on a dark wooden workbench in a warm maker's "
        "workshop: a single small typographic symbol — a lone closing "
        "bracket or semicolon printed in bold serif — lying alone on top of "
        "a sheet of printed technical log lines, rendered as if the singular "
        "thing that was wrong, everything around it otherwise orderly, while "
        "a large brass-framed magnifying glass leans against the page with "
        "warm amber light pooling on its lens, faint highlights tracing one "
        "line of the log as if found. Conveying that the failure was boring "
        "and mechanical — one mark — and the skill was simply reading the "
        "one line. Deep charcoal and warm copper-amber palette, moody "
        "chiaroscuro, volumetric light, photorealistic-illustrative, film "
        "grain, 16:9 composition, no readable text beyond abstract log lines "
        "and the single mark, no watermark, no people, no hands"
    ),
    # "Your simulator is lying to you" — on-device bugs: a phone with a crack
    # across its screen lying on a dark workbench, beside a laptop showing a
    # glowing simulator window. The metaphor: the simulator claims green while
    # the real phone tells the truth (the crack). Still-life, no person/hands.
    "voice-app-on-device": (
        "Cinematic still life on a dark wooden workbench in a warm maker's "
        "workshop: a single smartphone lying face-up, its screen split by a "
        "fine crack running diagonally, the glass catching a faint warm amber "
        "glint, while beside it a laptop sits open showing a bright glowing "
        "simulator window with a colorful app interface and a green "
        "checkmark, the two side by side — the phone revealing what the "
        "simulator hides. Scattered nearby a coiled audio cable and a pair of "
        "wireless earbuds. Deep charcoal and warm copper-amber palette, moody "
        "chiaroscuro, volumetric light, photorealistic-illustrative, film "
        "grain, 16:9 composition, the screen content abstract and not "
        "readable, no watermark, no people, no hands"
    ),
    # "Ship the half-done thing" — a half-finished object being set into the
    # world: a work-in-progress on the bench, one edge still raw, catching
    # warm light. Still-life, no person/hands.
    "ship-the-half-done-thing": (
        "Cinematic still life of a half-finished handcrafted object on a dark "
        "wooden workbench in a warm maker's workshop: a small wooden box or "
        "chassis with one corner still rough and unsanded, clamps still "
        "holding it, shavings scattered, a single warm amber worklight "
        "pooling over the finished half while the raw half fades into "
        "charcoal shadow — the moment of deliberately shipping a thing "
        "before it is polished. Deep charcoal and warm copper-amber palette, "
        "moody chiaroscuro, volumetric light, photorealistic-illustrative, "
        "film grain, 16:9 composition, no readable text, no watermark, no "
        "people, no hands"
    ),
    # "Your first charge" — the first small real payment: a few coins / a
    # tiny bill laid on a ledger next to a freshly shipped product. Still-life.
    "first-charge-solo-builder": (
        "Cinematic still life on a dark wooden workbench in a warm maker's "
        "workshop: a single crisp bill and a few coin-like tokens laid on an "
        "open paper ledger, beside a small freshly finished product — a neat "
        "small box or device — catching a warm amber glint, the money "
        "modest and unassuming, the mood quietly momentous as if recording "
        "the first real sale. Deep charcoal and warm copper-amber palette, "
        "moody chiaroscuro, volumetric light, photorealistic-illustrative, "
        "film grain, 16:9 composition, no readable currency text, no "
        "watermark, no people, no hands"
    ),
    # "Evenings and weekends" — after-hours building: a workbench lit by a
    # desk lamp against a window showing dusk/night outside. Still-life, no
    # person.
    "evenings-weekends-shipping": (
        "Cinematic still life of a maker's workbench lit by a single warm "
        "amber desk lamp in a darkened room, beyond it a window showing deep "
        "dusk blue evening light outside, a half-assembled device and open "
        "notebook on the bench, a cooling mug of tea, the whole scene "
        "evoking the quiet after-hours hours when life pauses and the work "
        "gets done. Deep charcoal, warm copper-amber, and deep dusk blue "
        "palette, moody chiaroscuro, volumetric light, "
        "photorealistic-illustrative, film grain, 16:9 composition, no "
        "readable text, no watermark, no people, no hands"
    ),
    # "Your Agent Trusts Everything You Connected It To" (2026-09-20) — MCP
    # security: the trust gap between connect-time review and runtime responses.
    # Thesis: you vetted the plug once, then handed over the keys. Still-life,
    # no figure — avoids both the directionality and ethnicity traps.
    "mcp-security-solo-builder": (
        "Cinematic wide still life on a dark walnut workbench: a single small "
        "matte-black hub at the centre with several cables plugged into it, "
        "each cable leading away to a different object — a labelled keyring "
        "with keys, a closed folder, a small drive, a padlock lying open — "
        "so the hub is visibly the one thing everything else depends on. "
        "One cable is frayed and exposed near its connector, strands of bare "
        "wire catching the light, clearly the compromised link among otherwise "
        "tidy ones. The whole arrangement is orderly and calm, which is what "
        "makes the single damaged cable unsettling. Warm amber lamplight "
        "raking across the connectors, the far edges falling into deep shadow. "
        "Deep charcoal, warm copper-amber palette, moody chiaroscuro, "
        "volumetric light, photorealistic-illustrative, film grain, 1.91:1 "
        "composition, entirely unlabelled plain objects with no lettering, "
        "no writing, no printed words anywhere in the frame, "
        "no watermark, no people, no hands"
    ),
    # "what-your-agent-can-reach" (2026-09-21) — the trust handoff: the agent
    # doesn't break the boundary, it writes something a trusted thing outside
    # the boundary later runs. Visual: an open door with the key still in the
    # lock, relaying a note underneath. Sells nothing; the metaphor is the point.
    "what-your-agent-can-reach": (
        "Cinematic wide still life on a dark walnut workbench: a small closed "
        "strongbox with a heavy brass lock, and the key still sitting in the "
        "lock — turned, unlocked, the shackle hanging open. A folded paper "
        "note has been slipped underneath the box and is emerging from the "
        "other side, half in shadow, the only thing bridging inside and "
        "outside. Nothing is broken or forced; every object is orderly and "
        "intact, which is what makes the open lock unsettling. No forced "
        "entry, no damage, no tools of breaking. Warm amber lamplight raking "
        "across the brass, far edges falling into deep shadow. Deep charcoal, "
        "warm copper-amber palette, moody chiaroscuro, volumetric light, "
        "photorealistic-illustrative, film grain, 1.91:1 composition, "
        "entirely unlabelled plain objects with no lettering, no writing, "
        "no printed words anywhere in the frame, no watermark, no people, "
        "no hands"
    ),
    # "The cost moved" (LinkedIn, 2026-09-23) — software lifecycle cost shift:
    # three workstations in a row, each with a differently-sized stack of
    # unfinished work; the lefts are nearly empty (cheap), the right piles up
    # unprocessed. The thesis: the cost didn't vanish, it accumulated downstream.
    "cost-moved": (
        "Cinematic wide still life of a long wooden editorial workbench in a "
        "darkened workshop, divided into stations from left to right: at the "
        "far left a single glowing laptop, nearly finished, then a modest "
        "stack of papers, then a towering cliff of unread documents, folders "
        "and stacked printouts at the far right, teetering and casting long "
        "shadows, the pile visibly the heaviest object in the frame. Warm "
        "amber lamplight pooled over the empty left end, the right side "
        "falling into deep shadow under the weight. Deep charcoal, warm "
        "copper-amber palette, moody chiaroscuro, volumetric light, "
        "photorealistic-illustrative, film grain, 1.91:1 composition, no "
        "readable text, no watermark, no people, no hands"
    ),
    # "one-person-company-is-real-now" (2026-09-22) — the one-person company is
    # the modal shape, but funding outcomes disperse. Thesis: same starting
    # point, wildly different outcomes by month 24 (top decile 61x median).
    # Visual: one identical small desk lamp at far left; a long row of identical
    # desks receding right where the light pools grow and compound, the last
    # casting an enormous bloom. Start is equal, outcome is not.
    "one-person-company-is-real-now": (
        "Cinematic wide still life of a long dark workshop bench receding into "
        "deep perspective, lined with identical simple workbenches at regular "
        "intervals. At the near-left end a single small desk lamp glows faintly "
        "over a bare empty bench. Moving right, each successive identical bench "
        "carries a progressively larger pool of warm light spilling wider and "
        "brighter, until the farthest bench at the right edge blazes with an "
        "enormous luminous bloom that floods the frame, far out of proportion to "
        "the identical furniture beneath it. The desks are the same; only the "
        "light compounds. Deep charcoal, warm copper-amber palette, moody "
        "chiaroscuro, volumetric light rays, photorealistic-illustrative, film "
        "grain, 1.91:1 composition, entirely unlabelled plain objects with no "
        "lettering, no writing, no printed words anywhere in the frame, no "
        "watermark, no people, no hands"
    ),
    # "domain-knowledge-turns-ai-into-value" (2026-10-01) — AI doesn't add
    # business value by default; domain knowledge is the lever. Thesis: raw AI
    # output is noise; the human's domain judgment is what turns it into the
    # one signal that matters. Visual: a dense field of faint undifferentiated
    # charts/waveforms on the left, a single clearly-chosen plain dial/card on
    # the right, with a gap of empty bench between them suggesting selection.
    # Still-life, no person/hands (avoids ethnicity + directionality).
    "domain-knowledge-turns-ai-into-value": (
        "Cinematic wide still life on a dark walnut workbench: a dense field of "
        "dozens of near-identical faint charts, waveforms and unlabelled data "
        "sheets spread across the left, all dim and undifferentiated, "
        "overlapping and fading into shadow — raw undifferentiated output, none "
        "of it standing out. On the right, one single plain object rises clearly "
        "from the clutter: a single clean dial or card, unlabelled, lit warm and "
        "sharp, the only item in the frame that reads as chosen. A gap of empty "
        "bench separates the two sides, suggesting the act of selection that "
        "nothing in the image itself depicts. Deep charcoal and warm "
        "copper-amber palette, moody chiaroscuro, volumetric light, "
        "photorealistic-illustrative, film grain, 1.91:1 composition, entirely "
        "unlabelled plain objects with no lettering, no writing, no printed "
        "words anywhere in the frame, no watermark, no people, no hands"
    ),
    # "harness-not-model" (2026-10-02) — the model is now a commodity you rent;
    # the harness is the rig you actually build and own. Thesis: model = rented
    # cable, harness = the machine you keep. Visual: a single thick plain cable
    # draped loose and interchangeable at the left, and a substantial bespoke
    # machine/rig of brass and steel built around it at the right — the same
    # wire running through an apparatus worth owning. Still-life, no person/hands.
    "harness-not-model": (
        "Cinematic wide still life on a dark walnut workbench: at the far left, a "
        "single plain thick cable lies loose and abandoned, dull and "
        "interchangeable, one of many, nothing special about it — a rented "
        "utility wire. It runs across the bench into the right side of the "
        "frame, where it threads through a substantial, intricately-built brass "
        "and copper machine — gears, dials, a solid cast housing, warm lamp "
        "light pooling on its surfaces — a bespoke apparatus clearly worth "
        "owning and maintaining. The contrast is the point: the same wire, one "
        "end unremarkable and rented, the other end wired into something built "
        "to last. Deep charcoal and warm copper-amber palette, moody "
        "chiaroscuro, volumetric light, photorealistic-illustrative, film "
        "grain, 1.91:1 composition, entirely unlabelled plain objects with no "
        "lettering, no writing, no printed words anywhere in the frame, no "
        "watermark, no people, no hands"
    ),
    # "metered-build" (2026-10-05) — flat-rate builds are over; the cost base is
    # now a meter. Thesis: an old flat price-tag/ledger (the flat rate) lies
    # discarded below a live analog meter whose needle is climbing. Budgeting
    # the meter, not the menu. Still-life, no person/hands (avoids ethnicity +
    # directionality); distinct from ai-api-cost-creep by the DISCARDED flat tag
    # + a budget dial set by hand, foregrounding the "set a number" act.
    # Trust scope / reversibility — the fence question. Thesis: what you may
    # hand an agent is decided by the TASK (reversibility × blast radius ×
    # stakes), not the model. Still-life, no people (house style): a single
    # heavy brass knife-switch / breaker lever on a dark workbench, one side
    # of a hard dividing line lit warm amber (safe side) and the other side
    # cold and dim (the irreversible side). The lever is caught mid-decision.
    # No lettering anywhere.
    "trust-scope-reversibility": (
        "Cinematic still life on a dark walnut workbench in a warm maker's "
        "workshop: at center, a heavy industrial brass knife-switch or breaker "
        "lever mounted on a worn metal plate, its handle caught mid-motion at "
        "the top of its throw, not yet fully committed. A hard straight "
        "dividing line runs across the bench beneath it — the left side of the "
        "bench is bathed in warm amber light, calm and settled; the right side "
        "beyond the line falls into cold dim shadow, faintly blue, and holds a "
        "few small irreversible-looking objects half-lost in the dark: a sealed "
        "envelope, a single coin, a small brass padlock sitting closed. A "
        "folded pair of work gloves rests abandoned on the lit side. Deep "
        "charcoal and warm copper-amber palette with a cold blue shadow, moody "
        "chiaroscuro, volumetric light, photorealistic-illustrative, film "
        "grain, 1.91:1 composition, entirely unlabelled plain objects with no "
        "lettering, no writing, no printed words anywhere in the frame, no "
        "watermark, no people, no hands"
    ),
    "metered-build": (
        "Cinematic still life on a dark walnut workbench in a warm maker's "
        "workshop: at center, a single old brass analog meter stands upright, "
        "its needle climbing toward a warm amber-red zone, glowing faintly, "
        "beside it a small hand-set budget dial or brass adjustment wheel that "
        "someone has turned to a deliberate position, its amber needle pointing "
        "at a chosen mark. Below the meter, a flat printed price-tag or a "
        "minimal flat-rate price card lies discarded and faded, half in shadow, "
        "clearly the old way now set aside — the flat price abandoned while the "
        "live meter keeps counting. A coiled cable and a few coin-like tokens "
        "scatter nearby. Deep charcoal and warm copper-amber palette, moody "
        "chiaroscuro, volumetric light, photorealistic-illustrative, film "
        "grain, 1.91:1 composition, entirely unlabelled plain objects with no "
        "lettering, no writing, no printed words anywhere in the frame, no "
        "watermark, no people, no hands"
    ),
    # "Everyone Shipping the Same AI Is the Risk" — the sameness/correlation
    # thesis. Still-life, no people (house style): a long table of many
    # identical small machines all facing the same way, all showing the same
    # blank dial reading, one per position. The point is that they are
    # indistinguishable — no single one stands apart. No lettering anywhere.
    "decisions-are-correlating": (
        "Cinematic still life on a long dark walnut workbench in a warm "
        "maker's workshop: a long row of many small identical sealed brass "
        "vials or squat glass jars, each capping a plain unmarked disc of "
        "brass, every single one an exact indistinguishable copy of the "
        "next, arranged shoulder to shoulder along the bench and receding "
        "into warm amber lamplight and soft haze at the far end. Beside the "
        "row lies a single small unmarked brass token, a plain blank "
        "featureless metal disc with nothing stamped on either face. Deep "
        "charcoal and warm copper-amber palette, moody chiaroscuro, "
        "volumetric light, photorealistic-illustrative, film grain, 1.91:1 "
        "composition. These are plain sealed vessels and blank discs — "
        "nothing measured, nothing displayed. Absolutely no dials, no "
        "gauges, no clocks, no watch faces, no needles, no numerals, no "
        "numbers, no tick marks, no indices, no engraved or stamped or "
        "printed markings of any kind on any object, no lettering, no "
        "writing, no printed words anywhere in the frame, no background "
        "signage, posters or paper labels, no watermark, no people, no hands"
    ),
    # Digital-to-physical pipeline post — the two worlds on one bench.
    # Thesis image: a laptop (the software end, where the work is cheap and
    # reversible) physically connected by a cable to a half-machined metal
    # part (the physical end, where every cut is paid for). The cable IS the
    # pipeline the post argues is missing. No screens lit with content, no
    # numerals anywhere, no charts — the post carries the argument, the cover
    # carries the idea of two domains joined by one line.
    "digital-to-physical-pipeline": (
        "Cinematic still life on a warm dark wooden workbench against a deep "
        "charcoal background: at the left end an open laptop seen from behind "
        "at an angle, its screen dark and unlit, and at the right end a "
        "half-machined metal bracket held in a small plain bench vise, its cut "
        "edges bright and freshly worked, fine metal shavings scattered beneath "
        "it. A single plain black cable runs from the side of the laptop across "
        "the workbench to the vise, connecting the two ends. A simple pair of "
        "calipers lies closed near the vise, plain and unlabelled. Warm soft "
        "directional light rakes across the workbench from the left, amber and "
        "copper tones, moody chiaroscuro, volumetric light rays, deep shadows "
        "pooling in the background, photorealistic-illustrative, subtle film "
        "grain, 16:9 composition, two worlds joined by one line, no people, no "
        "hands, no text, no lettering, no numerals, no printed words anywhere "
        "in the frame, no gauges, no dials, no clocks, no screens displaying "
        "content, no charts, no watermark"
    ),
    # First-hire timing post — the unfilled second seat at the workbench.
    # Pass 1 accepted: no people (ethnicity rule moot), no lettering on objects,
    # warm amber/copper palette. Note DashScope rendered ONE empty chair rather
    # than two seats — vision still reads it as "a seat awaiting its occupant /
    # an unfilled place", which is exactly the thesis, so no regen needed.
    "first-hire-timing-numbers": (
        "Cinematic still life on a warm dark wooden workbench against a deep "
        "charcoal background: a single empty wooden chair pulled up to one end of "
        "the long workbench, and beside the chair a small neat stack of blank "
        "unmarked papers and a simple plain unlabelled pen, arranged with "
        "deliberate care as if a second seat is about to be filled. Warm soft "
        "directional light rakes across the workbench from the left, amber and "
        "copper tones, moody chiaroscuro, volumetric light rays, deep shadows "
        "pooling in the background, photorealistic-illustrative, subtle film "
        "grain, 16:9 composition, calm quiet and considered, an empty second place "
        "at the bench, no people, no text, no lettering, no watermarks"
    ),
    # Laser payback post — the machine vs the stack of finished goods it must sell.
    # Thesis image: capacity (a machine, a tall stack of identical finished boards)
    # against the unglamorous reality of a small pile of actual orders. No numbers
    # rendered anywhere — the post carries the arithmetic, the cover carries the idea.
    "laser-payback-math": (
        "Cinematic still life on a warm dark wooden workbench against a deep "
        "charcoal background: a small desktop laser engraving machine at one end, "
        "its amber work light glowing, and at the other end two stacks of finished "
        "engraved wooden boards — one tall and even stack of plain identical boards, "
        "and beside it a much smaller, shorter stack of only two or three boards "
        "slightly askew. A plain unlabelled notepad and a simple pencil lie between "
        "the two stacks, closed and untouched. Warm soft directional light rakes "
        "across the workbench from the left, amber and copper tones, moody "
        "chiaroscuro, volumetric light rays, fine sawdust drifting in the light, "
        "deep shadows pooling in the background, photorealistic-illustrative, "
        "subtle film grain, 16:9 composition, the contrast between capacity and "
        "demand, no people, no hands, no text, no lettering, no numerals, no "
        "printed words anywhere in the frame, no gauges, no charts, no watermark"
    ),
    # AI-hardware payback post — the number sellers never multiply.
    # Thesis image: the machine and the stack of money that must be gone BEFORE
    # payback starts. Two quantities on one bench: the thing that earns, and the
    # pile of capital sunk into it. No numbers rendered anywhere — the post
    # carries the arithmetic, the cover carries the idea of capital sitting idle
    # while a machine slowly repays it.
    "ai-hardware-payback-math": (
        "Cinematic still life on a warm dark wooden workbench against a deep "
        "charcoal background: a compact desktop laser engraving machine at one "
        "end, its amber work light glowing, lid closed and idle. At the other "
        "end, a plain unmarked wooden crate sits open, and beside it a neat "
        "orderly stack of blank sealed envelopes bound with a single plain "
        "ribbon. A closed ledger book and a simple pencil lie flat between the "
        "machine and the crate, untouched. Warm soft directional light rakes "
        "across the workbench from the left, amber and copper tones, moody "
        "chiaroscuro, volumetric light rays, fine dust drifting in the light, "
        "deep shadows pooling in the background, photorealistic-illustrative, "
        "subtle film grain, 16:9 composition, idle capacity beside tied-up "
        "capital, no people, no hands, no text, no lettering, no numerals, no "
        "printed words anywhere in the frame, no gauges, no charts, no watermark"
    ),
    # Printed enclosure tolerances post — the fit, inspected by hand.
    # Thesis image: a printed enclosure opened on the bench with the two metal
    # interfaces that carry the whole argument — a heat-set brass insert (the
    # joint that survives reopening) and a closed caliper laid across the part
    # (the measurement that decides fit). No numerals on the caliper face, no
    # text anywhere; the post carries the numbers, the cover carries the act
    # of checking a dimension.
    "printed-enclosure-tolerances": (
        "Cinematic still life on a warm dark wooden workbench against a deep "
        "charcoal background: a small matte black 3D-printed plastic enclosure, "
        "its lid set open beside it, the two halves lying flat with visible "
        "printed layer lines on the inside walls and a few small brass heat-set "
        "threaded inserts set into shallow bosses along the inner edge. A "
        "soldering iron rests point-up in a small plain stand at the back, its "
        "tip still warm with a faint glow. A simple pair of metal calipers lies "
        "closed across the open half of the enclosure, its jaws touching the "
        "part, its face plain and unmarked. A few loose machine screws sit in a "
        "small shallow dish nearby. Warm soft directional light rakes across the "
        "workbench from the left, amber and copper tones, moody chiaroscuro, "
        "volumetric light rays, deep shadows pooling in the background, "
        "photorealistic-illustrative, subtle film grain, 16:9 composition, close "
        "and deliberate, measuring a fit, no people, no hands, no text, no "
        "lettering, no numerals, no printed words anywhere in the frame, no "
        "readable numbers on the caliper, no gauges, no dials, no charts, no "
        "screens, no watermark"
    ),
    # Hardware cash-flow post — inventory is cash, sitting still.
    # Thesis image: sealed stock stacked and waiting, unpaid, in cold light.
    # The warmth of the workshop is deliberately absent — this is the money
    # problem, not the making problem. No text, no invoices with legible
    # writing, no numerals on the laptop screen.
    "ai-hardware-isnt-sold-it-moves": (
        "Cinematic still life on a cold grey concrete warehouse floor: a neat "
        "stack of eight plain sealed brown cardboard shipping boxes, stacked "
        "two wide and four high, edges crisp, no labels and no printing on any "
        "face. An open laptop sits on the floor beside the stack, its screen "
        "dark and blank. A single plain white unmarked paper envelope rests on "
        "top of the stack, slightly askew. Dust motes drift in a hard shaft of "
        "cold white overhead light falling from the upper left, "
        "low-key lighting, long shadows stretching away across the concrete, "
        "deep charcoal background fading to black, photorealistic-illustrative, "
        "subtle film grain, 16:9 composition, still and patient, goods waiting "
        "to be sold, no people, no hands, no text, no lettering, no numerals, "
        "no printed words anywhere in the frame, no readable labels, no logos, "
        "no charts, no screens with content, no watermark"
    ),
    # The chip decision: a bare board on a warm bench, the "brain" chosen
    # before the shell exists. Deliberately the OPPOSITE warmth of the
    # cash-flow cover — this is the making problem, early and undecided.
    # ⚠️ No numerals: no chip markings, no silkscreen text, no caliper readout.
    "solopreneur-vs-solo-founder": (
        "A close, low-angle still life on a dark scarred wooden workbench. Two "
        "smooth river stones lie flat side by side, one pale grey and freshly wet, "
        "the other dark slate and dry — same size, same shape, different histories. "
        "A single plain wooden stick rests between them, its surface bare and worn "
        "smooth. Warm amber lamplight rakes in from the upper left at a low angle, "
        "long soft shadows, glowing dust motes suspended in the beam, deep charcoal "
        "background falling away to black, shallow depth of field, "
        "photorealistic-illustrative, subtle film grain, 16:9 composition, quiet and "
        "considered, two identical things awaiting a choice, no people, no hands, "
        "no text, no lettering, no numerals, no logos, no watermark"
    ),
    "choosing-the-brain-of-a-physical-product": (
        "Cinematic close still life on a warm wooden workshop bench: a single "
        "small bare green-black circuit board lying flat, populated with a "
        "few blank unmarked chips and fine copper traces, no legible "
        "markings of any kind on any component. A brass-rimmed magnifying "
        "glass rests beside it at an angle, its lens catching a soft amber "
        "highlight. A scattering of loose electronic components — a handful "
        "of tiny capacitors, a coiled ribbon cable, two bare metal pins — "
        "sits just out of focus to the right. Warm amber lamplight rakes in "
        "from the upper left at a low angle, long soft shadows, glowing dust "
        "motes suspended in the beam, deep charcoal background falling away "
        "to black, shallow depth of field, photorealistic-illustrative, "
        "subtle film grain, 16:9 composition, quiet and considered, an "
        "object waiting for a decision, no people, no hands, no text, no "
        "no lettering, no numerals, no silkscreen printing, no printed words "
        "anywhere in the frame, no readable labels, no logos, no watermark"
    ),
    "saas-template-worth-paying-for": (
        "Cinematic still life on a warm wooden workshop bench: on the left, a "
        "neat factory kit of pre-cut wooden parts still held in its shrink "
        "wrap, every piece identical and machine-finished; on the right, a "
        "loose hand-cut stack of raw timber boards with visible grain, pencil "
        "marks and one rough sawn edge. The kit sits square and tidy, the "
        "hand-cut stack leans unevenly against it. Warm amber lamplight rakes "
        "in from the upper left at a low angle, long soft shadows, glowing "
        "dust motes suspended in the beam, deep charcoal background falling "
        "away to black, shallow depth of field, photorealistic-illustrative, "
        "subtle film grain, 16:9 composition, the clean kit and the rough "
        "material weighing against each other, no people, no hands, no text, "
        "no lettering, no numerals, no printed words anywhere in the frame, "
        "no readable labels, no logos, no watermark"
    ),
    "cost-of-not-buying-the-boilerplate": (
        "Cinematic still life on a warm wooden workbench: a heavy brass stopwatch "
        "lying face-up with its crystal catching the light, its crown wound and "
        "its hands stopped; beside it a long curl of pale paper receipt curling "
        "off the edge of the bench, and behind them a half-assembled clock "
        "mechanism with exposed brass gears, a loose spring and one small "
        "unscrewed plate resting flat. The stopwatch is complete and polished; "
        "the clock is open, its parts scattered in working order but unfinished. "
        "Warm amber lamplight rakes in from the upper left at a low angle, long "
        "soft shadows, glowing dust motes suspended in the beam, deep charcoal "
        "background falling away to black, shallow depth of field, "
        "photorealistic-illustrative, subtle film grain, 16:9 composition, the "
        "measured time and the unfinished work weighing against each other, "
        "no people, no hands, no text, no lettering, no numerals, no clock "
        "figures or dial markings, no printed words anywhere in the frame, "
        "no readable labels, no logos, no watermark"
    ),
}
