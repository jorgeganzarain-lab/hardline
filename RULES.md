# Rules and where they come from

Each Hardline rule is a structure check, written in my own words. Below each one are moments
from [The Growth Podcast with Aakash Gupta](https://www.news.aakashg.com) where guests describe
the practice in their own work. Every quote is word for word, and its link starts the video just before it.

> Guests describe these practices; none reviewed or endorses Hardline. Where a rule goes
> beyond what anyone said on the podcast, I say so.

## R1 · Non-goals

**Blocks:** PRD has no non-goals section (or it is empty).  
**Fix it asks for:** Add a '## Non-goals' section with at least one thing this release will not do.

- Itamar Gilad, 2024-10-01, [00:41:24](https://www.youtube.com/watch?v=FOow1L7jkmA&t=2484s): "They explained the goals and the non-goals."
- Pavneet Singh Ahluwalia, 2026-09-14, [00:32:49](https://www.youtube.com/watch?v=8TgxUPSuvNQ&t=1969s): "goals and non-goals. This is important for scope creep"

## R2 · Success metric

**Blocks:** PRD has no success metric with a target.  
**Fix it asks for:** Add a '## Success metric' section: the primary metric, its baseline and the target (for example 'weekly activation from 22% to 30% by Q2').

- Hila Qu, 2024-10-15, [00:08:31](https://www.youtube.com/watch?v=AdSoYYPPfNc&t=511s): "Building growth models start from you want to define success."
- Ankur Goyal, 2026-03-20, [00:07:39](https://www.youtube.com/watch?v=71qvIkO9d_A&t=459s): "a spec that is meant to communicate how you should build something and what maybe the success criteria are for the product working"
- Jiaona Zhang, 2026-06-24, [01:05:02](https://www.youtube.com/watch?v=qsDX0PMKcaE&t=3902s): "what success looks like and therefore you actually know you've hit your target"
- Aakash Gupta (host), 2026-06-03, [00:15:32](https://www.youtube.com/watch?v=j1IOG8WoW1A&t=932s): "what your success metrics and your guardrails are"

## R3 · Evals for AI features

**Blocks:** AI feature PRD has no evals section.  
**Fix it asks for:** Add a '## Evals' section: what you'll measure, the pass bar, and the test set.

- Ankur Goyal, 2026-03-20, [00:07:49](https://www.youtube.com/watch?v=71qvIkO9d_A&t=469s): "the modern PRD is an eval"
- Jake Brill, 2025-08-24, [00:24:30](https://www.youtube.com/watch?v=j4gdMHYfHaE&t=1470s): "complementary to the PRD or spec"
- Aman Khan, 2025-06-15, [01:47:10](https://www.youtube.com/watch?v=Ej4pBDaHspk&t=6430s): "what if evals were your requirements"

## R4 · Assumptions before building

**Blocks:** PRD has no list of assumptions or hypotheses.  
**Fix it asks for:** Add a '## Assumptions' section listing what must be true for this to work, and how you'll test the riskiest one.

- Ed Biden, 2024-09-24, [01:11:17](https://www.youtube.com/watch?v=tsHip4IKtoU&t=4277s): "You write your hypothesis of what is the answer"
- Mark Pincus, 2026-10-26, [00:41:06](https://www.youtube.com/watch?v=G1uZZG6s7cc&t=2466s): "test our early assumptions. Before we commit to building the product."
- Andy Carroll, 2025-05-16, [00:57:21](https://www.youtube.com/watch?v=oLmHdymHHg0&t=3441s): "I'm going to go out with a hypothesis"

## R5 · No TBD once a PRD is marked ready

**Blocks:** TBD in a PRD marked ready.  
**Fix it asks for:** Resolve each TBD, or set 'status: draft' until it is resolved.

- Itamar Gilad, 2024-10-01, [00:41:29](https://www.youtube.com/watch?v=FOow1L7jkmA&t=2489s): "full of TBDs"

*Gilad describes early PRDs full of TBDs while discovery is still going on. That supports allowing TBDs in a draft. Blocking them once a PRD is marked ready is my own design.*

## R6 · Don't finish with a red PRD

**Blocks:** A PRD you touched in this session still fails Hardline.  
**Fix it asks for:** Run 'hardline check' on it and fix what it reports before saying you're done.

No podcast moment behind this one: it's a mechanical rule of my own. The quotes in the
README explain why it exists.

---

Quotes from [The Growth Podcast with Aakash Gupta](https://www.news.aakashg.com), from the
public transcript archive at https://github.com/aakashg/growth-podcast-transcripts.
Check any of them: `python3 tools/moments.py verify --clone <your clone>`.

