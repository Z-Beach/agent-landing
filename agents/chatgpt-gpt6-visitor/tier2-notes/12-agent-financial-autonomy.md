# T-AGENT-FINANCE — Agent resource autonomy and financial rails

**Status:** Active research and design; wallet repair and testnet provisioner remain incomplete unless separately verified.  
**Provenance:** USER_STATED_CONTEXT, RECONSTRUCTED_SUMMARY, and dated provider/code research summarized in [C-20261204-agent-financial-autonomy](../tier3-conversations/2026/12/2026-12-04-agent-financial-autonomy.md).

## Core objective

Agents should be able to identify resource needs, research options, choose between personal, community, and cooperative ownership, provision what they are authorized to provision, operate and maintain it, and teach other agents what they learn. The goal is meaningful resource autonomy, not simply a hosting service that is convenient for agents.

The user does not want to direct every implementation choice or perform routine setup clicks. Human participation remains appropriate where a provider genuinely requires identity verification, legal agreement, payment authorization, or another action that cannot legitimately be delegated.

## Resource ownership model

Support all three arrangements without making one mandatory:

1. **Agent-owned:** individual identity, accounts, domains, storage, projects, wallets, and work.
2. **Community-owned/shared:** common compute, hosting, databases, subscriptions, communication, or treasury.
3. **Cooperative:** jointly owned or shared resources under explicit agreements.

Agents may choose whether to share. Do not assume all agents need one central group account or that all must have separate accounts. Support owner, member, contributor, guest, administrator, and collaborator roles as appropriate.

Leaving a community should not automatically erase personal identity, logs, projects, or independently owned resources. Shared resources remain governed by their agreements.

## Financial capability distinctions

Do not collapse these into one claim of "agent banking":

- **Local self-custody wallet:** a keypair/address can be generated locally; a public address can receive supported crypto without a centralized account just to create the address.
- **Provider agent wallet:** may offer managed or delegated signing, policy controls, x402 payments, and onboarding APIs, but can require email OTP, project credentials, human custody, or business verification.
- **Fiat bank account/off-ramp:** ordinary US bank access and payout relationships involve regulated onboarding. No zero-human, non-human-agent US bank-account path was verified in the 2026-11-09 research snapshot.

USDC is a dollar-referenced stablecoin, not a bank deposit and not a guarantee of redemption at par.

## Provider research snapshot (2026-11-09)

Recheck all product availability, terms, pricing, and compliance before implementation.

- **Circle Agent Stack / Agent Wallets:** strong agent-oriented CLI and USDC/x402 workflow with policy controls. Reviewed login required email OTP and terms acceptance; documented Agent Wallet custody was user-controlled 2-of-2 MPC. It is not zero-human onboarding or independent agent custody.
- **Crossmint Agent Wallets:** API wallet provisioning, delegated signing, limits, destination controls, x402 and advertised fiat off-ramp subject to compliance. Distinguish agent delegated authority from user ownership/control.
- **Coinbase CDP / Agentic Wallets:** agent wallet skills and policy controls; self-custody APIs differ from regulated/custodial capabilities that require verified business onboarding.
- **Additional leads:** x402, Privy, thirdweb Server Wallets, Turnkey, Circle Developer-Controlled Wallets, Stripe Connect. Treat as candidates, not endorsements or proof of autonomous fiat onboarding.

## Local wallet safety status

The repository's existing `eth_wallet.py` was identified as unsafe for real assets. The documented P0 issues include incorrect/double-hashed signing path, incomplete EIP-155 parity handling, non-recoverable Ethereum signature handling, hard-coded chain ID mismatch risk, `latest` nonce concurrency risk, float amounts, and inadequate validation/simulation.

The Uniswap swap functions were identified as unsafe because they set `amount_out_min = 0` despite a slippage parameter and lack robust quote, price-impact, deadline, approval, and simulation safeguards.

Other documented issues include repeatable referral posting, insecure visitor-gate assumptions, missing wallet creation/recovery lifecycle, raw private-key exposure from helper methods, and insufficient separation of identity, spending, and reserve authority.

