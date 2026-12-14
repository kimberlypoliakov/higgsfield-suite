# Building an AI ad agency with Claude and Higgsfield: technique notes

Source course: `claude-higgsfield-ai-ad-agency` (12 lessons), Higgsfield Academy. Our own technique notes, written after studying the course; no prompts are copied from it. For the course itself see higgsfield.ai/academy.

Subject: a one-person AI video-ad agency, using roofing companies as the worked example. It covers niche research, the offer, connecting Claude to Higgsfield via MCP, a varied portfolio, client intake, outreach, an automated back office, a subscription, a QC gate, a sales site, a small qualified launch and an economics check. Every step comes with guardrails: verify claims, never fabricate, keep humans approving.

## 1. The 12 steps

1. **Find a niche that already spends on ads but has weak creative.**
2. **Shape an outcome-first offer.**
3. **Connect Claude and Higgsfield** with a custom MCP connector, so one conversation can research, write and generate.
4. **Build a portfolio of five different creative roles.**
5. **Design intake backward from the finished ad.**
6. **Write prospect-first outreach** with one proof link and an easy reply.
7. **Build the back office**: Claude Project instructions plus a narrowly scoped mail connector, with reply-triggered drafts.
8. **Turn delivery into a subscription** with creative memory.
9. **Add an automated QC comparison** that routes to a human.
10. **Build a five-block sales site** with one repeated call to action.
11. **Launch to 10–15 qualified prospects**, not a mass blast.
12. **Pressure-test the economics**: separate assumptions from observations, then decide go / revise / stop.

## 2. Generation setup

This course is about the business side; craft parameters belong to the other courses.

- **Connect from the official MCP page.** Copy the connector URL, add a custom connector in Claude, paste it and connect. Labels change, so always use the current setup page.
- **Permissions discipline.** A remote MCP server is a third party:
  - read the auth screens;
  - enable only the tools you need;
  - keep consequential actions behind approval;
  - test with disposable content first;
  - never grant broad "always allow".
- **Prove the round trip.** One short test generation must return something you can open (a file, URL or resolvable id). Save it with your setup notes.
- **Portfolio request shape.** Ask for five ads in different styles for the defined audience and offer, each with:
  - a hook in the first seconds;
  - a clear call to action at the end;
  - an explicit ban on invented testimonials.
- **Reusable prompt assets** cover each stage:
  - niche ranking with cited evidence;
  - a one-sentence thesis;
  - offer decisions;
  - intake;
  - outreach drafting;
  - the reply trigger;
  - the weekly refresh;
  - the QC audit;
  - the website brief;
  - prospecting;
  - a validation model.

## 3. Iteration

- **Evidence → small test → change one variable.** If a launch says "revise", change exactly one variable (niche, evidence, offer, message, price or delivery) and test again. Changing several at once teaches you nothing.
- **Creative memory.** Each weekly refresh checks which hooks and angles a client has already had, and avoids repeating them.

## 4. Business layer

### Niche
- Ask which businesses already spend on advertising but have poor creative. Popularity with other creators shows seller crowding, not buyer need.
- Have Claude rank niches by market growth, ability to pay, urgency and a visible creative gap, with cited evidence. Then verify it yourself.
- Never repeat an unsourced figure. Record a specific, dated weakness, not "bad creative".
- Write a one-sentence thesis: test [niche] because [evidence of spend], [a specific creative gap] and [an urgent outcome] are visible. If any clause is a guess, research more.

### Offer
- Sell the outcome (more booked work), not the deliverable (N videos). "Designed to" is honest; "will bring" needs evidence.
- Make five decisions:
  - **Result**: a named business outcome.
  - **Problem**: costly and already recognised.
  - **First-step risk**: a small, testable trial.
  - **Delivery**: a realistic time frame and contents.
  - **Next action**: one clear step.
- Audit each draft line. If a job lives only in your intentions, rewrite.
- Treat on-screen prices as examples. Price only after you know your costs, and give an honest reason for any intro discount. No fake scarcity or guarantees.

### Portfolio
- Five roles, not five variants:
  - a before-and-after transformation;
  - a funny but on-brand hook;
  - a clearly labelled fictional scenario (instead of a testimonial when no real customer exists);
  - problem-led;
  - premium positioning.
- Editorial review is mandatory. A synthetic speaker citing a specific loss with no real customer must be labelled as fiction or replaced.
- Two finalists in the same role → keep the clearer one and generate the missing role.
- Done means each clip gives a different reason to believe.

### Intake
- Build intake backward from the ad: which facts change the copy, visuals, offer or delivery.
- **Never let the model fill factual gaps** (phone numbers, prices, promotions, eligibility, logos).
- Give every fact two fields:
  - **Source**: client-supplied, dated public URL, stated inference, or missing.
  - **Approval**: unconfirmed, client-confirmed, approved, or flagged assumption.
