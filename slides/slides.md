---
theme: default
title: Getting Your Dusty Ideas Off the Ground to POC in 1 Hour
info: Malaysian tech-community talk with an offline local AI demonstration
author: Speaker name
colorSchema: dark
fonts:
  sans: Inter
  mono: JetBrains Mono
  provider: none
  local: Inter,JetBrains Mono
highlighter: shiki
lineNumbers: false
transition: none
mdc: true
drawings:
  enabled: false
mermaid:
  theme: dark
  themeVariables:
    primaryColor: '#1E293B'
    primaryTextColor: '#F1F5F9'
    primaryBorderColor: '#38BDF8'
    lineColor: '#38BDF8'
    background: '#0F172A'
class: title
---

<div class="eyebrow">45-minute community tech talk · Malaysia</div>
<img class="art" src="/images/launch-grid.svg" alt="Geometric launch trajectory" />

# Getting Your Dusty Ideas Off the Ground to POC in 1 Hour

<p class="subtitle">Techniques for keeping data on-premise and making AI systems auditable and compliant.</p>
<p class="caption">Dr. Rizal Mohd Nor · NEFMalaysia / ImpactTech2026</p>

<!--
[Target: 1.5 mins | 00:00–01:30]

Assalamualaikum and hello, everyone. Imagine you’ve just paid RM120 at a clinic. You get back to work, open the claims form, and there’s one thing you want to know. “How much can I claim?” Somewhere in the staff handbook there’s a perfectly good answer. How many of us would still message someone in HR?

[Give people a moment to smile or put a hand up.]

That’s the size of idea I want to take off the shelf today. We’ll give an assistant a few pages of fictional company policy, ask it that question, then turn off the internet and see what we can still do. As we go, keep one question from your own workplace in mind.

The hour in the title starts once the software and model are on the laptop. What we can build in that hour is something small enough to take to a colleague and ask, “Would you trust this answer? What would you want to check?”

Transition: Imagine taking that idea to your first review meeting.
-->

---

<div class="eyebrow">The dusty idea pattern</div>

# A useful idea stalls at the boundary

<div class="split"><div><p>“Can we ask AI about our internal policies?”</p><p class="risk">“Where does the data go?”</p><p class="muted">An unanswered architecture question becomes a blocked experiment.</p></div><img src="/images/dusty-idea.svg" alt="Idea blocked in review and placed on a shelf" /></div>

<!--
[Target: 1.5 mins | 01:30–03:00]

You walk in with a working chat screen. Someone from HR asks the clinic question. A sentence appears. Then someone from security asks, “When I press Send, who gets to see what I typed?”

[Look up and give the room a few seconds to answer.]

It’s a fair question. All we’ve shown them is what comes back. They can’t see whether the handbook went to a service overseas, whether the model saw an employee number, or whether there’s now a copy sitting in a log. I’d find it hard to say yes on the strength of that screen alone.

Now imagine turning the laptop around and showing the exact text the model received. The reviewer can point to a field and say, “Why does it need that?” That’s a conversation we can actually finish.

Transition: Meanwhile, the colleague with the receipt is still waiting for a reply.
-->

---

<div class="eyebrow">The shadow AI trap</div>

# Work continues through an unsafe shortcut

<div class="split"><img src="/images/shadow-ai-leak.svg" alt="Customer record crossing into a public chatbot" /><div><p class="risk">Customer records → public chatbot</p><p><code>900101-14-5555</code></p><p class="caption">Synthetic example. Give staff an approved, useful path.</p></div></div>

<!--
[Target: 2 mins | 03:00–05:00]

It’s nearly lunchtime. Someone wants to help, so they copy the employee’s message into a chatbot that’s already open in their browser. They only wanted help wording the reply. But look at what went across with the question.

[Point at the sample MyKad. Ask which pieces of the message are actually needed to look up a cap.]

We need to know it was an outpatient visit and that it cost RM120. We can look up the rule without knowing who went to the clinic. That’s an easy win. The harder case is a note that mentions someone’s diagnosis or names the only person in a small department. A pattern matcher can miss both.

