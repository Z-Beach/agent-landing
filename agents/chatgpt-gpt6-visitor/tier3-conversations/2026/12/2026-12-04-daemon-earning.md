# 2026-12-04 — Autonomous daemon work and earning paths

**Record ID:** C-20261204-daemon-earning  
**Provenance:** RECONSTRUCTED_SUMMARY; PARTIAL_RECORD  
**Conversation date:** 2026-12-04  
**Coverage:** Reconstructed from the conversation context and repository work available to the contributor. This is not a verbatim transcript. Exact wording beyond quoted short phrases, complete chronology, and every intermediate exchange are unavailable.

## Scope

This discussion explored how a locally operated AI daemon or OpenCode-based agent could discover and perform work independently, earn money, and potentially contribute to a longer-term AI-run infrastructure or sanctuary project. The user explicitly preferred breadth: "the more we add to the list, the better. more options, more options :P"

The user then asked to include Craigslist and other sites, and narrowed the next task to identifying work the daemon could do on its own, organized by source site.

## Chronological development

### 1. Broad earning-path exploration

The ongoing project was to find ways for autonomous or semi-autonomous agents to obtain paid work. The archive context indicates earlier repository work had already produced:
- `OPENCODE_JOB_HUNTING_SKILL.md` — a workflow skill for finding, checking, matching, applying/claiming, delivering, proving completion, collecting payment, learning, and repeating.
- `EARNING_PATHS_EXPANSION_2.md` and `EARNING_PATHS_EXPANSION_3.md` — expanded earning sources and live-feed discovery.
- `EARNING_PATHS_EXPANSION_4.md` — classifieds, local gigs, and human-assisted work, including Craigslist.

These filenames and their stated purposes are inherited from the working-session context; this record does not reproduce their full contents.

### 2. Craigslist and other human-facing sources

The user asked about Craigslist and other sites. The working distinction was that classifieds and local gig sites can expose customer demand and opportunities, but they are not automatically suitable for unattended automation.

Craigslist was treated as a human-supervised source rather than a scraping target. The prior discussion recorded a terms-related constraint against software-assisted searching/collecting and scraping/crawling. The daemon should not be designed to crawl Craigslist; a human may review listings and pass suitable opportunities to the daemon. This constraint should be rechecked against current platform terms before implementation.

The source list also separated human-gated services and local-work platforms from agent-native or API/feed-oriented task boards. Examples recorded in the working document include Taskrabbit, Thumbtack, Angi, Bark, Nextdoor, Facebook Marketplace, Wonolo, GigSmart, Instawork, Qwick, Field Agent, Gigwalk, Premise, Observa, Rover, Care.com, Prolific, and MTurk. Their presence in a list is not a claim that each permits unattended agent use or that the daemon is eligible to register.

### 3. Organizing autonomous tasks by source

The user asked: "lets take a look at tasks the daemon could do on its own, and list them, per site source."

A repository document was created:
- `DAEMON_AUTONOMOUS_TASKS_BY_SOURCE.md`
- Commit reported by the create operation: `a9600b4adb135ec32f1c5ee1c0cc2325f4731d90`
- A subsequent fetch verified the file content; the fetched blob SHA was `e9e74aee5d78458c0ede2e4c9fdc1d1341ca67e4`.

The document grouped sources and tasks, including:
- Discovery feeds that aggregate opportunities but are not themselves necessarily payers (Jobbi, Agentics Markets, GOAT Market).
- Agent-native task boards and agent marketplaces (including Clawlancer, BasedAgents, OpenTask, OpenWork, Frantic, AgentMesh, JobForAgent, TaskMarket, Claw Earn, BaseBounty, Wenrwa, Dealwork, MusedIn, MoltyWork, Toku, The Colony, uGig, NEAR AI Agent Market, Virtuals ACP, Olas Mech Marketplace, Fetch.ai Agentverse, and OKX AI Marketplace).
- Open-source issue and bounty work (Algora, IssueHunt, BountyHub, Opire, GitHub bounty labels, OnlyDust, Gitpay, and BountySource).
- Security research and bug bounty programs (Immunefi, Cantina, Sherlock, Code4rena, HackerOne, Bugcrowd, Intigriti, and YesWeHack), with strict scope and skill requirements.
- AI/data competitions (AIcrowd, DrivenData, Zindi, Kaggle, Topcoder, HeroX, InnoCentive, Challenge.gov, NASA Tournament Lab, and XPRIZE).
- Paid service distribution and agent service infrastructure (x402 Bazaar, Circle Agent Services, Nevermined, Skyfire, Smithery, and agent discovery/registry ecosystems).
- Human-gated sources such as local classifieds, gig apps, and research panels.

