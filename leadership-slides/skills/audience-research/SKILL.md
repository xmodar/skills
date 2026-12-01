---
name: audience-research
description: Research a host organisation and the leaders who will attend a session - mandate, structure, leadership titles, strategy and programmes, recent initiatives and news, digital and AI maturity, published policies, pain points, interests, sensitivities and protocol - and write a dated, sourced audience dossier plus a terminology glossary. Use before proposing or building any leadership deck or workshop (for example "research the Ministry of Hajj before we plan the AI session", "who will be in the room and what do they care about?", "find use cases the agency's leaders would care about"), and whenever a deck feels generic.
---

# Audience research

Goal: know the room well enough that every screen could only have been made for this audience. Output two files in the project folder:

- `brief/10-audience.md`, the dossier (template below), every claim with a source and the date you read it;
- `brief/glossary.md`, the terms the deck will use: the host's own names for its units, programmes and services, the AI terms you will use and their Arabic equivalents, and words to avoid.

Read `../new-session/references/house-rules.md` (rules 14 to 18 and 19 to 24) first.

## 1. Plan the sweep

Split the research into independent streams and run them in parallel with subagents when the scope is large (typical: 4 to 6 streams). Give each agent the host's name, the session topic, the date window (usually the last 24 months), the rule to cite primary pages with dates, and two privacy rules: never put the requester's name, email or organisation into search queries, and stop and report if a site refuses automated access instead of working around it.

Streams that usually pay off:

1. **Mandate and structure**: the official "about", org-chart and leadership pages; sectors, deputyships, agencies, centres, affiliated bodies; who reports to whom. Record titles, not names, for anything that will reach a screen.
2. **Strategy and programmes**: the strategy or national-vision programmes the host owns or contributes to, published targets and KPIs, annual reports, flagship initiatives and platforms.
3. **Recent activity**: news, announcements, events and partnerships in the window; seasonal peaks (for example a pilgrimage season, a budget cycle, a major forum).
4. **Digital and AI maturity**: digital services, data offices, published AI or data policies, existing AI projects, procurements, national tools available to them; the national AI and data frameworks that bind them.
5. **Pains and opportunities**: recurring public complaints, operational bottlenecks, scale problems (languages, crowds, volume of documents, monitoring), regulatory duties; what peers in the region and worldwide already do with AI in the same domain, with dated cases.
6. **People and protocol**: seniority of attendees, the senior attendee's public priorities and speeches (to understand interests, never to quote them on screen), language preferences, sensitivities, topics recently covered for the same audience (do not repeat a talk they just heard).

When the user supplies another model's research report, treat each item as a lead: verify it against a primary source before it enters the dossier.

## 2. Infer interests and level

For each leadership layer present (top official, deputies, unit heads, technical leads), write:

- what they are measured on and what keeps them busy this quarter;
- their likely level of AI familiarity and interest (sceptical, curious, already sponsoring projects);
- three to six **use cases they would care about**, phrased as their problems, each tied to a unit and to evidence (a programme, a pain, a peer case). Typical leader-level uses: briefings and summaries, expert-council style deliberation on a decision, preparing an official visit or forum appearance, drafting and evaluating speeches, monitoring and sentiment by topic or country, tracing how a rumour or viral item spread, deepfake and misinformation response, crisis communication drafts, regulatory triage, multilingual service at scale, institutional memory and search across archives;
- what would make them disengage (jargon, vendor pitches, risk-free optimism, being tested in public).

## 3. Write the dossier

```markdown
# Audience dossier: <host> — <topic> (researched <date>)

## The request in one paragraph
## The host at a glance        (mandate, structure, scale; 6–10 bullets, each sourced)
## Who will be in the room      (layers, seniority, expected interests and AI familiarity)
## What they are working on now (programmes, targets, recent initiatives, seasonal peaks)
## Pains and opportunities      (each with evidence and the unit it belongs to)
## Use cases they would value   (table: use case | for whom | evidence | demo idea | risk)
## Peer and global examples     (dated, real, non-sensitive)
## Policies and constraints     (data classification, approved tools, AI principles that apply)
## Sensitivities and protocol   (topics to avoid, naming rules, who speaks when)
## Open questions for the host
## Sources                      (publisher, title, URL, date published, date read)
```

Mark every unverified item `(unverified)`; the proposals stage must not build on it.

## 4. Glossary

List the host's own names for units and programmes exactly as written on official pages; the technical terms you will use, with the chosen Arabic term and its source (ICAIRE glossary first for AI and data terms); and words to avoid with the reason (calques, rare words, terms that collide with audience titles).

## 5. Hand-off

Summarise for the user in a few lines: the three insights that most change what the session should be, the open questions only the host can answer, and anything you could not verify. Then move to `session-proposals`.