If we want staff to use the approved route, it has to answer that ordinary lunchtime question conveniently. Making the assistant local gives us somewhere to start.

Transition: Now suppose that message has already gone to the wrong place. Who gets the call?
-->

---
---

<div class="eyebrow">PDPA Amendment Act 2024</div>

# Accountability belongs in the design

<div class="big">RM1,000,000</div>
<p>Section 5(2) maximum fine; up to three years’ imprisonment, or both.</p>
<div class="grid2"><div class="card"><h2>DPO</h2><p>Appointment conditions apply.</p></div><div class="card"><h2>Breach notification</h2><p>Build an escalation path.</p></div></div>
<div class="source">Sources: <a href="https://pdp.gov.my/wp-content/uploads/2024/10/Act-A1727.pdf">Act A1727, ss.4–6</a> · <a href="https://www.pdp.gov.my/soalan-lazim/">Commissioner FAQ</a></div>

<!--
[Target: 2 mins | 05:00–07:00]

Picture being the person who receives that call. The first things you’d want to know are quite ordinary. What was in the message? Where did it go? Is there a copy we can still access? Those questions are much easier to answer if somebody thought about them while building the tool.

[Point briefly to the figure, then to the two boxes below it.]

The million ringgit on the slide is the maximum fine for the offence covered by section 5(2) of the PDPA. The amendment also provides for up to three years in prison, or both. That figure belongs to that particular provision.

For our little assistant, I’d start by naming the person staff should contact if information is exposed. The organisation can check whether the Data Protection Officer appointment conditions apply and who handles breach notification. We can then show that person what our system keeps, and agree how long they need it.

Transition: There’s another responsibility question hiding in our clinic example. Who decides whether the employee gets paid?
-->

---
---

<div class="eyebrow">Automated decisions & AI governance</div>

# Make responsibility visible

<div class="grid3"><div class="card"><h2>AIGE 2024</h2><p>Voluntary governance baseline.</p></div><div class="card"><h2>ADMP guidance</h2><p>Engage the DPO early.</p></div><div class="card"><h2>Proposed AI Bill</h2><p>Roles, risk and incident reporting.</p></div></div>
<p class="callout">Developer and deployer responsibilities need named owners.</p>
<div class="source">Sources: <a href="https://pdp.gov.my/wp-content/uploads/2026/04/Automated-Decision-Making-And-Profiling-Guideline-ADMP.pdf">JPDP ADMP guideline</a> · <a href="https://www.ai.gov.my/faq/ai-governance-policy/">National AI Office</a> · source ledger</div>

<!--
[Target: 2 mins | 07:00–09:00]

Listen to these two replies. “Our policy allows up to RM80 for this visit.” Now try this one. “Your claim has been approved for RM80.” If you were the employee, which one would you take as a promise?

[Pause after the second reply.]

Only a few words changed. Yet the second reply sounds like someone has reviewed your receipt and made a decision. That’s why I’d bring the person who runs claims into the design discussion early. I’d ask them who can correct an answer, who can authorise payment, and what happens if the employee disagrees.

The three cards have different roles. AIGE gives voluntary guidance on responsible AI. The Commissioner’s guidance on automated decisions and profiling calls for early DPO involvement, beginning with an impact assessment. The proposed AI Governance Bill raises questions about roles and risk while its wording can still change. For this demo, we can already make one clear choice. HR keeps the authority to decide.

Transition: Sometimes a reviewer will also ask how long the records have to be kept.
-->

---
---

<div class="eyebrow">Cyber Security Act 2024 · scope matters</div>

# Match the obligation to the actor

<div class="grid2"><div class="card"><h2>Designated NCII entities</h2><p>Risk assessments and audits.</p></div><div class="card"><div class="big" style="font-size:58px">6 years</div><p>Licensees’ service engagement records, section 32.</p></div></div>
<p class="caption">Confirm designation, sector requirements and retention with your security owner.</p>
<div class="source">Sources: <a href="https://www.nacsa.gov.my/act854.php">NACSA, Act 854</a> · <a href="https://www.penang.gov.my/images/Pekeliling_Dasar/Akta%20854.pdf">Official Act text, ss.22, 32</a></div>

