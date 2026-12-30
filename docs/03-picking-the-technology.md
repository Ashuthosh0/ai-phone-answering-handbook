# 3. Picking the technology

Under the bonnet, all phone agents look alike. A carrier brings in the call. Speech becomes text, a language model writes a reply, and the reply becomes speech. One more part decides whose turn it is. Your choice is whether to rent that line-up or put it together.

## Rent it or run it

**Rent: a hosted platform** such as Retell AI or Vapi.

- You can take a first call within hours.
- Your share of the upkeep is the prompt, the tools and the webhooks.
- Where data sits depends on what the vendor is willing to offer.
- It fits a single business with an ordinary number of calls.

**Run: an open-source framework** such as Pipecat or LiveKit Agents.

- A first call takes days.
- You look after everything above, and the servers and upgrades as well.
- Host it yourself and you control where the data sits.
- It fits heavy volume, tight data rules and unusual requirements.

Rent unless you have a reason not to. The reason should be a specific limit you have already run into. We describe [the three levels and the signs that you have outgrown one](https://hexpilotai.com/blog/three-levels-ai-voice-agents-build-vs-buy) in a separate article.

## The price of a minute

Several meters run at once, and the per-minute price adds them up. The figures below are US dollar list prices that anyone could see in November 2026. Vendors revise them often, so follow the link before you put a number in a budget.

| What you pay for | Listed price, per minute | Where we found it |
|---|---|---|
| Platform | Vapi 0.05, Retell 0.055 | [Vapi price page](https://vapi.ai/pricing), [Retell price page](https://www.retellai.com/pricing) |
| Language model | From 0.0077 to 0.0452, as estimated by Vapi | [Vapi price page](https://vapi.ai/pricing) |
| Synthetic voice | 0.015 for Retell's standard voices | [Retell price page](https://www.retellai.com/pricing) |
| Turning speech into text | 0.0048 for Deepgram Nova-3, streaming | [Deepgram price page](https://deepgram.com/pricing) |
| Incoming local call, US | 0.0085 | [Twilio price page](https://www.twilio.com/en-us/voice/pricing/us) |

People tend to forget three more:

1. **Your own hours.** When calls are few, the biggest running cost is reading transcripts and correcting the approved answers.
2. **Putting callers through.** The handover to staff is normally a second call, going out, and it is charged as one.
3. **Compliance extras.** HIPAA support was listed by Vapi at 2,000 a month. Retell let customers sign an agreement themselves and charged nothing more.

### A month in numbers (hypothetical)

Suppose a clinic handles 700 calls, 2.5 minutes each on average. That is 1,750 minutes.

| Item | Calculation | Amount |
|---|---|---|
| Cheaper set-up | 1,750 x 0.09 | 157.50 |
| Dearer set-up | 1,750 x 0.14 | 245.00 |
| Transcript review | Two hours at 25 | 50.00 |

So allow roughly 210 to 300 each month, with the initial build on top. The carrier barely shifts that figure. The model shifts it a lot. We go deeper in two articles: [India, priced in rupees](https://hexpilotai.com/blog/ai-voice-agent-pricing-india) and [the US, set against a full-time salary](https://hexpilotai.com/blog/ai-receptionist-cost-us).

## Settle it with five questions

1. **Who gets woken when it breaks?** With no engineer on call, rent.
2. **Is there a rule about where call data lives?** If it has to remain in one country or on your own machines, run a framework. The other option is a vendor who writes the region into your contract.
3. **Is this US health data?** Then consider only vendors willing to sign a [business associate agreement](https://hexpilotai.com/blog/hipaa-compliant-ai-receptionist-clinics).
4. **Can the platform give you numbers where your callers are?** Find out at the start. India catches many people out, and we explain why in [getting Indian numbers for a voice agent](https://hexpilotai.com/blog/indian-phone-numbers-ai-voice-agents-exotel-plivo).
5. **Would the saving pay for an engineer?** Shave 0.05 off each of 5,000 minutes and you keep 250 a month. Being on call costs more than that.

If you would like the features lined up in a table, read [Vapi against Retell against self-hosting](https://hexpilotai.com/blog/vapi-vs-retell-vs-self-hosted-voice-stack).

## Make it easy to leave

Four habits keep you free to move:

- **Numbers:** they stay in a carrier account you own, joined to the platform by SIP.
- **Text and tests:** your prompts, tool definitions and rehearsal calls live in your Git repository.
- **Bookings:** the logic runs behind an API of yours, not in a vendor's drag-and-drop flow.
- **Events:** whatever a vendor sends is translated into your own single format. See [the intake example](../examples/event_intake.py) for the idea.

Do all four and a new platform costs you one fresh configuration. The rest of the system stays put.

Continue to [speed and interruptions](04-speed-and-interruptions.md).
