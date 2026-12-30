# 6. Rehearsal and rollout

You have a demo, so you know it can succeed. Rehearsal shows you the conditions under which it fails.

## Choose the callers

Leave the builder out. Builders speak clearly and already know the right words. Pick three other people: whoever answers your phone now, a complete newcomer to the project, and somebody who enjoys breaking things.

Between them they should cover three or more pairings of device and network. Use two mobile networks and add an internet phone or a landline. Make one of the calls from a noisy street or a car on the move.

## Work through the script

There are 20 calls in [templates/rehearsal-calls.csv](../templates/rehearsal-calls.csv). Each says what the caller should do and what earns a pass. Record them all. There are only two grades, so if you are tempted to write "nearly", write fail and explain why.

Changed the voice, the model, the prompt or the layout of the approved answers? Do all of them again. A minor edit in one place can upset something far away.

## Pull the plugs

Use a test environment. Disable one dependency, ring in, restore it, and move to the next. This is what should happen:

- **The entire platform is down:** the carrier diverts to a working number.
- **The language model is down:** a recorded message plays, then voicemail or a person.
- **The calendar is down:** the agent says sorry and offers to note the details.
- **The CRM is down:** the caller notices nothing, since the update is retried afterwards.
- **Staff do not answer a transfer:** the agent promises a callback and says when.

People skip the first of these more than any other. Configure that divert with your carrier. A rule stored on the platform is no use when the platform is what failed.

## Open the door slowly

1. **Your own staff ring in.** Continue once all 20 calls pass.
2. **Overflow, picked up after four rings.** Continue after two good weeks.
3. **Overflow plus out-of-hours calls.** Continue after two good weeks.
4. **Everything, with staff ready to take over.** Hold this for two good weeks too.

Define "good" on paper beforehand. You might require that under 1 booking in 100 is wrong, that no trigger was missed, that every call carried the disclosure, and that the [p95 gap](https://hexpilotai.com/blog/ai-voice-agent-latency-budget) stayed below 1.5 s. Fall short and you remain at that stage.

There is no shame in settling at stage 3, and plenty of businesses choose to. People take daytime calls while the agent covers rushes and nights. You would then have something near the mixed arrangement in [choosing between AI and a human answering service](https://hexpilotai.com/blog/ai-vs-human-answering-service).

## Your first month

For the first two weeks, sit down **each day** with the transcripts of calls that were transferred, were abandoned, or finished with no outcome. Read all of them.

From then on, do it **each week**. Take every complaint plus 20 calls picked at random. Sort the faults you find:

| Fault | Remedy |
|---|---|
| The agent lacked a fact | Put it in the approved answers and move the version on |
| It heard a word wrongly | Add the name or term to its vocabulary |
| It passed the caller on wrongly | Write that trigger again |
| It was correct but clumsy | Edit the prompt and repeat the full rehearsal |

Track these figures as well:

- how calls ended: booked, transferred, message left or abandoned
- transfers that rang out
- bookings the calendar failed to save
- p95 for the reply gap, separately for turns that needed a lookup and turns that did not
- callbacks made by the time promised

The software has no say in that last figure, only your team does. It is frequently what makes callers content or cross.

## Signing it off

Give the [go-live sign-off](../templates/go-live-signoff.md) to a colleague who did not build the agent, and let them do the ticking. For a second opinion, there is a longer [release checklist for AI receptionists](https://hexpilotai.com/blog/ai-receptionist-production-checklist) on our site. If you are a clinic in the US, read [what HIPAA asks of an AI receptionist](https://hexpilotai.com/blog/hipaa-compliant-ai-receptionist-clinics) too.

Return to [the list of chapters](../README.md#whats-inside).
