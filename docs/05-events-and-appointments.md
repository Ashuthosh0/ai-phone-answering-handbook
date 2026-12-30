# 5. Events and appointments

Callers hear only half the job. Behind it, whatever they agreed has to show up in each of your systems, and show up one time only.

## Five steps for an incoming event

| Order | Do | Because |
|---|---|---|
| 1 | Check the signature on the body exactly as received | Reading JSON and writing it out again alters the bytes, so the check fails |
| 2 | Turn away old timestamps | Otherwise a captured request could be sent again later |
| 3 | Save the event under a unique key | A repeat then has nowhere to go |
| 4 | Answer 200 at once | The vendor is waiting |
| 5 | Do the work from a queue | It can take as long as it needs |

Algorithms and header names vary by vendor. Work from the official page and copy it exactly: [Twilio](https://www.twilio.com/docs/usage/webhooks/webhooks-security), [Vapi](https://docs.vapi.ai/server-url/server-authentication) or [Retell](https://docs.retellai.com/features/secure-webhook).

Being slow is what breeds repeats. Take Retell: its [webhook page](https://docs.retellai.com/features/webhook-overview) gives you 10 seconds, then makes up to three retries. So a handler that waits on a sluggish CRM before answering can turn one booking into two.

## Let the database refuse repeats

Join the event type to the call ID, giving something like `call_ended:c_1042`. Make that the unique key, and the second insert is rejected. Looking first and inserting afterwards is unsafe. When two copies land at once, each looks, each finds nothing, and both go in.

You can see this working in [event_intake.py](../examples/event_intake.py), which relies on a SQLite primary key. It tests itself:

```bash
python examples/event_intake.py
```

The file is for learning from. Its HMAC scheme is a generic one, so put your vendor's own check in its place before you deploy it.

## The same sequence for each appointment

1. **Look for free times, live.** If that fails, offer to ring back.
2. **Repeat the service, weekday, date and time.** If anything is wrong, fix it and repeat again.
3. **Write the calendar entry.** If that fails, the word "booked" is off limits. Raise a task.
4. **Tell the caller they are booked.**
5. **Update the CRM.** If that fails, keep trying in the background.
6. **Send an email or text.** If that fails, keep trying in the background.

Trust the calendar over every other system. A late step 5 or 6 does callers no harm, but a late step 3 does. Where step 5 keeps going wrong, suspect the CRM, and begin with [tidying up the sales pipeline](https://hexpilotai.com/solutions/crm-pipeline-automation).

Step 1 only looks. It holds nothing, and another caller may be after the same slot that very minute. So step 3 needs a graceful way to fail: "Ah, someone has just taken that. 11:15 is still free."

## Getting dates right

- When somebody asks for a date that does not exist, turn it down and suggest the closest one that does.
- Pair every date with its weekday. A caller expecting Wednesday will spot the problem in "Tuesday the 14th".
- Save times in UTC alongside a named zone like `Europe/London`. A bare offset breaks when the clocks go forward or back.
- Leave conversion until the moment you show or say a time.
- Settle on a meaning for "next Friday". Then confirm the date in full anyway.

## How long to keep things

- **Event keys** stop repeats. Hold them beyond the vendor's retry period, so think days rather than minutes.
- **The summary and outcome** are for your staff. Keep them for the life of the customer record.
- **The transcript** is for checking quality. Put a limit on it, 90 days for instance.
- **The recording** helps with quality and disputes. Pick the shortest time you are able to justify.
- **The version of the approved answers** shows why the agent said what it said. File it with the summary.

Use these as a first draft. Any rule that governs your sector takes priority. For India the DPDP Act is one of them, and we cover it in [TRAI, DLT and DPDP in one guide](https://hexpilotai.com/blog/trai-dlt-dpdp-compliance-ai-calls-sms-whatsapp).

Before you text confirmations to US numbers, complete [A2P 10DLC registration](https://hexpilotai.com/blog/a2p-10dlc-sms-registration-ai-agents). Carriers may block your messages if you have not.

Would you sooner draw it than code it? Follow [this n8n build, which starts at a webhook and ends with a booking](https://hexpilotai.com/blog/first-n8n-ai-agent-workflow).

Continue to [rehearsal and rollout](06-rehearsal-and-rollout.md).