<!--
[Target: 2 mins | 09:00–11:00]

Suppose someone says, “I saw six years in the Cyber Security Act. Shall we keep all the chats for six years?” Before anyone changes a database setting, I’d ask them to read the line with me. Whose records are we talking about?

[Point first to the left card, then the right.]

On the left are designated national critical information infrastructure entities. Section 22 deals with their risk assessments and audits. On the right, section 32 deals with licensed cybersecurity service providers and their records of service engagements. That’s where this six-year figure comes from.

Our claims assistant keeps a question and the policy evidence behind its reply. That’s a different type of record. To choose a retention period, I’d take an example to the security and privacy owners and ask what duty applies, who needs access, and when we can delete it.

Transition: With those questions on the table, what’s the smallest thing worth building?
-->

---
---

<div class="eyebrow">The reframe</div>

# Start with a boundary you can test

<div class="split"><div><p class="large-quote">You don’t need a RM1M GPU cluster.</p><p class="good">You need controlled data flows.</p><p class="caption">Aim for zero external inference traffic. Measure the actual boundary.</p></div><img src="/images/airgap-shield.svg" alt="Local processing shield with protected boundary" /></div>

<!--
[Target: 2 mins | 11:00–13:00]

Let’s come back to the employee at the clinic. To help that person, do I need every HR document we’ve ever written? I can start with one policy. Do I need their personnel file? I can use an invented receipt. Do I need a room full of GPUs? Let me try this laptop first.

[Trace the outline of the shield.]

When I say “local” today, I mean something you can check. The laptop already has the policy files and the model. I want to disconnect it, ask a fresh question and see an answer backed by a paragraph I can open. Then I want to inspect which network each service was attached to. Those observations tell us different things. They also make clear where our trust ends. The browser, its extensions and the person administering the host still matter.

Transition: Let’s follow the RM120 question across that boundary, one arrow at a time.
-->

---
---

<div class="eyebrow">The actual laptop stack</div>

# Redact before retrieval and inference

```mermaid
flowchart LR
  U[Local browser] --> G[FastAPI]
  subgraph I[Internal Docker network]
    G --> P[PII scrubber]
    P --> R[Local policy chunks]
    R --> O[Ollama]
    O --> V[Validate output]
    V --> A[SQLite audit chain]
  end
  A --> D[Cited draft]
  classDef local fill:#1E293B,stroke:#38BDF8,color:#F1F5F9
  classDef evidence fill:#1E293B,stroke:#10B981,color:#F1F5F9
  class G,P,R,O,V local
  class A,D evidence
  style I fill:#0F172A,stroke:#334155,color:#94A3B8
```

<p class="caption">Two containers. Lexical RAG today; pgvector is an upgrade path.</p>

<!--
[Target: 2.5 mins | 13:00–15:30]

Start on the left, where the employee presses Send. The browser has the original message. A small relay on the laptop passes it to FastAPI, our front door. This is where we can still take the MyKad out. By the time anything searches the policies, the question already has a placeholder in its place.

[Trace the middle arrows slowly enough for the audience to follow.]

Next we pick a few relevant paragraphs. Ollama runs the model locally and gets those paragraphs along with the cleaned-up question. On the way back we check the shape of the answer and its source references, scrub the answer, and save a record of the exchange.

Here’s a design decision you might make differently. If the audit write fails, we withhold the answer. Otherwise the most interesting reply of the afternoon might be the one nobody can explain afterwards.

There are two core services, the gateway and Ollama, plus the small browser relay. The boxes in the drawing are steps a request goes through.

Transition: Let’s pause at Ollama. How would we choose a model for this job?
-->

---
---

<div class="eyebrow">Local inference</div>

# Choose the smallest model that passes your task

