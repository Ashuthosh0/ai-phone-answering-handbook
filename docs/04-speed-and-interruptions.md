# 4. Speed and interruptions

Callers will let a clumsy sentence go. A silent line is different. They say "hello?", the agent breaks off to listen, and the conversation comes apart. If words like barge-in or endpointing are new to you, our [glossary](https://hexpilotai.com/glossary) explains them.

## The number that matters

Take the moment the caller falls quiet and the moment the agent becomes audible, both as heard down the phone. The time between them is the **reply gap**.

Sensible goals for an engineering team:

- **p50, an ordinary turn:** 800 ms to 1 s
- **p95, which 1 turn in 20 exceeds:** less than 1.5 s
- **Falling silent once interrupted:** 200 to 300 ms

Treat these as working goals. No study produced them. Human conversation is quicker still: [research covering ten languages](https://www.pnas.org/doi/10.1073/pnas.0903616106) put the average gap at roughly 200 ms. Phone agents cannot reliably keep up with that.

## How one second gets spent

| Part of the turn | Share of a 1 s turn | What usually goes wrong |
|---|---|---|
| Noticing that the caller is done | 200 to 350 ms | A fixed timer waits through too much silence |
| Finishing the transcript | 50 to 150 ms | Transcription is not streamed |
| Model begins to answer | 250 to 400 ms | The model is too big or the prompt too long |
| Voice begins to speak | 90 to 200 ms | It holds back until the sentence is complete |
| Carrier and network | 100 to 200 ms | Services sit in different regions |

For more detail, including the defaults vendors ship with, see [where the milliseconds go in a voice agent](https://hexpilotai.com/blog/ai-voice-agent-latency-budget).

## Take your own readings

Write out one JSON object for every turn. Use the same clock throughout, in milliseconds:

```json
{"call":"c1","turn":3,"lookup":false,"caller_stopped":1000,"turn_closed":1290,"text_ready":1350,"model_started":1680,"voice_started":1800,"sound_sent":1845}
```

Feed the file to [reply_speed.py](../examples/reply_speed.py):

```bash
python examples/reply_speed.py turns.jsonl
```

You get p50 and p95 stage by stage. Turns that needed a lookup are reported on their own, since fetching from a calendar is slower and behaves differently. Leave out the filename and the script shows made-up figures instead.

Your logs cannot see the phone network. So make a stereo recording each week, open it in an audio editor and measure several gaps by eye. Whatever exceeds the logged figure belongs to the carrier.

## What to change, in sequence

1. **How it detects the end of a turn.** You only have to alter a setting, not move platform. If semantic detection is available, turn it on. Defaults are published by [LiveKit](https://docs.livekit.io/agents/logic/turns/) and [Vapi](https://docs.vapi.ai/customization/speech-configuration).
2. **The size of the prompt.** Take out branch details and price lists, and look them up.
3. **The size of the model.** You do not need the biggest one to confirm a name.
4. **Where things run.** Keep the carrier close to callers and all the services close to the carrier. In India, this depends partly on [who can supply a local number](https://hexpilotai.com/blog/indian-phone-numbers-ai-voice-agents-exotel-plivo).
5. **Streaming throughout.** Confirm it for each stage. A single stage that waits will mask improvements everywhere else.

Make one change, then look at p95 across a few hundred turns. With fewer than that, the figure swings about.

## When a lookup is slow

Certain systems need two seconds, and nothing you do will alter that. Have the agent talk while the request runs: "I'm just checking Thursday for you." Be brief, be truthful, and do not use the same line every time. Past four seconds or so, let the caller know again. Should the lookup fail, offer to ring them back.

## When the caller cuts in

- Real speech should silence the agent fast.
- A cough or an "mm-hm" should not. Set a minimum word count if your platform has one.
- Trim the conversation history to the words that reached the caller. If you do not, the agent will assume it delivered information nobody heard.
- Try it on speakerphone. The agent may pick up its own voice and cut itself off.

## You cannot have both

An agent that replies sooner also interrupts more. Think of a caller reading a booking or card number in groups. Each pause looks like the end to an impatient agent. Allow more time when you are collecting digits, and less when the answer is yes or no.

Platforms differ in how much they let you adjust. The settings each one offers are listed in [our Vapi, Retell and LiveKit comparison](https://hexpilotai.com/blog/vapi-vs-retell-vs-self-hosted-voice-stack).

Continue to [events and appointments](05-events-and-appointments.md).
