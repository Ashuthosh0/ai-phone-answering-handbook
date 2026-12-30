# AI Phone Answering Handbook

Putting an AI receptionist on your business line: how to decide, plan, build, rehearse and look after it. Two readers were in mind. One owns a business and wonders whether an AI voice agent would help. The other is a developer whose demo works, and who now needs it to cope with the public. No vendor is favoured. You also get runnable code, a form for approved answers, a set of rehearsal calls and a sign-off list.

[HexPilot AI](https://hexpilotai.com) maintains this handbook and builds [phone agents for clinics, home services and other businesses that live by the phone](https://hexpilotai.com/solutions/ai-receptionist-inbound-voice-agent).

## Should you read on?

Look for these three signs. You want all of them before you build.

- **The losses are countable.** Get a month of call records first. Everything else waits for that.
- **The requests are ordinary.** Most lost callers wanted to book, check your hours, hear a rough price or leave word for someone.
- **Somebody can take the hard ones.** Urgent, delicate and odd calls need a human destination.

Five missed calls a month? Record a clearer voicemail greeting and get into the habit of ringing back. A hundred? This handbook is for you.

## What's inside

1. [Is it worth it?](docs/01-is-it-worth-it.md) Count the calls you lose and put a figure on them.
2. [Planning the conversation](docs/02-planning-the-conversation.md) Decide what the agent says, asks, declines and passes on.
3. [Picking the technology](docs/03-picking-the-technology.md) Rent a platform or run your own, with the price of a minute.
4. [Speed and interruptions](docs/04-speed-and-interruptions.md) Find the source of the delay and the first thing to change.
5. [Events and appointments](docs/05-events-and-appointments.md) Stop double bookings and records that vanish.
6. [Rehearsal and rollout](docs/06-rehearsal-and-rollout.md) Know when the public can safely be let in.

Ready-made files:

- [Approved answers](templates/approved-answers.md): the complete list of facts your agent is allowed to give
- [Go-live sign-off](templates/go-live-signoff.md): every item ticked before the first real call
- [Rehearsal calls](templates/rehearsal-calls.csv): a script of 20 calls, each with its own pass mark
- [Event intake](examples/event_intake.py): Python that checks signatures and drops repeats, no packages to install
- [Reply speed](examples/reply_speed.py): turns your logs into p50 and p95 for every stage

## Where callers trip up

| What callers notice | What caused it | Do this instead |
|---|---|---|
| Any surprise fault reaches every one of them | The agent took all calls on its first day | Begin with overflow, add after-hours, finish with everything |
| Replies drag and prices are out of date | The whole price list sits in the prompt | Fetch a price when somebody asks |
| Being passed to staff seems random | The instruction was "transfer when appropriate" | Write each trigger down with its action |
| It breaks up on poor mobile reception | Every test was made on office Wi-Fi | Try three or more carriers and types of line |
| Nothing but silence | Nobody planned for an outage | Have the carrier divert to voicemail or a person |

## The route a call takes

```mermaid
flowchart LR
  A[Person rings] --> B[Phone carrier]
  B --> C[AI agent]
  C --> D{Type of request}
  D -->|On the answer sheet| E[Give the approved answer]
  D -->|Appointment| F[Look up free times, write the entry]
  D -->|Serious or delicate| G[Put through to staff]
  D -->|Not covered| H[Note details, say when we will ring]
  F --> I[Repeat it aloud, then update CRM and text]
  G -->|Rings out| H
```

Start your design with the two awkward branches: the agent has no answer, or the colleague it rings does not answer. Those matter most.

## Seven working principles

1. Keep facts in **one document with version numbers**. Do not sprinkle them across a prompt.
2. If a detail can change within the hour, **look it up live**. Free slots never belong in a prompt.
3. The calendar confirms first. **Only then may the agent say "booked".**
4. Assume **each webhook will be delivered a second time**, and make sure that does no damage.
5. Averages flatter. **Rate your speed on the slow turns**, which is what p95 shows.
6. **Admit to being an AI, and mention any recording,** before callers give details away.
7. **Put one person's name on the weekly transcript review.** Standards slip unseen when nobody has the job.

## More to read

Costs and decisions:

- [The sums behind missed calls at a clinic](https://hexpilotai.com/blog/missed-calls-cost-clinics-ai-receptionist)
- [An itemised look at US pricing](https://hexpilotai.com/blog/ai-receptionist-cost-us)
- [What Indian voice agents cost per minute in rupees](https://hexpilotai.com/blog/ai-voice-agent-pricing-india)
- [Three tiers of voice agent, and whether to build or buy](https://hexpilotai.com/blog/three-levels-ai-voice-agents-build-vs-buy)

Languages and front desks:

- [Running an Indian clinic's desk across phone, WhatsApp and diary](https://hexpilotai.com/blog/clinic-front-desk-automation-india)
- [Serving Spanish and English speakers from a single number](https://hexpilotai.com/blog/bilingual-spanish-ai-receptionist)
- [Checking an agent that speaks Hindi and Hinglish](https://hexpilotai.com/blog/hindi-hinglish-ai-voice-agent-testing)

Reference:

- [Voice, messaging and compliance words explained](https://hexpilotai.com/glossary)
- The two leading open-source frameworks: [LiveKit Agents](https://docs.livekit.io/agents/) and [Pipecat](https://docs.pipecat.ai/)
- Two platforms that host it for you: [Vapi](https://docs.vapi.ai/) and [Retell AI](https://docs.retellai.com/)

Pages for particular trades: [dentists](https://hexpilotai.com/industries/dental-clinics), [doctors' clinics](https://hexpilotai.com/industries/medical-clinics), [heating and cooling](https://hexpilotai.com/industries/hvac), [plumbers and roofers](https://hexpilotai.com/industries/plumbing-roofing), [solicitors and attorneys](https://hexpilotai.com/industries/law-firms), [property](https://hexpilotai.com/industries/real-estate), [places to eat](https://hexpilotai.com/industries/restaurants), [hair and beauty](https://hexpilotai.com/industries/salons-spas).

## Who maintains this

HexPilot AI is based in India and does automation work for teams around the world. These pages grew out of our own working checklists. You do not need to hire us to use any of them. If a hand would be useful, [describe your phone set-up to us](https://hexpilotai.com/contact).

## Spotted a mistake?

Please open an issue and link to your source. Changed prices and changed defaults are the most useful reports. We last checked vendor pricing and behaviour in November 2026.

## Licence

Code is under MIT. Words and templates are under CC BY 4.0. Full terms are in [LICENSE.md](LICENSE.md).