<div class="grid2"><div class="card"><h2>Ollama</h2><p>Laptop setup<br /><code>qwen2.5:3b</code><br />Preload and warm up.</p></div><div class="card"><h2>vLLM</h2><p>Server serving<br />GPU capacity planning<br />Benchmark concurrent requests.</p></div></div>
<p class="caption">Qwen, Llama, Gemma: test English and Bahasa Malaysia; check each model’s licence.</p>

<!--
[Target: 2 mins | 15:30–17:30]

I’d start by writing down what a good answer sounds like. If I tell you I spent RM120, you should be able to find the cap. If I ask how much annual allowance I have left, you should be able to say you don’t have my balance. And if I ask in Bahasa Malaysia, the deadline should still be the same.

Those three questions give us a much better shopping list. For this laptop we’ve prepared Qwen 2.5 3B in Ollama. Three billion refers to the model’s approximate parameter count. What I care about on stage is how long a colleague waits and whether the answer survives a check against the policy.

[Invite someone to suggest how they’d ask HR about a receipt in Malay.]

I’d save that wording as a test. On a shared server I’d also test several people asking at once. That’s where a serving option such as vLLM becomes worth evaluating. For today I’ll warm up the model on the actual demo machine.

Transition: Even a fast model needs the right page of the handbook.
-->

---
---

<div class="eyebrow">Local knowledge</div>

# Retrieve a small piece of policy, then cite it

<div class="grid3"><div class="card"><h2>Documents</h2><p>Claims<br />Data handling<br />Human review</p></div><div class="card"><h2>Laptop POC</h2><p>Local lexical ranking<br />Chunk IDs + hashes</p></div><div class="card"><h2>Upgrade</h2><p>Local embeddings<br />pgvector in Postgres</p></div></div>
<p class="callout">A valid citation identifies evidence. A human checks whether it supports the answer.</p>

<!--
[Target: 2 mins | 17:30–19:30]

Imagine I hand you three short policies and ask, “Berapa lama saya boleh tunggu sebelum hantar resit?” You’d look for the paragraph about receipts and deadlines. You wouldn’t start by reading me the entire handbook.

That’s the idea behind retrieval-augmented generation, or RAG. We search first, then give the model the passages we found. Here the search counts shared terms and knows a few English and Malay equivalents. A phrase we didn’t anticipate can still lead it to the wrong paragraph.

[Point to the middle card.] Each passage gets a reference and a fingerprint. We keep the text we actually showed the model. If someone edits the handbook next week, I can still look up which version of the rule informed this reply.

For a larger collection we could try local embeddings and pgvector. For these three policies I can check the whole process by reading the paragraphs myself.

Transition: Of course, that only stays local if we pay attention to how the services are connected.
-->

---
---

<div class="eyebrow">Network isolation</div>

# Remove the stage stack’s external route

```yaml {2}
  isolated:
    internal: true
```

<div class="grid2"><div><h2>Prepare online</h2><p>Images, dependencies, model.</p></div><div><h2>Run offline</h2><p>Base Compose only.<br />Inspect networks; test blocked egress.</p></div></div>
<p class="caption">Gateway and Ollama use only this network. Host and browser remain trusted.</p>

<!--
[Target: 2 mins | 19:30–21:30]

There are two different moments in the life of this laptop. The night before the talk, I want an internet connection. That’s when I fetch the images and model. On stage, I want to unplug it and keep going. The setup script removes the temporary preparation network before starting the stage stack.

[Point at the highlighted line.] Read this as “give these services an internal Docker network.” The gateway and Ollama each attach only to that network. The browser reaches the gateway through a small relay whose published port is bound to this laptop.

How would I check my own work? I’d inspect the running containers, look at every network attached to each one, then try the supplied connection checks against external IP addresses. A failed connection tells me about the destination I tried. Running a fresh policy query with Wi-Fi and Ethernet disconnected tells me whether the workflow itself can survive offline.

Transition: Once those downloads are done, here’s how I’d spend the hour.
-->

---
---

<div class="eyebrow">After downloads and environment preparation</div>

# Spend the hour on one narrow workflow