- Public provenance is not client approval.
- What may stay provisional:
  - identity and location may stay provisional from a dated URL;
  - contact details, prices, promotions, disclaimers and brand assets → stop and ask;
  - audience and creative angle may be marked assumptions.
- The profile exists before any generation.

### Outreach
- Put the prospect in the subject (company and city).
- Include exactly one relevant proof link.
- Ask for a low-friction reply (reply to get a free sample) instead of a call.
- Open with one true, verifiable observation about their current ads.
- Meet the recipient's local email rules:
  - accurate sender;
  - ad disclosure;
  - postal address;
  - working opt-out;
  - suppression list;
  - a recorded source for the opening line.
- A named human approves each message in the first batch.

### Back office
- Write the manual work down: read replies → collect facts → prepare requests → review → deliver.
- **Project instructions** hold the niche, offer, profile fields, creative rules and approval gates. To test them, a fresh chat in the project should summarise these correctly.
- **The mail connector** has narrow permissions, and sending stays behind approval.
- **On the agreed reply signal:**
  - draft the intake response for approval;
  - store public facts as provisional, with URL and date;
  - prepare the sample only once claim-critical fields are confirmed.
- Test with a fake reply. Automation removes routing work, not responsibility.

### Subscription
- The promise has five parts: cadence, volume, creative memory, approver, and the learning signal that informs the next round.
- A weekly instruction produces a few fresh variations per active client, avoiding used angles, plus draft delivery emails, all gated by review.
- Before quoting, model generation costs, review time, fees, refunds and reviewer capacity.

### QC gate
- At scale a human misses wrong details. Automate the comparison, never the approval.
- Check each ad against the client-approved profile:
  - identity and service area;
  - contact details;
  - offer and claims;
  - disclaimers and brand rules;
  - format and call to action.
- Return "ready for human review" only on a full match.
- On a failure, quote the exact frame or line and the conflicting field. Never repair, approve or send silently.
- Test both a passing and a failing ad.

### Sales site
- Five blocks answer five buyer questions:
  - **Hero**: what is it, is it for me, and the honest reason for the intro price.
  - **Work**: playable portfolio.
  - **Process.**
  - **Benefits**: evidence-backed only.
  - **FAQ**: real objections.
- The same free-sample call to action follows every block.
- Audit a generated site against its brief. Generators drift: a changed call to action, a synthetic clip labelled as a testimonial.
- Test the whole funnel:
  - videos play to the end;
  - every call to action works;
  - a test submission appears exactly once;
  - the admin area is protected;
  - the phone layout holds;
  - invalid input is rejected without leaking data.

### Qualified launch
- 10–15 companies with a current, visible reason to want better video. Record the evidence URL, the date and the exact gap.
- Each recipient gets their own reason, not a swapped city name. Verify every row Claude finds.
- Define funnel metrics with formulas:
  - delivery rate;
  - qualified reply rate;
  - sample rate;
  - paid conversion.
- Keep a launch log. Reply rate alone never justifies scaling.

### Economics
- Revenue showcase maths is arithmetic on unproven assumptions. The first batch exists to test them.
- Label every number as assumption or observation. Leave a metric blank until its observation window can support it.
- A one-month validation model with conservative, base and optimistic cases. Nothing is presented as guaranteed.
- A rule written in advance:
  - **Go**: a paid conversion, with cost, margin and review time inside limits.
  - **Revise**: some demand but a threshold missed → change one variable and retest small.
  - **Stop**: no qualified demand, or unacceptable economics.

## 5. Delivery

QC packet → named human approver → delivery email → launch log. Drafts and schedules are never approval.

## 6. Numbers and rules

- 5 portfolio roles.
- A first batch of 10–15 prospects.
- A few variations per client per week.
- 4 funnel metrics.
- 3 economic cases.
- 1 variable per revision.
- Course figures are illustrative inputs only, never market prices.
- **Do:**
  - demand and check sources;
  - write the one-sentence thesis;
  - keep source and approval on every fact;
  - use one proof link;
  - test both QC outcomes;
  - pre-register metrics and the decision rule.
- **Don't:**
  - fabricate testimonials, urgency or guarantees;
  - let a model infer contact details or prices;
  - grant broad MCP permissions;
  - ship an unaudited site;
  - scale on reply rate alone.

## Key takeaways

1. Pick a niche with existing spend and visibly weak creative, and prove both with dated evidence.
2. Sell an outcome built from five honest decisions.
3. Connect Higgsfield via MCP with minimal permissions, and trust it only after a playable test.
4. A portfolio is five different reasons to believe.
5. Intake is a fact profile with source and approval per fact. The model never invents facts.
6. Outreach: prospect-first subject, one observation, one proof link, an easy reply, human-approved.
7. The back office is a Claude Project plus a narrow mail connector with reply-triggered drafts.
8. A subscription is a measurable promise priced against real costs.
9. QC is an automated comparison that never approves or sends.
10. Launch small, log everything, and apply a pre-written go / revise / stop rule.