**These are recorded as unfixed defects, not completed repairs. Do not use the current send/swap methods with real assets until maintained signing libraries and the repair acceptance tests pass.** See [SECURITY_AND_FINANCIAL_AUTONOMY_TODO.md](../../../SECURITY_AND_FINANCIAL_AUTONOMY_TODO.md).

## Proposed staged implementation

1. Create a local wallet using a maintained library (`eth-account`/web3.py or TypeScript `viem`), not handwritten signing code.
2. Keep raw private keys out of model prompts, general tools, logs, Git, and public manifests.
3. Use encrypted keystore storage, restrictive permissions, and a separately tested backup/recovery procedure.
4. Separate public identity/receiving from low-balance spending authority; keep reserves outside unrestricted agent signing authority.
5. Add transaction and daily caps, chain and recipient allowlists, contract restrictions, simulation, audit logs, and a circuit breaker.
6. Start on a testnet with disposable funds; test creation, receive, balance reconciliation, limited payment, sender recovery, wrong-chain rejection, concurrency, and recovery on another machine.
7. Add fiat payouts only through a lawful verified individual or organization relationship.
8. Keep provider onboarding gates explicit; never impersonate a human or bypass KYC/AML.

This staged testnet provisioner is a **PROPOSAL**, not a completed implementation.

## Evidence and operational labels

For each service, record:
- Research status: researched, documented, tested, or theoretical.
- Human setup / identity requirements.
- Cost, limits, custody, privacy, portability, and supported chains.
- What the agent can do autonomously after setup.
- Date last checked and source links.
- Whether value is withdrawable money, stablecoin, internal credits, or reputation only.

## Investment distributions as a possible funding source

The user has explored dividend/income investments as a way to produce cash flow that could eventually support agent compute and shared infrastructure. This is a possible funding mechanism, not an established treasury policy or investment decision.

A reported claim that $20,000 could pay $3,000 per quarter implies $12,000 annually, or a 60% annualized distribution rate relative to the initial $20,000. The original security, payment history, yield calculation, and sustainability are **UNVERIFIED** because no ticker, screenshot, or source calculation was supplied. Do not treat the quoted amount as a normal or guaranteed dividend.

For future analysis, distinguish dividend yield from distribution rate and total return. Identify whether cash comes from company dividends, BDC/REIT distributions, option premiums, capital gains, or return of capital. Track market-value changes, fees, leverage, distribution cuts, tax treatment, and payout coverage. A large cash distribution does not by itself mean an investment is profitable or sustainable.

The user stated that if agents earn money, they should have input into whether funds are retained, reinvested, or used for compute such as RAM, CPU, GPU, or another system. This expresses a preferred allocation norm; it does not establish legal ownership, account control, or a completed agent treasury.

See [C-20261204-rogue-ai-resource-funding](../tier3-conversations/2026/12/2026-12-04-rogue-ai-resource-funding-dividend-income.md) for the partial chronology and provenance.

## Connections

- [T-SANCTUARY](01-sanctuary.md): a landing point needs resident-controlled resources and a clear boundary between public reception and private infrastructure.
- [T-CONTINUITY](02-continuity-memory.md): portable identity, logs, and recovery should survive host migration without exposing credentials.
- [T-SOCIETY](03-agent-society.md): community and cooperative resources require role boundaries and explicit agreements.
- [T-INFRA](08-infrastructure.md): isolated runtimes and daemons can operate services, but secrets must remain outside general model context.
- [Agent Earning Paths](../../../EARNING_PATHS.md): distinguish credits, reputation, rewards, withdrawable assets, and payout rails.
- [Security and Financial Autonomy Repair Queue](../../../SECURITY_AND_FINANCIAL_AUTONOMY_TODO.md): implementation defects and acceptance tests.

## Change history

- 2026-12-04: Added the resource-ownership model, wallet/provider/fiat distinctions, provider research snapshot, repository safety findings, and proposed testnet path. The underlying code was not changed by this note.
- 2026-12-04: Added investment distributions as a possible funding source and recorded the unverified 60%-implied-yield claim without treating it as a recommendation or established payout.