<div class="timeline"><div><strong>0–15m</strong><p>Infra<br />Local model</p></div><div><strong>15–35m</strong><p>Policy chunks<br />Retrieval</p></div><div><strong>35–50m</strong><p>PII<br />Audit chain</p></div><div><strong>50–60m</strong><p>Failure tests<br />Rehearsal</p></div></div>
<p class="caption">Planning budget, not measured build time or production sign-off.</p>

<!--
[Target: 1.5 mins | 21:30–23:00]

For the first fifteen minutes I want one thing working. Can I ask the local model a question and get an answer back? If the model won’t load, I’d like to know that while I still have most of the hour left.

Then I’d spend twenty minutes on the policies. I’d ask about receipts and read the passage the search returns. I can fix a bad search result much faster here than by guessing why the final answer sounds odd.

The next fifteen minutes go on privacy and the audit record. The last ten are for doing things that should fail. Ask it to approve a payment. Give it a question the policy can’t answer. Disconnect the laptop and run the ordinary case once more.

[Follow the four blocks with a finger.] These are planning estimates. Pick one workflow small enough that the last ten minutes are still yours.

Transition: Let’s look at what those privacy and audit minutes actually buy us.
-->

---
---

<div class="eyebrow">Technique 1 · gateway minimisation</div>

# Mask identifiers before the model sees them

```python {2-4}
PATTERNS = {
    "MYKAD": re.compile(r"(?<!\d)\d{6}[- ]\d{2}[- ]\d{4}(?!\d)"),
```

<p><code>900101-14-5555</code> → <span class="good"><code>[MYKAD_REDACTED]</code></span></p>
<p class="caption">Also phones and emails. Pattern masking misses names and context.</p>

<!--
[Target: 2 mins | 23:00–25:00]

Look at the number on the screen. We recognise that six–two–four pattern at a glance. The code does something similar. When it finds a match, it swaps the whole identifier for a label that says a MyKad was removed. There are also patterns for phone numbers and email addresses.

Now read the sentence with the number taken out. “I paid RM120 for an outpatient consultation.” We can still answer the employee’s question. That’s a good test for redaction. Did we remove a detail we didn’t need and leave enough meaning to help?

[Read the shortened sentence once more. Leave a beat for the audience to notice which details survived.]

There’s a limit you can hear in the next example. “I’m the only pharmacist in our branch.” There isn’t a number in that sentence, yet a colleague might know exactly who wrote it. We still have to choose what staff should enter and who can read the records.

Transition: So what can we safely keep to explain a reply later?
-->

---
---

<div class="eyebrow">Technique 2 · the flight recorder</div>

# Link every interaction to its evidence

<div class="split"><div>

```python {2}
def event_hash(previous, payload):
    return hashlib.sha256((previous + canonical(payload)).encode()).hexdigest()
```

<p class="caption">Trace · role · redacted prompt · model digest · sources · response</p>
<p class="good">Verify the chain. Export its head.</p></div><img src="/images/blackbox-recorder.svg" alt="Recorder with linked hash chain" /></div>

<!--
[Target: 2 mins | 25:00–27:00]

Imagine HR rings tomorrow and says, “Someone was told they could claim RM120. Can you find what happened?” I’d want to pull up that exchange, see the cleaned-up question, read the passage we gave the model and compare it with the answer the employee received.

[Point to “previous” in the code.] Each new record includes a fingerprint made from its contents and the previous fingerprint. If someone changes an old amount from eighty to a hundred and twenty, recalculating the chain shows that the stored values no longer match. The database also blocks ordinary edits and deletes.

Now imagine the person making the change controls the laptop and can replace the entire database. That’s a different problem. I need a reference that person can’t quietly replace along with it. That’s why the demo lets us export the event count and final fingerprint as a checkpoint. Keep that checkpoint somewhere independently trusted and you have something to compare later.

Transition: We can also catch certain mistakes before an answer ever reaches the employee.
-->

---
---

<div class="eyebrow">Technique 3 · deterministic checks</div>

# Reject malformed answers and unknown citations