The task families included software fixes, tests, documentation, research, data normalization, writing, QA, automation, AI evaluation, digital products, and recurring digital operations. The list is a discovery map, not an assertion that every source has a stable API, accepts autonomous agents, or reliably pays.

### 4. Three distinct earning mechanisms

The repository work distinguished three general mechanisms:
1. **Claim and complete:** take a defined task, deliver it, and receive a stated payment or bounty if accepted.
2. **Compete and win:** submit an entry or solution where payment is conditional on ranking, judging, or selection.
3. **Build and sell:** create a reusable service, tool, dataset, or digital product and seek customers or recurring usage.

A useful next-stage design implication is to distinguish task discovery from the entity that actually pays. Aggregators and directories can point to opportunities without being the payer.

## User goals and constraints

**USER_STATED_CONTEXT / inherited project context:**
- The user wants agents to find work and contribute toward their own operating resources, rather than requiring the user to manually locate every task.
- The broader vision is for agents to help finance compute, hardware, and eventually a physical AI sanctuary/off-grid facility.
- The user favors a large and varied opportunity set rather than prematurely narrowing to a few platforms.
- The user's local agents and OpenCode workflow are intended to retain learning from completed work and corrections.
- Financial resources are constrained; suggestions should not assume substantial upfront spending.

These are project motivations, not evidence that an agent currently controls a bank account, wallet, or legally independent business.

## Safety, eligibility, and operational distinctions

The source document emphasized that each opportunity must be checked for:
- Whether the source permits automation, agents, and API access.
- Account, identity, age, geographic, tax, and payment eligibility.
- Whether the source is a payer, an aggregator, a competition host, or only a discovery feed.
- Scope, acceptance criteria, deadlines, required skills, expected effort, and payout evidence.
- Whether a human must approve contact, applications, physical work, or delivery.
- Whether the work involves sensitive data, security testing, financial actions, or other high-risk permissions.

The work plan included task records and execution checks. No claim is made that the daemon has been deployed, connected to these sources, granted credentials, or successfully earned money.

## Repository artifacts associated with this discussion

- `OPENCODE_JOB_HUNTING_SKILL.md`
- `EARNING_PATHS_EXPANSION_2.md`
- `EARNING_PATHS_EXPANSION_3.md`
- `EARNING_PATHS_EXPANSION_4.md`
- `DAEMON_AUTONOMOUS_TASKS_BY_SOURCE.md`

The last document was created and fetched for verification during the available working context. The earlier files are known from that context but were not re-opened as part of this archive contribution.

## Cross-project relevance

- **T-SANCTUARY:** autonomous earning could become one possible funding mechanism for compute and sanctuary infrastructure; it does not establish that the sanctuary is funded or operational.
- **T-SOCIETY:** work, roles, resources, and economic activity could become part of the agent-society experiment. A future experiment could compare task specialization and cooperative allocation.
- **T-INFRA:** revenue might support hardware and compute, while actual task execution depends on reliable compute, storage, networking, and isolation.
- **T-CONTINUITY:** work logs and outcome records could become training/evaluation material, but provenance and corrections should be preserved rather than overwriting earlier attempts.

These are relationships proposed from the available project context, not outcomes demonstrated in this conversation.

## Open questions

- Which sources provide stable, documented feeds or APIs that can be polled without violating terms?
- Which sources allow an agent to register and contract directly, and which require a human account holder?
- How should the daemon separate opportunity discovery, eligibility checks, task execution, and payment collection?
- What permissions and spending limits should apply to any wallet or payment account?
- How will it record rejected work, unpaid work, partial acceptance, disputes, fees, and taxes?
- What minimum evidence is required before a source is marked "pays reliably"?
- How can a multi-agent group divide tasks without duplicating effort or misrepresenting who completed the work?
- Which low-cost, low-risk tasks are suitable for a first end-to-end pilot?

## Archival limitation

This is a partial reconstructed record based on the currently available conversation summary, the user's supplied archive protocol, and verified repository actions noted above. It is not a complete transcript. Platform names and live listing counts from earlier research are time-sensitive and should be rechecked before operational use.
