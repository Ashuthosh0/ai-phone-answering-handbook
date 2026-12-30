# 2. Planning the conversation

Do this part with a pen, not a platform. You are going to write four short things: an opening line, a sheet of approved answers, a set of tasks, and the rules for passing a caller on.

## The opening line

Callers should learn three things before they share anything personal: which business this is, that an AI has answered, and that you record, if you do.

> "Good morning, Northside Dental. You're through to our AI assistant on a recorded line. What can I do for you?"

Aim for less than seven seconds. If it runs on, callers start speaking over it, and the part they miss is the disclosure.

In certain places the law requires disclosure. [Section 632 of California's Penal Code](https://law.justia.com/codes/california/code-pen/part-1/title-15/chapter-1-5/section-632/) says all parties must consent before a confidential call is recorded. In the EU, the AI Act includes transparency duties under [Article 50](https://artificialintelligenceact.eu/article/50/) on letting people know that they are dealing with an AI system. This is general information, not legal advice.

## Approved answers

Fill in the [approved answers form](../templates/approved-answers.md). It holds every statement the agent is permitted to make. A gap on the form means the agent does not know.

How long a fact stays true tells you where to put it:

- **Hardly ever changes**, such as your address, services or parking: on the form.
- **Shifts month to month**, such as holiday opening or price ranges: on the form, with a date when it lapses.
- **Shifts by the hour**, such as order status or open slots: a live lookup.
- **Differs for each caller**, such as the bookings they hold: a live lookup, once you have checked who they are.

Write a separate section for each branch. When two sites share one line reading "Saturday 9 to 1", somebody will sooner or later be told the wrong thing.

## Tasks, defined by their result

Keep the list of tasks short. For each, state what has to be true once the call is over.

Here is **taking a new booking**:

| Detail | Needed? | Check it by |
|---|---|---|
| Day and time | Yes | Repeating weekday, date and time |
| Service wanted | Yes | Matching it to the approved list |
| Caller's name | Yes | Asking how it is spelled, only when in doubt |
| Number to ring back | Yes | Repeating it a few digits at a time |
| Been before, or new | Yes | Taking their word for it |
| Why they are coming | No | Noting one sentence and asking nothing more |

Put one question in each turn. People respond to whatever came last, so if you ask for a name, a number and a preferred day together, expect to get one of the three.

You might also have the agent answer questions, note messages, move or cancel bookings, and relay urgent calls. Two or three tasks are plenty to begin with. Trades differ here. For a [law firm](https://hexpilotai.com/blog/law-firm-ai-intake-qualify-book-consults), intake has to cover deadlines and the details used to check for conflicts. For a [dentist](https://hexpilotai.com/industries/dental-clinics), it is emergencies and recalls.

## When to pass a caller on

Each rule needs something the system can recognise and something it then does. "Use your judgement" gives it neither.

| What happened | What the agent does | When staff do not pick up |
|---|---|---|
| Someone's life may be in danger | Says the emergency wording and goes no further | The same wording; never hold them in a queue |
| A second request for a human | Puts them through | Books a callback and gives a time |
| It has misunderstood twice | Says sorry and puts them through | Takes a number and books a callback |
| A complaint | Notes the details and does not argue | Books an urgent callback |
| The booking system returns an error | Stops booking and notes the details | Books a callback with the transcript attached |

Every hour of the week needs a named owner for those callbacks. Without one, you have only found a longer way to miss a call.

## Hard limits

The agent must never:

- claim to be a person when somebody asks
- tell one caller about another, even whether they are a customer or have a booking
- agree to a discount, or give a price the form does not contain
- hand out legal, financial or clinical advice (our page for [medical clinics](https://hexpilotai.com/industries/medical-clinics) shows where the boundary falls)
- accept a phone number as proof of who is speaking, since numbers can be shared or spoofed

That final limit starts to bite once you greet regulars by name. Read [how to recognise a returning caller without taking risks](https://hexpilotai.com/blog/ai-voice-agent-memory-returning-callers) for what you should save and what you should check.

## Callers who mix languages

Some models handle English well and Spanish well, yet stumble when one sentence contains both. If your callers switch midway, rehearse precisely that. Keep the approved answers in a single language and leave translation to the agent. Then ask a native speaker to listen to how it says numbers, addresses and the names of services. We have written about [Hindi and Hinglish testing](https://hexpilotai.com/blog/hindi-hinglish-ai-voice-agent-testing) and about [a line for Spanish and English](https://hexpilotai.com/blog/bilingual-spanish-ai-receptionist).

Continue to [picking the technology](03-picking-the-technology.md).