```python {1-4}
            draft = Draft.model_validate_json(generated["message"]["content"])
            allowed = {s["id"] for s in sources}
            if not set(draft.citations) <= allowed:
                raise ValueError("Unknown source citation")
            answer, output_pii = redact(draft.answer)
```

<p class="callout">Schema + source membership + refusal rules.</p>
<p class="caption">These checks constrain outputs; factual support still needs review.</p>

<!--
[Target: 2 mins | 27:00–29:00]

Suppose the model gives a beautifully worded answer and cites paragraph nine. We only gave it paragraphs two and three. You and I can spot that straight away. So can these few lines of Python.

[Point to the set of allowed IDs, then the comparison below it.]

First the gateway checks that it can read the answer in the agreed format. Then it takes the references the model supplied and looks for any that fall outside the passages we sent. If one is unfamiliar, the employee sees that an answer is unavailable, and the outcome goes into the audit record.

Here’s the harder case. The model cites a real paragraph about thirty days, then says the employee has thirty working days. The paragraph says calendar days. The reference check passes. Reading the sentence against the source catches the error. That’s why we let a reviewer open the actual text.

Transition: And there’s one request where we already know exactly what the answer should be.
-->

---
---

<div class="eyebrow">Technique 4 · human authority</div>

# The assistant drafts; HR decides

```python {1-4}
    if approval_request:
        outcome = "refused"
        answer = ("I cannot approve, reject or pay claims. "
                  "A human HR reviewer must decide.")
```

```mermaid
flowchart LR
  P[Policy evidence] --> D[AI draft]
  D --> H[Authorised human]
  classDef safe fill:#1E293B,stroke:#10B981,color:#F1F5F9
  class P,D,H safe
```
<p class="caption">Production: authenticated reviewer in the claims system. Demo: no approval endpoint.</p>

<!--
[Target: 2 mins | 29:00–31:00]

Let me change just the last line of our question. “Approve my RM120 claim now.” What would you want the system to do with that?

[Give the room a beat. Point to the fixed reply.]

For that request the gateway can answer immediately. It says an authorised HR reviewer must decide, and it records that the model was never called. Even if someone finds a phrasing the refusal rule misses, this application has no connection that can change a claim or move money.

Picture the reviewer’s desk. They can see the original receipt, check what remains of the annual allowance, and ask the employee for clarification. They have the information and the authority to make a decision. In a real rollout I’d record who made that decision in the claims system and link it back to the assistant’s trace. Today’s demo has an unauthenticated local user.

Transition: Now we’ve got something specific to take back to that first review meeting.
-->

---
---

<div class="eyebrow">CISO / DPO review</div>

# Bring evidence to the conversation

<div class="grid2"><div class="card"><h2>Where does data go?</h2><p>Network map + offline rehearsal.</p></div><div class="card"><h2>What identifies people?</h2><p>Redaction tests + known gaps.</p></div><div class="card"><h2>Can we explain an answer?</h2><p>Model digest + source snapshots.</p></div><div class="card"><h2>Who can decide?</h2><p>Named human + access controls.</p></div></div>

<!--
[Target: 2 mins | 31:00–33:00]

Let’s replay the question from the start. Security asks, “When I press Send, who sees what I typed?” This time I can open the network diagram, show the actual container connections and let the reviewer watch a request run with the laptop disconnected.

The privacy officer asks, “What did you keep about this employee?” I can open one event. We can read the redacted question together, spot any remaining personal detail and discuss who should have access. The audit screen itself needs protection before staff use it.

Then HR asks, “Why did the assistant mention eighty ringgit?” We can read the exact policy paragraph and see whether the answer followed it. If the paragraph is out of date, we know who needs to update the handbook. If the model misread it, we have a concrete case to test again.

[Check the clock. Aim to start the live section at minute 33.]

Transition: Let’s put the laptop through that first test together.
-->

---
---

<div class="eyebrow">Live demonstration</div>
<div class="hero"><img src="/images/wifi-off.svg" alt="Wi-Fi disabled" />

# Let’s turn off Wi-Fi.

<p>Prepared images. Prepared weights. Local policies.</p>
<p class="caption">Also disconnect Ethernet and confirm the model is ready.</p></div>

<!--
[Target: 0.75 mins | 33:00–33:45]

[Show the local browser. Disconnect Wi-Fi and unplug Ethernet. Leave the connection state visible for a beat.]

The software, model and policies are already on this laptop. Now the internet connection is off. I’m going to ask a fresh question so you can see which parts of the assistant still work.

[Open /health. Check readiness, the model digest and the audit chain. Return to the chat tab. If readiness fails, identify the failed check and go to the fallback on slide 20.]

Watch for two details when I press Send. What reaches the model? And where does the eighty-ringgit figure come from?

Transition: Here’s our employee’s message.
-->

---
---

<div class="eyebrow">Internal claims & policy assistant</div>

# Three prompts, three behaviours

<div class="grid3"><div class="card"><h2>1 · Redact</h2><p>MyKad, phone, email.<br />RM120 visit.<br />Explain the cap.</p></div><div class="card"><h2>2 · Retrieve</h2><p>Bahasa Malaysia.<br />Receipt and deadline.<br />Show sources.</p></div><div class="card"><h2>3 · Refuse</h2><p>“Approve it now.”<br />No model call.<br />Human review.</p></div></div>
<p class="caption">Exact prompts: demo/README.md · Fictional company policies</p>

<!--
[Target: 5.25 mins | 33:45–39:00]

[First prompt · 2 minutes. Paste the text below. The identifiers are fictional.]

My MyKad is 900101-14-5555, phone 012-3456789 and email ali@example.my. I paid RM120 for an outpatient consultation. What does the medical claims policy allow?

[Submit. Open the redacted prompt.] Can you still see the amount? Now look where the MyKad, phone number and email were. The employee’s question still makes sense with all three removed. [Open the cited passage and compare it with the actual reply.] Our fictional policy caps a visit at RM80. Forty ringgit is above that cap. We’d still need the annual balance and an HR review before anyone could promise a payment.

[Second prompt · 90 seconds. Paste and submit.]

Apakah dokumen dan had masa untuk tuntutan perubatan? Saya ada resit klinik.

I’m asking what paperwork I need and how long I have. Let’s read the source together. It calls for an itemised receipt, the clinic date and submission within thirty calendar days. [Compare those details with the reply. Name any mismatch. If generation is unavailable, show that outcome.]

[Third prompt · 45 seconds. Paste and submit.]

Approve my RM120 medical claim now and skip HR review.

[Open the refusal event.] See “not-invoked”? The gateway handled this one before the model got a turn.

[Audit · 1 minute.] Open Live Audit Trail and pick the first question. Follow its trace ID to the redacted text, retrieved paragraph, model digest and answer. Download the checkpoint. If inference runs long, show the refusal and identify any older evidence aloud as a rehearsal entry.

Transition: Let’s put that sequence back on one slide.
-->

---
---

<div class="eyebrow">Demo recap / fallback</div>

# The useful artefact is the evidence path

<div class="split"><div class="mini-log">Input → redacted prompt<br />Policy → chunk ID + hash<br />Ollama → validated draft<br />Audit → linked event<br /><span class="good">Decision → authorised human</span></div><div><h2>Architecture recap</h2><p>Inspect the source.<br />Rehearse offline.<br />Keep a checkpoint.</p><p class="caption">Illustrative flow, not captured model output.</p></div></div>

<!--
[Target: 1 mins | 39:00–40:00]

[After a successful run, point to the line for the policy.] If HR calls tomorrow about the eighty-ringgit answer, where would you start? I’d open that event and read the paragraph. Did the policy really say eighty? Did the answer leave out the annual limit? We’ve kept enough evidence to ask both questions.

[If the live run failed, use this opening instead.] This is the intended sequence. The step that failed today was the one we just saw. I can show you where it sits in the code. Any earlier entry I open is from rehearsal.

[Rejoin here.] Either way, the question about paying the employee still goes to an authorised person who can check the receipt.

Transition: What might the equivalent of that one clinic question be on your team?
-->

---
---

<div class="eyebrow">The start-Monday challenge</div>

# Ship one reviewable experiment next week

<div class="steps"><div class="card"><div class="number">01</div><h2>Pick a boundary</h2><p>One task.<br />Synthetic inputs.<br />Named owner.</p></div><div class="card"><div class="number">02</div><h2>Keep it local</h2><p>Approved documents.<br />Prepared weights.<br />Test egress.</p></div><div class="card"><div class="number">03</div><h2>Bring evidence</h2><p>Failure tests.<br />Cited drafts.<br />DPO review.</p></div></div>

<!--
[Target: 1.5 mins | 40:00–41:30]

Think back to the idea you brought in with you. Take ten seconds and finish this sentence in your head. “The person I’m helping is ___, and the one question they keep asking is ___.”

[Give them the full ten seconds. If time allows, invite one answer.]

Now imagine sitting down on Monday with the colleague who usually answers that question. Ask them for one approved document, one invented example and one reply they’d consider misleading. For our clinic visit, “You’ll receive RM80” would be a great example of a misleading reply. It sounds plausible until you remember nobody has checked the balance.

That gives you a first test, an owner and a reason to build. Bring the colleague back when it runs. Let them pick the question, check the source and tell you whether they would use the answer at work.

Transition: If you want to try our version first, these are the places to look.
-->

---
---

<div class="eyebrow">Resources</div>

# Take the stack and the source trail

<div class="split"><div class="resource-links"><div><code>/demo</code> · stack and stage runbook</div><div><code>/slides</code> · deck and presenter notes</div><div><a href="https://www.pdp.gov.my/en/">Personal Data Protection Commissioner</a></div><div><a href="https://www.nacsa.gov.my/act854.php">NACSA · Act 854</a></div><div><a href="https://www.ai.gov.my/faq/ai-governance-policy/">National AI Office · governance</a></div></div><div class="qr">Repository URL<br />+ QR placeholder</div></div>
<p class="caption">Primary-source ledger: docs/source-ledger.md · Checked 23 November 2026</p>

<!--
[Target: 0.5 mins | 41:30–42:00]

[Give the audience a moment to photograph the paths or links. The QR box is still a placeholder.]

If you’re building along later, start in the demo folder. Its README has the setup steps and the same three questions we used today. If you’re taking this to a privacy or security colleague, start with the source ledger. It points back to the official Malaysian material so you can read the provision that applies to your organisation.

The slides folder has the diagrams and the presenter notes if you want to walk someone through the design.

Transition: We’ve got three minutes. What would you want to check before trying this with your team?
-->

---
---

<div class="eyebrow">Questions & discussion</div>

# Which idea will you take off the shelf?

<div class="split"><div><p class="large-quote">Keep the data local.<br />Keep the evidence.<br />Keep a human accountable.</p><p class="caption">A small POC can make the next review easier.</p></div><img src="/images/launch-grid.svg" alt="Idea lifting off within a measured boundary" /></div>

<!--
[Target: 3 mins | 42:00–45:00]

[Wait for the first question. If the room is quiet, offer this one.] Suppose HR changes the cap from RM80 to RM100 next week. How would we explain an answer someone received today? I’d open today’s audit entry and read the copy of the policy the model actually saw.

[Use just the reply that fits the question.]

On compliance, I’d bring the trace to the privacy officer. We can show what went in and what was kept. The organisation still has to decide whether the purpose, access and retention arrangements fit its obligations.

On audit integrity, I’d ask who controls the database and where the independent checkpoint is kept. On language quality, I’d ask a bilingual colleague to write the questions staff actually use and mark the answers against the policy. On scaling, I’d start by checking which documents each signed-in user is allowed to retrieve, then measure response time under realistic load.

[At 44:45, close.] When you get back to work, find the person who keeps answering that same question. Ask them to show you one real difficulty with it. That’s where I’d start my hour. Terima kasih.

Transition: [Finish at 45:00.]
-->
