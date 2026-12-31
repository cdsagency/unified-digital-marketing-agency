### ad-account-auditor
Path: `ad/activate/ad-account-auditor/SKILL.md`

'Use when auditing a paid ad account for incremental contribution, wasted spend, or measurement integrity before scaling; runs a typed 20-item ROAS profile with verified vetoes and a SHIP/FIX/BLOCK/UNDECIDED gate on own exported data. Not for campaign structure design — use campaign-architect; not for creative production — use ad-creative-builder. 付费广告账户审计/ROAS评分'

Sections: Ad Account Auditor, When This Must Trigger, Quick Start, Skill Contract, Data Sources, Instructions, Runtime Reads, Runtime and Setup, Evidence and Scoring, §2 ROAS Worked Examples, §3 ROAS Guardrails, §5 ROAS Translation, Report and Verdict, Validation Checkpoints, Persistence, Reference Materials, Next Best Skill

### conversion-signal-qa
Path: `ad/activate/conversion-signal-qa/SKILL.md`

'Use when the user asks to "QA my conversion tracking before launch", "check my UTMs / pixel / event firing", "set up a tracking pre-flight", or "set the dedup rule so Meta and Google stop double-counting"; builds and fixes the measurement plumbing — conversion-event firing, UTM hygiene, cross-platform dedup rules, attribution-window alignment, and offline/iOS-ATT modeled-gap flags — as a pre-flight checklist plus a UTM/event-spec builder. Not for scoring R1/R2 — that is a scored veto in ad-account-auditor; not for account structure — use campaign-architect. 付费广告转化追踪QA/UTM规范/跨平台去重'

Sections: Conversion Signal QA, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### conversion-value-mapper
Path: `ad/activate/conversion-value-mapper/SKILL.md`

'Use when the user asks to "set up conversion values so tROAS optimizes profit not orders", "map margin onto my purchase value", "build value rules for lead / phone / signup conversions", or "stop bidding to revenue when I care about profit"; defines and QAs the conversion VALUE model — per-conversion values, margin/net-value adjustment, static-vs-dynamic value rules, proxy values for non-revenue actions, and a value-vs-count sanity check — as a value-model spec plus a pre-launch value QA sheet. Not for whether the tag fires or UTMs are clean — use conversion-signal-qa; not for cross-platform double-count de-dup — use attribution-reconciler; not for scoring R1/R2 — that is a scored veto in ad-account-auditor. 付费广告转化价值建模/利润出价/价值规则QA'

Sections: Conversion Value Mapper, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### placement-exclusion-manager
Path: `ad/activate/placement-exclusion-manager/SKILL.md`

'Use when the user asks to "build my brand-safety exclusion lists", "set placement / topic / content exclusions before launch", "add network and audience exclusions", or "prep the A1 brand-safety evidence for the auditor"; produces a placement/network exclusion list, a content-suitability & sensitive-topic block list, an audience/negative-audience exclusion set, and a packaged A1 brand/placement-safety evidence file for the gate. Not for building the audiences you target — use audience-segment-builder; not for computing the RQS or issuing the A1 verdict — use ad-account-auditor. 品牌安全/排除位置/否定受众列表'

Sections: Placement Exclusion Manager, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### ad-creative-builder
Path: `ad/orchestrate/ad-creative-builder/SKILL.md`

'Use when the user asks to "write ad copy", "generate RSA headlines", or "build ad creative at volume"; produces ad units — RSA headlines/descriptions, hooks, and an angle matrix — message-matched to the destination landing page. Not for scoring an ad account — use ad-account-auditor; not for the post-click page — use landing-optimizer; not for organic articles — use content-writer. 广告创意/广告文案/RSA标题'

Sections: Ad Creative Builder, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### ad-test-designer
Path: `ad/orchestrate/ad-test-designer/SKILL.md`

'Use when the user asks to "design an A/B test", "set up a creative/landing test", "run an incrementality test", or "is this result statistically and practically material?"; produces a hypothesis, variant matrix, sample-size/duration/power plan, and a documented effect/uncertainty read from own exported results. It applies only a precommitted owner-approved action rule; the statistical helper never chooses a business action. Not for producing variants — use ad-creative-builder; not for reading back one shipped change — use paid-measurement-loop. 广告AB测试设计/实验设计/显著性判定/增效测试'

Sections: Ad Test Designer, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### bid-strategy-planner
Path: `ad/orchestrate/bid-strategy-planner/SKILL.md`

'Use when the user asks to "pick a bid strategy", "set a tCPA/tROAS target", or "plan the learning-phase entry"; produces a bid-strategy choice (tCPA / tROAS / max-conversions / manual CPC), the starting target math, a portfolio grouping map, and a learning-phase entry plan. Not for splitting the budget across campaigns — use budget-optimizer; not for in-flight pacing/scale moves — use budget-pacing-monitor; not for scoring the account — use ad-account-auditor. 出价策略/tCPA目标/tROAS/学习期'

Sections: Bid Strategy Planner, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Decision Gate, Save Results, Reference Materials, Next Best Skill

### landing-experience-checker
Path: `ad/orchestrate/landing-experience-checker/SKILL.md`

'Use when the user asks to "pre-launch check the landing page", "run a Quality-Score preflight", or "verify ad-to-page message match before launch"; produces an ad↔page continuity report — message-match gaps, above-the-fold check, page-speed read, form-friction count, mobile-render flags — as a pass/fix punch list. Not for redesigning or rewriting the page — use landing-optimizer; not for scoring the account or the RQS — use ad-account-auditor. 落地页体验预检/广告落地页一致性检查'

Sections: Landing Experience Checker, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### audience-segment-builder
Path: `ad/research/audience-segment-builder/SKILL.md`

'Use when the user asks to "build audience segments from my customer list", "make value-based / lookalike seed lists", "set up exclusion / suppression segments", or "map audiences to funnel stages across platforms"; turns the user''s OWN customer/CRM/GA4 export into seed audiences, value-based lookalike SEED lists, exclusion/suppression segments, and a cross-platform funnel-stage targeting map, informing the ROAS A (Audience) dimension. Not for building account structure or match types — use campaign-architect; not for organic SERP intent — use keyword-research. 付费广告受众分群/种子人群/排除人群/相似人群种子'

Sections: Audience Segment Builder, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### campaign-architect
Path: `ad/research/campaign-architect/SKILL.md`

'Use when the user asks to "plan my paid account structure", "pick Search vs PMax", "lay out ad groups / asset groups", or "audit paid-vs-organic cannibalization"; designs campaign-type selection, ad-group/asset-group layout, targeting + match types, negative/exclusion hygiene, and a paid↔organic overlap audit, and scores the ROAS A (Audience) dimension + structure. Not for computing the final RQS — use ad-account-auditor; not for budget split — use budget-optimizer; not for organic site architecture — use site-structure-optimizer. 付费广告账户结构/广告系列规划/否定关键词'

Sections: Campaign Architect, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### product-feed-optimizer
Path: `ad/research/product-feed-optimizer/SKILL.md`

'Use when the user asks to "optimize my Shopping feed", "fix product disapprovals", "improve product titles/attributes", or "build feed-driven PMax asset groups"; audits and rewrites the Shopping/Performance Max product feed — title/description patterns, required and recommended attributes, GTIN/availability/price hygiene, disapproval triage, and feed-driven asset-group / listing-group structure — informing the ROAS O (Offer) dimension. Not for text ad copy — use ad-creative-builder; not for scoring the account or the RQS — use ad-account-auditor. 商品Feed优化/购物广告Feed/商品标题优化/商品禁投修复'

Sections: Product Feed Optimizer, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### search-term-miner
Path: `ad/research/search-term-miner/SKILL.md`

'Use when the user asks to "mine my search terms", "find new keywords from converting queries", "build a negative-keyword list", or "cut wasted paid spend"; harvests converting queries into new keywords/ad-groups, builds a standing negative-keyword list and an n-gram waste report from the search-terms export, and delivers a maintenance diff (add / negate / move). Not for account structure — use campaign-architect; not for budget split — use budget-optimizer; not for computing the final RQS — use ad-account-auditor. 付费广告搜索词挖掘/否定关键词/浪费词清单'

Sections: Search Term Miner, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### attribution-reconciler
Path: `ad/scale/attribution-reconciler/SKILL.md`

'Use when platform-reported conversions disagree with GA4/ecommerce, when you suspect Meta and Google are double-counting the same sales, or for a standing (monthly) reconciliation workbook that de-dups stacked credit against an order-ID truth set, normalizes attribution windows and currency, compares attribution models, and reads incrementality from a geo/holdout test. Not for the point-in-time R2 veto or RQS gate — use ad-account-auditor; not for the ROI/ROAS ratio math itself — use roi-calculator; not for organic dark-social share attribution or GA4 direct-traffic decomposition — use dark-social-attributor. 付费广告归因对账/去重/增量'

Sections: Attribution Reconciler, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### budget-pacing-monitor
Path: `ad/scale/budget-pacing-monitor/SKILL.md`

'Use when the user asks to "check pacing", "am I over/under-spending", "is this campaign on track to hit budget", or "why did spend spike/stall mid-flight"; returns a spend-vs-target-curve read, learning-phase status, an over/under-delivery call, and a reallocation trigger. Not for initial budget allocation — use budget-optimizer; not for choosing the bid strategy — use bid-strategy-planner; not for the RQS gate — use ad-account-auditor. 付费广告预算节奏监控/跑量过快过慢/在途配速'

Sections: Budget Pacing Monitor, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### fatigue-frequency-manager
Path: `ad/scale/fatigue-frequency-manager/SKILL.md`

'Use when the user asks to "is my ad fatiguing", "why is CTR dropping at scale", or "should I rotate creative / widen the audience"; reads frequency, CTR and CVR decay against an early-flight baseline and returns Rotate-creative / Widen-audience / Hold triggers with a per-ad-set fatigue read. Not for building the replacement creative — use ad-creative-builder; not for the RQS score or vetoes — use ad-account-auditor. 广告疲劳检测/频次管理/换素材还是扩人群'

Sections: Fatigue & Frequency Manager, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Decision Gate, Save Results, Reference Materials, Next Best Skill

### paid-measurement-loop
Path: `ad/scale/paid-measurement-loop/SKILL.md`

'Use when the user asks to "read back" a paid campaign change, "did this ad change work", or "compare ROAS/CPA before and after"; reads ROAS/CPA against a control over a fixed readback window and returns a Promote / Keep-testing / Rollback / Unproven readback decision with the math delegated to roi-calculator. Not for RQS scoring or veto adjudication — use ad-account-auditor; not for the ROI ratio math — use roi-calculator; not for cross-channel rollups — use performance-analyzer. 付费广告复盘/ROAS回看/投放效果归因'

Sections: Paid Measurement Loop, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### cold-outbound-sequencer
Path: `email/deliver/cold-outbound-sequencer/SKILL.md`

'Use when the user asks to "build a B2B cold-outbound sequence", "design reply-triage branching", "plan a domain warmup / sending throttle", or "make my outbound CAN-SPAM / opt-in compliant"; produces a multi-step outbound sequence with reply-triage branches (positive / objection / referral / not-now / opt-out), a warmup + send-throttle ramp schedule, jurisdiction opt-in/CAN-SPAM guardrails (guidance, not legal advice), and a SEND S-dimension read. Not for B2C lifecycle flows — use email-sequence-designer; not for the consent record — use consent-registry; not for computing EQS — use email-quality-auditor. B2B冷启动外联序列/回复分流/域名预热'

Sections: Cold Outbound Sequencer, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Decision Gates, Save Results, Reference Materials, Next Best Skill

### email-quality-auditor
Path: `email/deliver/email-quality-auditor/SKILL.md`

'Use when the user asks to "audit an email program" or "is this campaign safe to send"; runs a typed 20-item SEND profile with authentication, consent, opt-out, and claim veto checks on own evidence. Not for building deliverability setup — use deliverability-qa; not for designing lifecycle flows — use email-sequence-designer. 邮件质量审计/EQS评分/发送前放行'

Sections: Email Quality Auditor, When This Must Trigger, Quick Start, Skill Contract, Data Sources, Instructions, Runtime Reads, Runtime and Setup, Evidence and Scoring, §2 SEND Worked Examples, §3 SEND Guardrails, §5 SEND Translation, Report and Verdict, Validation Checkpoints, Persistence, Reference Materials, Next Best Skill

### inbox-placement-monitor
Path: `email/deliver/inbox-placement-monitor/SKILL.md`

'Use when the user asks to "track where my emails are actually landing after I send", "read my seed-list inbox vs spam vs promotions results", "trend my Gmail Postmaster / Microsoft SNDS reputation", or "did placement drop after my last send"; produces a per-provider inbox/spam/promotions placement read, a domain/IP reputation trend from Postmaster + SNDS, a send-over-send delta with named regressions, and a reusable SEND-S placement snapshot on your own exported telemetry. Not for the pre-send SPF/DKIM/DMARC auth pre-flight — use deliverability-qa; not for computing the EQS or running the vetoes — use email-quality-auditor. 邮件收件箱落点监测/收件箱vs垃圾邮件/Postmaster声誉趋势'

Sections: Inbox Placement Monitor, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### send-experiment-designer
Path: `email/deliver/send-experiment-designer/SKILL.md`

'Use when the user asks to "design an email A/B test", "set up a multivariate subject/CTA test", "run a send-time test", "build a hold-out group", or "is this email result statistically and practically material?"; produces a falsifiable hypothesis, one-variable-per-cell matrix, sample-size/MDE/duration/power plan, and an effect/uncertainty read from own ESP data. Applies only a precommitted owner-approved action rule; the helper never chooses a business action. Not for EQS/vetoes or writing the email. 邮件AB测试设计/多变量测试/发送时间测试/留出组/显著性判定'

Sections: Send Experiment Designer, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### dynamic-content-personalizer
Path: `email/engage/dynamic-content-personalizer/SKILL.md`

'Use when the user asks to "personalize the email", "add merge tags / dynamic content", "set up conditional blocks per segment", or "make first-name and product-recommendation fields fall back safely"; produces a merge-tag map with per-tag fallbacks, conditional-block rules with per-segment variations, a fallback-safety audit, and a PII guard on what may render, informing the SEND E (Engagement/personalization) dimension. Not for building the segments — use list-segment-builder; not for writing the base copy — use email-creative-builder; not for scoring EQS or running vetoes — use email-quality-auditor. 邮件个性化/合并标签/条件内容块/兜底默认值'

Sections: Dynamic Content Personalizer, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Decision Gate, Save Results, Reference Materials, Next Best Skill

### email-creative-builder
Path: `email/engage/email-creative-builder/SKILL.md`

'Use when the user asks to "write the email", "draft subject lines", or "build email creative"; produces the pre-click unit — subject-line variants + preheader, body copy, one clear CTA, and a plain-text alt — message-matched to the destination page and claims-ledger-aware. Not for pre-scoring or ranking subject-line variants (spam/truncation/render pre-score) — use subject-line-lab; not for scoring the email or computing EQS — use email-quality-auditor; not for the multi-step flow — use email-sequence-designer; not for the A/B test plan — use send-experiment-designer. 邮件文案/主题行/邮件创意'

Sections: Email Creative Builder, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Decision Gates, Save Results, Reference Materials, Next Best Skill

### email-render-builder
Path: `email/engage/email-render-builder/SKILL.md`

'Use when the user asks to "build the email HTML", "make this email responsive", "fix dark-mode rendering", or "QA the email across clients"; produces the coded HTML build — a responsive table layout, dark-mode + accessibility pass, a client-render matrix, image-block fallbacks, and a plain-text parity check. Not for writing the copy — use email-creative-builder; not for scoring the email or computing EQS — use email-quality-auditor. 邮件HTML/响应式邮件/暗色模式渲染'

Sections: Email Render Builder, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Decision Gates, Save Results, Reference Materials, Next Best Skill

### subject-line-lab
Path: `email/engage/subject-line-lab/SKILL.md`

'Use when the user asks to "generate subject line variants", "pre-score my subject lines", or "will this subject get truncated / trigger spam filters"; produces a labeled subject + preheader variant set and a per-variant heuristic pre-score card — spam-trigger flags, length/truncation across desktop + mobile, emoji-count, and the inbox preview render (from-name + subject + preheader) — before any test is run. Not for the body copy or CTA — use email-creative-builder; not for the A/B test design or significance read — use send-experiment-designer; not for the profile-weighted EQS or the S1/S2/N1/D1 vetoes — use email-quality-auditor. 邮件主题行生成/主题行预打分/截断与垃圾词检查'

Sections: Subject Line Lab, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Decision Gates, Save Results, Reference Materials, Next Best Skill

### email-sequence-designer
Path: `email/nurture/email-sequence-designer/SKILL.md`

'Use when the user asks to "design a welcome flow", "set up an abandoned-cart sequence", "build a light re-engagement branch inside a lifecycle flow", or "plan a cold-outbound sequence"; produces general lifecycle automation flows (welcome, cart, browse-abandon, post-purchase, in-flow re-engagement, B2B cold outbound) with trigger, step timing, branch/exit conditions, goal, frequency governance (send caps, quiet hours, fatigue guardrail), a sunset path, and a SEND N-dimension score. Not for the closed-loop win-back / re-consent (re-permission) program on a lapsed cohort — use reactivation-specialist; not for writing each email''s copy — use email-creative-builder; not for computing EQS or the N1 unsubscribe veto — use email-quality-auditor. 邮件自动化流程设计/购物车挽回/流失召回序列'

Sections: Email Sequence Designer, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Decision Gates, Save Results, Reference Materials, Next Best Skill

### newsletter-monetization-planner
Path: `email/nurture/newsletter-monetization-planner/SKILL.md`

'Use when the user asks to "monetize my newsletter", "build a sponsorship rate card", or "model paid-subscription revenue"; produces a revenue model (paid tiers, ad/sponsorship inventory + CPM/flat rate card, referral/boost loops), a list-growth ↔ revenue projection, and honest-offer / disclosure checks for the SEND-D lever. Not for scoring the whole program or running D1 — use email-quality-auditor; not for the return math — use roi-calculator; not for the post-click page — use landing-optimizer. 邮件newsletter变现/赞助刊例/付费订阅测算'

Sections: Newsletter Monetization Planner, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### preference-frequency-manager
Path: `email/nurture/preference-frequency-manager/SKILL.md`

'Use when the user asks to "build a preference center", "set up a frequency opt-down ladder", "give people a step-down instead of unsubscribe", or "design a topic/cadence preference page"; produces a preference-center field spec, a frequency/topic opt-down ladder (down-tier paths that substitute for a hard unsubscribe), a preference-to-suppression mapping, and a SEND N-dimension sub-item note on preference-center / frequency options offered. Not for the lifecycle flow map or cadence governance — use email-sequence-designer; not for the consent/suppression record itself — use consent-registry; not for computing EQS or ruling the N1 unsubscribe veto — use email-quality-auditor. 邮件偏好中心/降频阶梯设计/退订替代降档'

Sections: Preference & Frequency Manager, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Decision Gates, Save Results, Reference Materials, Next Best Skill

### reactivation-specialist
Path: `email/nurture/reactivation-specialist/SKILL.md`

'Use when the user asks to "build a win-back campaign", "re-engage lapsed subscribers", "run a re-permission / re-consent sweep", or "sunset my dead list"; produces a closed-loop reactivation program — a lapsed-cohort definition, a staged offer ladder, a re-consent (re-permission) capture step, and a sunset-confirm / suppression rule. Owns none of the SEND-N sub-item notes: engagement-decay / sunset is email-sequence-designer''s and preference-center / frequency options is preference-frequency-manager''s — this skill references those notes, it does not re-emit them. Not for the general lifecycle flows (welcome/cart/post-purchase) — use email-sequence-designer; not for the preference-center / opt-down ladder — use preference-frequency-manager; not for the consent record itself — use consent-registry; not for computing EQS or the N1 veto — use email-quality-auditor. 流失召回/重新授权/沉默用户清理'

Sections: Reactivation Specialist, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Decision Gates, Save Results, Reference Materials, Next Best Skill

### deliverability-qa
Path: `email/setup/deliverability-qa/SKILL.md`

'Use when the user asks to "run a deliverability pre-flight before I send", "check my SPF/DKIM/DMARC/BIMI", "why am I landing in spam / promotions", or "score my sender reputation and list hygiene"; runs the ONE-TIME pre-send SEND S1 authentication pre-flight and builds the SEND S (Sender-integrity / Deliverability) evidence read — DNS + DMARC-RUA auth, domain/IP reputation, inbox placement, content/link/render, and point-in-time bounce/complaint hygiene — using Pass/Partial/Fail/Unknown/N/A states and scoring only at complete applicable coverage. Not for the recurring hygiene trend — use list-hygiene-monitor; not for final EQS or veto verdicts — use email-quality-auditor; not for segments/suppression lists — use list-segment-builder. 邮件送达率预检/SPF DKIM DMARC认证/发件域声誉'

Sections: Deliverability QA, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### list-growth-designer
Path: `email/setup/list-growth-designer/SKILL.md`

'Use when the user asks to "grow my email list", "design a lead magnet / signup incentive", "set up double opt-in", or "plan a referral / recommendation loop"; produces a list-growth plan — acquisition channels, lead-magnet / incentive concepts, a compliant double-opt-in capture-flow spec, referral-loop mechanics, and subscriber-growth / cost-per-opt-in targets (labeled Estimated) — that feeds SEND-S (consent quality captured at acquisition) and SEND-N (lifecycle entry). Not for the signup page/popup UX itself — use landing-optimizer; not for recording the opt-in — use consent-registry; not for the confirmation-email copy — use email-creative-builder. 邮件列表增长/lead magnet/双重确认/推荐环'

Sections: List Growth Designer, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### list-hygiene-monitor
Path: `email/setup/list-hygiene-monitor/SKILL.md`

'Use when the user asks to "watch my list health over time", "flag decaying / unengaged subscribers on a schedule", "why is my open rate drifting down / bounces creeping up", or "build me a re-permission and prune worklist"; runs the scheduled SEND list-decay + suppression-drift watch — an engagement-recency cohort read (30/90/180/365-day), hard-bounce and spam-complaint trend vs benchmark, suppression-list growth/leakage check, and a segmented re-permission / sunset / prune worklist tied to SEND S (list hygiene) and E (engagement-decay) sub-items. Not for the one-time pre-send authentication pre-flight — use deliverability-qa; not for the consent/suppression record itself — use consent-registry; not for computing the EQS or enforcing vetoes — use email-quality-auditor. 邮件列表健康度监控/退订漂移/沉睡用户清理'

Sections: List Hygiene Monitor, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### list-segment-builder
Path: `email/setup/list-segment-builder/SKILL.md`

'Use when the user asks to "build email segments from my list", "make engaged / lapsed / RFM segments", "set up cart-abandoner or lifecycle-stage audiences", or "build a suppression list of unsubscribes and bounces"; turns the user''s OWN list/CRM/GA4/ecommerce export into behavioral, attribute, and lifecycle-stage segments plus a suppression list, with per-segment sizes labeled Measured/Estimated, informing the SEND E (Engagement/targeting) dimension. Not for scoring EQS or running vetoes — use email-quality-auditor; not for authentication or spam-content checks — use deliverability-qa. 邮件列表分群/生命周期分群/抑制名单/流失召回'

Sections: List Segment Builder, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### content-amplifier
Path: `influencer/activate/content-amplifier/SKILL.md`

'Use when the user asks to "amplify influencer content with paid media", "set up whitelisting or Spark Ads", "decide which posts to boost", "repurpose influencer content", "turn one video into multiple ads", or "build a UGC asset library"; produces (paid mode) a content-selection scorecard, a paid amplification strategy (whitelisting/boosting/dark posts), audience targeting, and a budget+optimization plan, or (repurpose mode) a rights-tracked content inventory, a 1-video-to-10+-asset repurposing map, per-format transformation specs, and a 30-day distribution plan. Not for gating whether a deliverable is publishable or FTC-compliant — use creator-content-auditor; not for the always-on brand posting calendar — use social-calendar-builder; not for drafting a net-new idea into platform-native packages — use social-creative-builder. 复用达人内容 / 内容放量.'

Sections: Content Amplifier, Mode selector, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Mode: paid, Mode: repurpose, Decision Gates, Example, Reference Materials, Save Results, Next Best Skill

### contract-helper
Path: `influencer/activate/contract-helper/SKILL.md`

'Use when the user asks to "draft an influencer contract", "review these agreement terms", or "build a partnership template"; produces a full influencer agreement framework (scope, compensation, usage rights, exclusivity, FTC disclosure), a clause-by-clause review with red flags, and a negotiation cheat sheet. Not for outreach negotiation before a deal exists — use outreach-manager. 达人合同/合作协议条款审查'

Sections: Contract Helper, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Example, Reference Materials, Next Best Skill, Related Skills

### creator-content-auditor
Path: `influencer/activate/creator-content-auditor/SKILL.md`

'Use when the user asks to "review this influencer content" or "check if this post meets brand guidelines"; runs the typed STAR pre-publish gate, scores Trust and Appeal on the deliverable, folds in the creator Suitability read, computes the profile-weighted SQS, checks the disclosure/claim/brand-safety and fraud/fake-engagement vetoes, and writes constructive revision feedback. Not for drafting the brief — use brief-generator; not for partnership terms — use contract-helper. 达人内容审核/发布前质检'

Sections: Creator Content Auditor, When This Must Trigger, Quick Start, Skill Contract, Data Sources, Instructions, Runtime Reads, Runtime and Setup, Evidence and Scoring, Creator Feedback, §2 STAR Worked Examples, §3 STAR Guardrails, §5 STAR Translation, Validation Checkpoints, Persistence, Reference Materials, Next Best Skill

### outreach-manager
Path: `influencer/activate/outreach-manager/SKILL.md`

'Use when the user asks to "write influencer outreach", "follow up with a creator", "pitch a journalist, hunter, or launch partner", or "negotiate partnership terms"; produces personalized pitches, multi-touch follow-up sequences, negotiation scripts with objection handling, and a status pipeline tracker — the shared outreach mechanics engine for creator, media/analyst, launch-partner, and social-selling / advocate-recruitment targets. Not for finalizing signed agreements — use contract-helper; not for media-list tiering, embargo terms, or press-release structure — use press-media-relations. 达人邀约建联/合作谈判话术'

Sections: Outreach Manager, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Runtime Reads, Procedure, Example, Outreach for `creator_ref: creator-042`, Personalization Points, Primary Message, Reference Materials, Next Best Skill, Related Skills

### landing-optimizer
Path: `influencer/report/landing-optimizer/SKILL.md`

'Use when the user asks to "optimize our landing page for influencer traffic", "fix our promo-code landing page", or "improve conversion from a creator campaign"; produces a message-match audit, page-structure and social-proof recommendations, a promo-code/CTA conversion plan, and an A/B test roadmap. Not for measuring campaign results after launch — use performance-analyzer. 落地页优化/达人流量转化提升'

Sections: Landing Optimizer, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Example, Reference Materials, Next Best Skill

### performance-analyzer
Path: `influencer/report/performance-analyzer/SKILL.md`

'Use when the user asks to "analyze influencer campaign performance", "compare influencers", or "find what content worked"; produces metric scorecards vs target and benchmark, platform/influencer/content rankings, engagement-quality and sentiment reads, conversion-attribution breakdowns, and ranked learnings. Not for dollar-level return math — use roi-calculator. 达人营销效果分析/投放复盘'

Sections: Performance Analyzer, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Example, Summer Skincare Campaign Performance Analysis — illustrative export-backed read, Reference Materials, Next Best Skill

### report-generator
Path: `influencer/report/report-generator/SKILL.md`

'Use when the user asks to "create a campaign report", "build an executive summary", or "deliver client results"; produces audience-tailored influencer marketing reports (executive, client, internal team) with data tables, narrative, key learnings, and recommendations. Not for raw metric computation — use performance-analyzer. 达人营销报告/结案汇报'

Sections: Report Generator, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Example, Holiday Campaign 2024: Executive Summary, Bottom Line: Campaign Exceeded the Supplied Targets ✅, Recommendation, Reference Materials, Next Best Skill

### roi-calculator
Path: `influencer/report/roi-calculator/SKILL.md`

'Use when the user asks to "calculate influencer ROI", "prove campaign value", or "what was our ROAS"; produces direct ROI/ROAS, earned media value, attribution-modeled revenue, LTV-based ROI, and a stakeholder-ready summary. Not for building the full slide/written report — use report-generator. 达人营销ROI计算/投资回报测算'

Sections: ROI Calculator, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Example, ROI Calculation Summary, Investment & Returns, ROI Results, Direct ROI — calculated on User-provided revenue basis, Earned Media Value, Cost Efficiency, Assessment: Positive arithmetic return on the supplied basis; profitability and causality unverified, Reference Materials, Next Best Skill

### audience-mapper
Path: `influencer/scout/audience-mapper/SKILL.md`

'Use when the user asks to "analyze my target audience", "build an audience profile for influencer targeting", "research a niche community", or "deep-dive a subculture before partnering with creators"; in audience mode produces demographic/psychographic profiles, a platform-priority matrix, named personas, and an influencer-selection criteria set, and in niche mode produces a community map, culture decode (language/norms/taboos), key-voice tiers, a Brand Fit Score, and a phased entry strategy. Not for finding specific creators to contract — use influencer-discovery; not for scoring a shortlist on Suitability — use fit-scorer. 目标受众画像/人群分析 · 细分社群/亚文化调研'

Sections: Audience Mapper, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, audience mode — steps A2–A9, niche mode — steps N2–N7, Save Results, Reference Materials, Next Best Skill

### fit-scorer
Path: `influencer/scout/fit-scorer/SKILL.md`

'Use when the user asks to "score this influencer", "rank these creators for our campaign", or "tell me which influencer is the best fit"; produces the typed STAR Suitability (S) read plus a separately labeled campaign-fit ranking without mixing campaign-specific commercial fit into the Suitability read. Not for finding new influencers — use influencer-discovery; not for sending outreach — use outreach-manager. 达人适配度评分/创作者筛选排名'

Sections: Fit Scorer, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Compact Example, Reference Materials, Next Best Skill, Related Skills

### influencer-discovery
Path: `influencer/scout/influencer-discovery/SKILL.md`

'Use when the user asks to "find influencers", "build an influencer list", or "discover creators in [niche]"; produces a multi-platform candidate pool, per-influencer evidence profiles, authenticity red-flag screening, and a Fit-readiness queue without action ranking. Not for STAR scoring or ranking a known shortlist — use fit-scorer. 达人挖掘/找达人/创作者名单'

Sections: Influencer Discovery, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Compact Example, Reference Materials, Next Best Skill, Related Skills

### trend-spotter
Path: `influencer/scout/trend-spotter/SKILL.md`

'Use when the user asks to "find trending topics", "what trends should my brand jump on", or "time a campaign around a cultural moment"; produces a ranked trend report with brand-fit scores, format calls (rising/peak/declining), a cultural calendar, and go/skip recommendations. Not for finding the creators to run those trends — use influencer-discovery; not for building the brand posting calendar from a go verdict — use social-calendar-builder. 热点趋势洞察/借势营销'

Sections: Trend Spotter, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Example, Reference Materials, Next Best Skill

### brief-generator
Path: `influencer/target/brief-generator/SKILL.md`

'Use when the user asks to "create an influencer brief" or "write a campaign brief"; produces a structured creator brief with deliverables, key messages, creative direction, timeline, disclosure rules, and compensation terms. Not for choosing how to split spend across creators — use budget-optimizer. 达人合作简报/创作者BF'

Sections: Brief Generator, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Example, Reference Materials, Next Best Skill

### budget-optimizer
Path: `influencer/target/budget-optimizer/SKILL.md`

'Use when the user asks to "allocate my influencer budget", "optimize spend across tiers", or "compare budget scenarios"; produces a tier/platform/content allocation table, ROI and CPM/CPE projections, scenario comparisons, and mid-campaign reallocation moves. Not for building the full campaign plan — use campaign-planner. 达人预算分配/投放预算优化'

Sections: Budget Optimizer, Quick Start, Skill Contract, Handoff Summary, Cross-discipline: ad spend allocation, Data Sources, Instructions, Example, Budget Allocation: $30,000 Skincare Launch, Evidence request, Reference Materials, Next Best Skill

### campaign-planner
Path: `influencer/target/campaign-planner/SKILL.md`

'Use when the user asks to "plan an influencer campaign", "build a campaign blueprint", "track or close a creator campaign", or "record a late campaign correction"; produces the plan and, when requested, a non-canonical evidence tracker with scoped identity, publication, reconciliation, close, and reopen receipts. Not for individual creator briefs — use brief-generator; not for overall product launches without creators — use launch-tier-planner; not for sending, publishing, amplifying, or paying — use the owning execution workflow. 达人营销策划/种草方案/活动追踪与关账'

Sections: Campaign Planner, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Example, Reference Materials, Next Best Skill

### competitor-tracker
Path: `influencer/target/competitor-tracker/SKILL.md`

'Use when the user asks to "track competitor influencer marketing", "see who my rivals partner with", or "benchmark my influencer program"; produces a competitor partnership roster, campaign and content-strategy breakdown, performance estimates, and a gap/opportunity list. Not for finding your own new creators — use influencer-discovery. 竞品达人合作追踪/竞品营销分析'

Sections: Competitor Tracker, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Worked Example, Reference Materials, Next Best Skill

### launch-asset-packager
Path: `launch/assemble/launch-asset-packager/SKILL.md`

'Use when the user asks to "package the launch assets", "build a press kit", or "prep the store listing and go-live checklist"; produces a tier-scoped launch asset manifest with production status — a press kit spec (factsheet, description, history, features, videos, images, logo and icon, awards, contact), demo script and screenshot specs, a launch FAQ, dual-store listing metadata drafts against the official character budgets (per App Store Connect / Play Console documentation), and a technical go-live checklist manifest (robots flip, sitemap, OG tags, analytics verification — execution stays with technical-seo-checker and serp-markup-builder). Not for the message copy itself — use message-house-builder or content-writer; not for landing page UX — use landing-optimizer; not for keyword research beyond the store surfaces — use keyword-research. 发布资产打包/press kit/商店listing规格/上线检查清单'

Sections: Launch Asset Packager, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### message-house-builder
Path: `launch/assemble/message-house-builder/SKILL.md`

'Use when the user asks to "build a message house", "write a PR-FAQ for our launch", or "define the launch narrative and value pillars"; derives from the positioning canvas a message house — tagline, one-liner, three value pillars, per-persona proof points (each labeled Measured / User-provided / [needs source]) — plus a working-backwards PR-FAQ narrative spine (launch-day tense, empty-chair test, five external + five internal FAQs) and per-channel message angle packs (angles, not finished copy). Not for the positioning canvas itself — use positioning-mapper; not for finished blog posts or pages — use content-writer; not for ad or email units — use each discipline creative builder; not for claim adjudication — use offer-claims-registry. 消息屋/PR-FAQ/价值支柱/发布叙事'

Sections: Message House Builder, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### pricing-packaging-planner
Path: `launch/assemble/pricing-packaging-planner/SKILL.md`

'Use when the user asks to "plan launch pricing", "design pricing tiers / packaging", or "set up a launch discount / early-bird offer"; produces a launch pricing and packaging plan — tier structure and naming, a value-to-price map aligned to the message house, a launch-offer ladder with a true deadline reason, beta / early-adopter pricing with a post-launch graduation path, and guarantee / refund terms — with every price claim and offer term submitted to memory/events/claims.ndjson. Not for the canonical offer / claim record — use offer-claims-registry; not for paid-newsletter subscription economics — use newsletter-monetization-planner; not for ad bidding — use bid-strategy-planner. 发布定价/梯度打包/早鸟优惠/保证设计'

Sections: Pricing Packaging Planner, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### sales-enablement-kit
Path: `launch/assemble/sales-enablement-kit/SKILL.md`

'Use when the user asks to "build battle cards", "prep the sales team for launch", or "write the internal launch FAQ"; produces the internal enablement kit for a sales-led launch — battle cards vs each named alternative (where we win / where they win / trap questions, every fact traceable), a sales talk track derived from the PR-FAQ spine, an objection-handling table (objection → response → evidence), internal FAQ + CS macros, and an internal launch announcement with embargo discipline. Not for the external message house — use message-house-builder; not for competitor tracking itself — use competitor-tracker or competitor-analysis; not for outbound sequences — use cold-outbound-sequencer. 销售赋能/battle card/销售叙事/异议处理/内部FAQ'

Sections: Sales Enablement Kit, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### community-launch-runner
Path: `launch/mobilize/community-launch-runner/SKILL.md`

'Use when the user asks to "launch on Product Hunt / Hacker News", "prepare community or directory launch submissions", or "plan the launch submission waves"; produces per-platform submission packages — a Product Hunt tagline / gallery / first-comment skeleton, a factual Show HN title and text, per-subreddit posts with a self-promotion rules table, tiered directory waves, and a regional channel matrix including Chinese communities — plus a platform red-line check (never solicit votes or organize voting rings) and T-0 submission-status lines for the launch registry. Not for paid amplification — use content-amplifier; not for creator channels — use campaign-planner; not for launch telemetry readouts — use launch-monitor; not for ongoing community presence or pre-launch karma-building outside the launch window — use participation-warmup-planner. 社区发布/PH提交包/Show HN/目录波次/平台红线/中文渠道'

Sections: Community Launch Runner, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### launch-day-conductor
Path: `launch/mobilize/launch-day-conductor/SKILL.md`

'Use when the user asks to "run my launch day", "build a launch day runbook / war room", or "decide CONTINUE or ROLLBACK after the push"; produces a pre-conditions gate check (launch-readiness-auditor SHIP verdict + the authoritative date in launch-registry — missing either stops the skill), a dated hour-blocked runbook with owners (morning irreversible pushes, daytime monitoring loop, evening consolidation), a forced observation-window verdict after every irreversible action against pre-declared kill criteria, a P0-P3 incident ladder with rollback playbooks, and T-0 status lines for the registry proposal protocol. Not for channel submission content and platform rules — use community-launch-runner; not for media replies — use press-media-relations. 发布日runbook/作战室/观察窗/回滚裁决/发布日指挥'

Sections: Launch Day Conductor, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### launch-readiness-auditor
Path: `launch/mobilize/launch-readiness-auditor/SKILL.md`

'Use when the user asks to "audit our launch plan", "are we ready to launch", or evaluate launch execution/outcomes; runs one typed RAMP preflight, execution, or outcome profile without mixing time horizons. Not for recording launch state — use launch-registry; not for running launch day — use launch-day-conductor. 发布就绪审计/RAMP分阶段评估/发布前放行'

Sections: Launch Readiness Auditor, When This Must Trigger, Quick Start, Skill Contract, Data Sources, Instructions, Runtime Reads, Runtime and Setup, Profile Procedure, §2 RAMP Worked Examples, §3 RAMP Guardrails, §5 RAMP Translation, Report and Verdict, Validation Checkpoints, Persistence, Reference Materials, Next Best Skill

### press-media-relations
Path: `launch/mobilize/press-media-relations/SKILL.md`

'Use when the user asks to "build a media list for my launch", "write a launch press release", or "pitch press under embargo"; produces a three-tier media and analyst list (Tier 1 exclusive candidates, Tier 2 vertical press, Tier 3 communities and newsletters), an embargo pitch timing skeleton keyed to the launch-registry date, a press-release draft in standard structure with no fabricated quotes or numbers, and an analyst briefing outline. Not for press-kit assets — use launch-asset-packager; not for follow-up sequence mechanics — use outreach-manager; not for post-launch news-echo monitoring — use launch-monitor. 媒体名单/禁运期pitch/新闻稿/分析师简报'

Sections: Press Media Relations, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### launch-feedback-synthesizer
Path: `launch/prove/launch-feedback-synthesizer/SKILL.md`

'Use when the user asks to "triage launch feedback", "cluster reviews, comments, and board posts into themes", or "set up a you asked, we shipped loop"; produces a feedback theme digest (frequency, severity, representative quotes per theme), an open→planned→started→completed/declined status loop with duplicate-merge and notification rules, shipped-change announcement material, and a compliant social-proof harvest protocol (never incentivized store reviews). Not for repurposing or amplifying the harvested proof — use content-amplifier; not for executing testimonial outreach threads — use outreach-manager. 反馈分诊/状态环/社证收割/评测合规'

Sections: Launch Feedback Synthesizer, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### launch-monitor
Path: `launch/prove/launch-monitor/SKILL.md`

'Use when the user asks to "monitor my launch", "track our Product Hunt / Hacker News ranking", or "watch the launch window"; runs the T-0 to T+30 window watch — pre-launch instrumentation verification (UTM/event checks, the upstream of RAMP P1), HN rank/points/comments polling with a comments-over-points flamewar early-warning (Estimated heuristic), PH votes/featured status, store charts and reviews, news echo, D0/W1/M1 KPI snapshots vs targets, spike-vs-sustain and owned-capture reads, and alert thresholds against the launch-tier KPI targets. Not for launch-day go/rollback calls — use launch-day-conductor; not for metric deep-dives — use performance-analyzer; not for SEO rank tracking — use rank-tracker. 发布监控/排名轮询/火焰战比/spike-sustain'

Sections: Launch Monitor, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### launch-retro-analyzer
Path: `launch/prove/launch-retro-analyzer/SKILL.md`

'Use when the user asks to "run a launch retro / post-mortem", "compare launch results vs targets by channel", or "decide what to keep or kill for the next launch"; produces a structured D1/W1/M1 retrospective — a per-channel actual-vs-target table (UTM-attributed own analytics as the truth column, platform self-reported numbers as reference, every figure labeled Measured / User-provided / Estimated), a 5-Whys chain on the single largest miss, keep / kill / change decisions per channel, 3-5 actionable learnings for the next launch, and an outcome snapshot submitted to the launch registry. Not for return math (CPA / ROI) — use roi-calculator; not for the stakeholder-facing report writeup — use report-generator; not for a metric deep-dive — use performance-analyzer. 发布复盘/渠道归因/5-Whys/keep-kill'

Sections: Launch Retro Analyzer, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### momentum-planner
Path: `launch/prove/momentum-planner/SKILL.md`

'Use when the user asks to "keep the launch momentum going after launch week", "plan a changelog / release-notes cadence as GTM", or "is this update worth a relaunch"; produces a T+1→T+30 momentum plan — a launch-moment calendar (milestone / shipped-loop / badge moments only), announcement-tier routing (major = full-channel, medium = targeted, minor = changelog-only), a relaunch legitimacy call, spike-to-owned handoff briefs, and the next Tier-1 moment with launch-stacking spacing. Not for the 30-day content-reuse map or paid amplification execution — use content-amplifier; not for planning the next launch end to end — use launch-tier-planner. 抗第二周断崖/changelog-as-GTM/relaunch/下一发布时刻'

Sections: Momentum Planner, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### early-access-designer
Path: `launch/research/early-access-designer/SKILL.md`

'Use when the user asks to "design an early access program", "set up a waitlist and beta stages", or "define beta graduation criteria"; produces a waitlist→concept→alpha→beta→GA stage ladder with per-stage purpose and opt-in semantics, quantified graduation criteria per stage (labeled Estimated), a cohort-gating and invite-throttling plan, tester recruitment with launch-day social-proof prep, a feedback-loop spec where every status change notifies its subscribers, and a referral-loop mechanism spec (invite codes, anti-abuse). Not for waitlist acquisition strategy or the capture-flow spec — use list-growth-designer; not for the canonical stage record — use launch-registry. waitlist/内测阶梯/抢先体验/毕业标准/反馈闭环'

Sections: Early Access Designer, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### launch-tier-planner
Path: `launch/research/launch-tier-planner/SKILL.md`

'Use when the user asks to "plan my launch tier", "how big should this launch be", or "build a launch risk register with kill criteria"; produces a tier decision (Tier 1 flagship all-channel / Tier 2 targeted / Tier 3 changelog-level), a launch-type declaration (new-product / feature / relaunch / partnership with co-marketing split), an effort calibration matrix (tier to channel intensity and asset scope), D0/W1/M1 KPI targets (labeled Estimated), a risk register (likelihood x blast-radius, owners, mitigations, kill criteria / rollback thresholds), and a T-8w to T+4w timeline skeleton. Not for picking the launch date or window — use launch-window-planner; not for creator-channel launch campaigns — use campaign-planner. 发布分级/发布类型/风险登记册/kill criteria'

Sections: Launch Tier Planner, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### launch-window-planner
Path: `launch/research/launch-window-planner/SKILL.md`

'Use when the user asks to "pick a launch date", "plan the launch window", or "set the embargo and lift time"; produces a candidate-window comparison table (conflict / tailwind / risk per window) built from industry-event cycles and the competitor launch calendar, a launch-week vs rolling-release format call, store-review buffer padding (labeled Estimated), and an embargo window definition (lift moment + timezone) submitted to the launch registry as a candidate. Not for judging the cultural moment itself — use trend-spotter; not for launch-day execution — use launch-day-conductor. 发布择时/发布窗口/竞品日历/禁运期窗口/审核缓冲'

Sections: Launch Window Planner, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### positioning-mapper
Path: `launch/research/positioning-mapper/SKILL.md`

'Use when the user asks to "map our positioning", "name our competitive alternatives", or "pick a beachhead segment for the launch"; produces a Dunford-style positioning canvas — named competitive alternatives (including spreadsheet and status quo), unique attributes (verifiable, or routed to the claims ledger), value themes (attribute→benefit→value chains), a target beachhead segment scored on serviceability / pain intensity / reachability, and a one-sentence onlyness statement — the sole upstream of the message house and the entity-signal source for the canonical entity profile. Not for the message house or per-channel launch copy — use message-house-builder; not for audience/persona profiling itself — use audience-mapper; not for SEO keyword positioning — use keyword-research. 定位画布/竞争替代品/独特价值/滩头细分'

Sections: Positioning Mapper, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### brand-language-codifier
Path: `narrative/architect/brand-language-codifier/SKILL.md`

'Use when the user asks to "codify our brand voice", "define naming rules for our products and tiers", or "write the tone-of-voice guide with banned phrases"; produces the brand-level voice canon (register, tone spectrum, banned-phrase list, few-shot examples drawn only from the brand''s own published material) and the naming tax (product / feature / tier naming rules plus approved and banned terms) that seeds the narrative-registry canon and that every channel''s voice adaptation points up to. Not for per-platform voice adaptation — use channel-registry''s voice-dossier; not for finished copy or blog posts — use content-writer; not for the message hierarchy itself — use message-system-architect; not for claim adjudication — use offer-claims-registry. 品牌语气/词汇表/命名税/禁用词/品牌语言规范'

Sections: Brand Language Codifier, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### message-system-architect
Path: `narrative/architect/message-system-architect/SKILL.md`

'Use when the user asks to "author our durable brand message hierarchy", "build the brand message house that seeds the canon", or "define the main narrative, three pillars, and tagline for the whole brand"; produces the DURABLE brand message system — main narrative, three value pillars, per-persona proof points (each labeled Measured / User-provided / ''[needs source]''), and the tagline/one-liner — that seeds the narrative-registry canon and from which every per-launch house derives. Not for a single launch''s message house or PR-FAQ — use message-house-builder; not for claim adjudication — use offer-claims-registry; not for the change-narrative arc itself — use strategic-narrative-designer. 品牌消息屋/主叙事/三支柱/标语/持久叙事 canon'

Sections: Message System Architect, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### story-bank-builder
Path: `narrative/architect/story-bank-builder/SKILL.md`

'Use when the user asks to "build a story bank", "collect our origin and customer stories", or "assemble reusable proof stories for the message"; assembles reusable narrative units — origin, founder, customer, transformation, and proof stories — each tagged to a claims-ledger ID and a message-house pillar, with every proof labeled Measured / User-provided / [needs source]. Not for authoring the message house or pillars — use message-system-architect; not for brand voice or naming rules — use brand-language-codifier; not for finished long-form prose — use content-writer; not for adjudicating whether a proof is true — use offer-claims-registry. 品牌故事库/起源客户转化/证据故事单元'

Sections: Story Bank Builder, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### strategic-narrative-designer
Path: `narrative/architect/strategic-narrative-designer/SKILL.md`

'Use when the user asks to "design our change narrative", "build the old-world-to-new-game story arc", or "frame the shift our category is undergoing"; produces a Raskin-style strategic narrative arc — old world → the undeniable shift → winners vs losers under the new rules → the promised land → proof the promised land is real — derived from the positioning truth set and the belief/objection map, feeding the TALE Architecture arc sub-item. Every proof beat is labeled Measured / User-provided / [needs source] and this skill never adjudicates a claim. Not for the message house hierarchy — use message-system-architect; not for the pitch deck narrative — use pitch-narrative-builder; not for claim substantiation — use offer-claims-registry. 变革叙事弧/旧世界/应许之地/战略叙事结构'

Sections: Strategic Narrative Designer, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### message-test-designer
Path: `narrative/evaluate/message-test-designer/SKILL.md`

'Use when the user asks to "test our messaging before we scale it", "design a message-market-fit panel", or "run a 5-second comprehension test on our new tagline"; produces a message-test design spec — hypothesis, panel and recruit criteria, comprehension / 5-second / message-market-fit (Wynter-style) protocols, stimulus set drawn from the canon, success thresholds, and a stop/revise decision rule — for the TALE Evaluate phase so the message is validated before any paid scale. It designs the test; it never runs the experiment or adjudicates a claim. Not for running the panel or A/B experiment — use send-experiment-designer or ad-test-designer; not for analyzing the results — use performance-analyzer; not for authoring the message itself — use message-system-architect. 消息测试/理解度测试/面板设计/五秒测试/消息市场契合'

Sections: Message Test Designer, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### narrative-drift-monitor
Path: `narrative/evaluate/narrative-drift-monitor/SKILL.md`

'Use when the user asks to "check if our surfaces have drifted from the canon", "watch for competitor repositioning", or "define when we should reposition"; produces a drift report — self-drift per flagship surface vs the narrative-registry canon over time (via wayback.py, change history Measured with as-of dates), competitor-repositioning alerts, an explicit repositioning-trigger condition set, and a D1/W1/M1 message-shift retro (intended vs actual pull-through, evidence-labeled) — feeding the TALE L drift-audit sub-items and the narrative-whiplash guardrail fact base. Not for the first-time consistency check before a surface ships — use narrative-cascade-planner; not for computing the TALE profile result or running the vetoes — use narrative-quality-auditor; not for echo-rate / AI-answer resonance measurement — use narrative-resonance-monitor. 自漂移监测/竞品重定位告警/重定位触发/叙事漂移复盘'

Sections: Narrative Drift Monitor, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### narrative-quality-auditor
Path: `narrative/evaluate/narrative-quality-auditor/SKILL.md`

'Use when the user asks to "audit our brand narrative" or "is this message on-canon"; runs separate typed TALE truth, system, or effectiveness profiles and never averages them into one composite. Checks differentiation, canon, landing consistency, and evidence integrity. Not for launch readiness — use launch-readiness-auditor; not for social operations — use social-quality-auditor. 品牌叙事分层审计/发布前一致性放行'

Sections: Narrative Quality Auditor, When This Must Trigger, Quick Start, Skill Contract, Data Sources, Instructions, Runtime Reads, Runtime and Setup, Profile Procedure, §2 TALE Worked Examples, §3 TALE Guardrails, §5 TALE Translation, Report and Verdict, Validation Checkpoints, Persistence, Reference Materials, Next Best Skill

### narrative-resonance-monitor
Path: `narrative/evaluate/narrative-resonance-monitor/SKILL.md`

'Use when the user asks to "measure how our narrative is landing", "track echo rate against our canon lexicon", or "check how AI answer engines describe our brand"; produces a resonance report — echo rate (overlap of market language with the narrative-registry canon lexicon, method declared), AI-answer perception via tavily.py --answer (proxy-labeled), share-of-voice on a locked competitor panel (reusing share-of-voice-tracker), and resonance signals from bluesky.py / gdelt.py / pageviews.py — every number labeled Measured / proxy / User-provided, feeding the TALE E dimension and the upstream of the E1 evidence-integrity veto. Not for rebuilding share-of-voice machinery — use share-of-voice-tracker; not for own-site GA4/GSC analytics — use performance-monitor; not for scoring TALE profile result — use narrative-quality-auditor; not for adjudicating claims — use offer-claims-registry. 回声率/AI回答感知/份额之声/共鸣信号'

Sections: Narrative Resonance Monitor, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### narrative-cascade-planner
Path: `narrative/land/narrative-cascade-planner/SKILL.md`

'Use when the user asks to "plan how our narrative lands on every surface", "write per-surface message-match specs", or "brief each creative builder from the canon"; maps the narrative-registry canon onto every flagship surface (homepage, pricing, store listing, sales deck, social bio, docs, email) as a per-surface message-match spec — what claim, pillar, proof, and objection reframe each surface must carry — and cuts a handoff brief to each discipline''s creative builder (content-writer, ad-creative-builder, email-creative-builder, social-creative-builder, message-house-builder), so the same story lands consistently everywhere. Not for writing the finished surface copy — use each discipline creative builder; not for the tier-scoped launch asset manifest — use launch-asset-packager; not for scoring cross-surface consistency — use narrative-quality-auditor; not for claim adjudication — use offer-claims-registry. 叙事落地/逐面消息一致/创意交接简报/画布传导'

Sections: Narrative Cascade Planner, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### narrative-enablement-kit
Path: `narrative/land/narrative-enablement-kit/SKILL.md`

'Use when the user asks to "make everyone tell the same story", "write our elevator pitch ladder", or "build a spokesperson Q&A and approved boilerplate pack"; derives from the narrative-registry canon, message house, and brand voice a repeatable enablement kit — an elevator ladder (10-second / 30-second / 2-minute), a spokesperson Q&A (tough questions with on-canon answers), an approved boilerplate/bio pack (25 / 50 / 100-word), and a do/don''t language sheet — so sales, support, founders, and partners repeat one consistent story. Not for the launch-day runbook — use launch-day-conductor; not for finished per-channel copy — use content-writer or each discipline creative builder; not for launch-window battle cards — use sales-enablement-kit; this kit never adjudicates a claim. 叙事赋能包/电梯梯度/发言人问答/审定样板/该说不该说'

Sections: Narrative Enablement Kit, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### pitch-narrative-builder
Path: `narrative/land/pitch-narrative-builder/SKILL.md`

'Use when the user asks to "build our pitch deck narrative", "write a fundraising story", or "structure the sales pitch narrative"; derives from the narrative canon a company pitch/deck narrative — problem → the undeniable shift → product-as-hero → proof → the ask — as a slide-beat outline (one narrative beat per slide, with the claim ID each proof beat rests on), for both a sales pitch and a fundraising deck. Every proof beat is labeled Measured / User-provided / ''[needs source]'' and unverified ones route to the claims candidates. Not for the launch-window battle cards and talk track — use sales-enablement-kit; not for the durable message hierarchy or the arc itself — use message-system-architect / strategic-narrative-designer; not for finished deck visual design — out of scope; not for claim adjudication — use offer-claims-registry. 路演叙事/融资故事/销售 pitch/幻灯节拍'

Sections: Pitch Narrative Builder, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### proof-point-packager
Path: `narrative/land/proof-point-packager/SKILL.md`

'Use when the user asks to "package our proof points", "build reusable stat cards and case snippets", or "put proof where each pillar makes its claim"; turns claims-ledger-approved proofs into reusable proof modules — stat cards, case snippets, testimonial blocks, comparison proofs — each pinned to a message-house pillar and the ledger claim ID it substantiates, and flags any pillar making a claim with no approved proof behind it. Never adjudicates a proof: unverified or ledger-absent proofs are marked ''[needs source]'' and routed to the claims candidates. Not for adjudicating or substantiating claims — use offer-claims-registry; not for fabricating a benchmark to fill a gap — a missing proof is flagged, not invented; not for scoring narrative quality — use narrative-quality-auditor. 证据模块/证据卡/客户案例/主张对齐'

Sections: Proof Point Packager, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### audience-belief-mapper
Path: `narrative/trace/audience-belief-mapper/SKILL.md`

'Use when the user asks to "map what our buyers believe", "capture the objections we keep hearing", or "find the switching forces that move the beachhead"; produces a belief map of the beachhead — held beliefs and mental models, the recurring objections and their reframes, and the JTBD four forces (push of the problem, pull of the new, anxiety of switching, habit of the present) — each item sourced from interviews or win-loss notes (User-provided) and labeled Measured / User-provided / Estimated, with any unverified quote or comparative claim marked "[needs source]" and routed to the claims candidates, never adjudicated here. Not for demographic or persona profiling — use audience-mapper; not for the positioning canvas — use positioning-truth-tracer. 受众信念/异议地图/切换四力/流失语言'

Sections: Audience Belief Mapper, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### category-narrative-mapper
Path: `narrative/trace/category-narrative-mapper/SKILL.md`

'Use when the user asks to "map the category narrative", "tear down how competitors tell their story", or "find the language conventions in our market"; produces a category narrative map — the dominant stories and points of view in the category, its language conventions and framing clichés, and a per-competitor narrative teardown (arc, claimed onlyness, proof pattern) plus how each rival''s messaging has shifted over time (scraped copy vs archived copy). Not for the positioning canvas itself — use positioning-mapper; not for the beachhead''s beliefs and objections — use audience-belief-mapper; not for SERP keyword targeting — use keyword-research; not for claim adjudication — use offer-claims-registry. 品类叙事/竞争叙事拆解/语言惯例/叙事演变'

Sections: Category Narrative Mapper, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### narrative-baseline-mapper
Path: `narrative/trace/narrative-baseline-mapper/SKILL.md`

'Use when the user asks to "map what our surfaces say today", "inventory our current messaging", or "find the gap between what we say and what we mean"; produces the narrative baseline — a surface-by-surface inventory of what every owned touchpoint (homepage, pricing, docs, decks, social bios, email footers) claims RIGHT NOW, each line labeled Measured / User-provided / Estimated, plus a per-surface gap read vs the intended message and the drift-baseline snapshot the Evaluate phase measures future drift against. Not for authoring the canon — use message-system-architect; not for scoring the surfaces or running the vetoes — use narrative-quality-auditor. 现状叙事盘点/各触点口径/意图差距/漂移基线'

Sections: Narrative Baseline Mapper, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### positioning-truth-tracer
Path: `narrative/trace/positioning-truth-tracer/SKILL.md`

'Use when the user asks to "check our positioning against what we can actually ship", "trace which differentiators we can defend", or "reconcile the positioning canvas with the claims ledger"; reconciles the reused positioning canvas against the shippable stage and the claims ledger to produce a differentiation truth set — every differentiating claim verifiable or marked ''[needs source]'' — that TALE-T1 is judged against. Not for building the canvas — use positioning-mapper; not for adjudicating claims — use offer-claims-registry; not for authoring the message house — use message-system-architect. 定位真相/差异化校准/可交付现实/主张核对'

Sections: Positioning Truth Tracer, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### channel-registry
Path: `protocol/channel-registry/SKILL.md`

'Use when the user asks to register/query a social channel, record channel state, cadence, governance, voice adaptation, UGC permission, or advocacy facts; curates them through the append-only channels event stream and derived views. Not for ECHO scoring — use social-quality-auditor; not for channel selection — use channel-portfolio-planner. 渠道台账/账号档案/UGC授权记录'

Sections: Channel Registry, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Runtime Reads, Procedure, Save Results, Reference Materials, Next Best Skill

### consent-registry
Path: `protocol/consent-registry/SKILL.md`

'Use when the user asks to "log this subscriber''s opt-in", record unsubscribes/complaints, or query lawful basis; curates pseudonymous consent facts through the append-only consent stream and applies suppression/erasure tombstones immediately. Not for SEND scoring — use email-quality-auditor; not for building segments — use list-segment-builder. 订阅同意台账/实时退订抑制/合法性依据登记'

Sections: Consent Registry, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Runtime Reads, Procedure, Save Results, Reference Materials, Next Best Skill

### creator-registry
Path: `protocol/creator-registry/SKILL.md`

'Use when the user asks "what did we pay this creator last time" or to "update the creator roster"; curates creator identity, rate, rights, exclusivity, compliance-event, and performance facts through the append-only creators event stream. Not for scoring fit — use fit-scorer; not for reviewing content — use creator-content-auditor. 创作者档案/达人名册'

Sections: Creator Registry, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Runtime Reads, Procedure, Save Results, Reference Materials, Next Best Skill

### entity-registry
Path: `protocol/entity-registry/SKILL.md`

'Use when the user asks to "optimize entity presence", reconcile an entity identity, or update canonical Knowledge Graph facts; audits and maintains machine-facing identity, sameAs, schema, disambiguation, and AI-recognition evidence through the entities registry. Not for page-level AI-citation readiness - use geo-content-optimizer; not for human-facing brand canon - use narrative-registry. 实体注册/知识图谱'

Sections: Entity Registry, Quick Start, Skill Contract, Layer Boundary, Handoff Summary, Data Sources, Decision Gates, Instructions, Runtime Reads, Procedure, Save Results, Reference Materials, Next Best Skill

### launch-registry
Path: `protocol/launch-registry/SKILL.md`

'Use when the user asks to "log this launch", query a launch date/embargo, record a stage transition, or update submissions/outcomes; curates launch facts through the append-only launches event stream with optimistic revisions and derived dossier/calendar views. Not for RAMP scoring — use launch-readiness-auditor; not for planning tier/window — use launch-tier-planner. 发布台账/发布日历/阶段与禁运期记录'

Sections: Launch Registry, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Runtime Reads, Procedure, Save Results, Reference Materials, Next Best Skill

### memory-management
Path: `protocol/memory-management/SKILL.md`

'Use when the user asks to "remember project context", review saved findings, initialize runtime memory, archive stale work, reconcile notes, or erase a subject; manages authorized HOT/WARM/COLD working memory across all disciplines while preserving registry event ownership and privacy controls. Not for changing canonical registry facts - route those through the owning registry. 项目记忆/跨会话'

Sections: Memory Management, Quick Start, Skill Contract, Authority Order, Handoff Summary, Data Sources, Decision Gates, Instructions, Runtime Reads, 1. Initialize, 2. Query, 3. Capture and Promote, 4. Demote and Archive, 5. Consolidate, 6. Audit Artifacts, 7. Privacy and Erasure, Hook Integration, Save Results, Reference Materials, Next Best Skill

### narrative-registry
Path: `protocol/narrative-registry/SKILL.md`

'Use when the user asks to record/query the brand narrative canon, tagline, message hierarchy, voice/naming rules, or a canon re-version; curates complete versioned canon events through the append-only narrative stream and derived views. Not for TALE scoring — use narrative-quality-auditor; not for authoring the system — use message-system-architect. 品牌叙事台账/canon 记录/语气与命名规范'

Sections: Narrative Registry, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Runtime Reads, Procedure, Downstream Dependency, Save Results, Reference Materials, Next Best Skill

### offer-claims-registry
Path: `protocol/offer-claims-registry/SKILL.md`

'Use when the user asks to "register this claim", "log our current offers", or "where is the proof for this figure"; curates claim wording, evidence, disclosures, terms, review dates, and live offers through the append-only claims event stream. Not for scoring claim vetoes — use the relevant auditor; not for writing ad copy — use ad-creative-builder. 广告声明台账/优惠信息登记/证据溯源'

Sections: Offer & Claims Registry, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Runtime Reads, Procedure, Save Results, Reference Materials, Next Best Skill

### domain-authority-auditor
Path: `seo-geo/evaluate/domain-authority-auditor/SKILL.md`

'Use when auditing domain authority, trust, or citation credibility; runs a peer-relative 40-item CITE profile with evidence coverage and verified manipulation/penalty veto checks. Not for page-level content quality — use content-quality-auditor; not for backlink profiling alone — use offsite-signal-analyzer. 域名权威/网站可信度'

Sections: Domain Authority Auditor, When This Must Trigger, Quick Start, Skill Contract, Instructions, Runtime Reads, Runtime Contract, Required Setup, Data Sources, Evidence Procedure, Report, Verdict Rules, §2 CITE Worked Examples, §3 CITE Guardrails, §5 CITE Translation, Persistence, Validation Checkpoints, Reference Materials, Next Best Skill

### offsite-signal-analyzer
Path: `seo-geo/evaluate/offsite-signal-analyzer/SKILL.md`

'Use when the user asks to "analyze backlinks", "analyze my off-site signals", or "track AI traffic / ChatGPT / Perplexity referrals"; profiles referring domains, anchor-text mix, toxic links, and disavow candidates (backlinks mode) or isolates AI-assistant referral sessions in GA4/GSC/logs and reports their trend, landing pages, and AI-vs-organic conversion (ai-referrals mode). Not for internal links — use site-structure-optimizer; not for keyword positions — use rank-tracker; not for multi-metric stakeholder reports — use performance-monitor. 外链分析/反向链接/AI流量/AI引荐/ChatGPT流量/AI转化'

Sections: Off-Site Signal Analyzer, Quick Start, Skill Contract, Handoff Summary, Scope Guard, Data Sources, Decision Gates, Instructions, Mode: backlinks, Mode: ai-referrals, Save Results, Reference Materials, Next Best Skill

### performance-monitor
Path: `seo-geo/evaluate/performance-monitor/SKILL.md`

'Use when the user asks to "generate an SEO report", "出月报", "set SEO alerts", or "排名掉了提醒我"; two modes — report builds multi-metric traffic/ranking/authority/content dashboards, and alert configures threshold notifications for future ranking, traffic, technical, backlink, competitor, and AI-visibility changes. Not for raw position-by-position deltas — use rank-tracker. SEO报告/绩效仪表盘/SEO预警/排名监控'

Sections: Performance Monitor, Quick Start, report mode, alert mode, Skill Contract, Handoff Summary, Data Sources, Decision Gates, Instructions, Mode: report, Mode: alert, Shared discipline (both modes), Alert Threshold Quick Reference, Reading Deltas Against a Control, Example, Save Results, Reference Materials, Next Best Skill

### rank-tracker
Path: `seo-geo/evaluate/rank-tracker/SKILL.md`

'Use when the user asks to "track rankings" or "查排名"; measures keyword and SERP-position deltas over time from provided exports or connected tools, including AI-response checks. Not for multi-metric stakeholder reports or setting alerts — use performance-monitor (report or alert mode). 排名追踪/SERP监控'

Sections: Rank Tracker, Quick Start, Skill Contract, Handoff Summary, Data Sources, Decision Gates, Instructions, Example, Rank Change Quick Reference, Response Protocol, Save Results, Reference Materials, Next Best Skill

### content-writer
Path: `seo-geo/implement/content-writer/SKILL.md`

'Use when the user asks to "write SEO content", "draft a blog post / landing page", "update outdated content", or "fix traffic/ranking decay"; two modes — new drafts pages with keywords, headers, snippets, and evidence boundaries; refresh scores decay, prioritizes update work, and produces a republish plan with GEO guidance. Not for AI-citation/GEO readiness scoring — use geo-content-optimizer; not for publish-gate scoring — use content-quality-auditor. SEO文章写作/内容更新/排名恢复'

Sections: Content Writer, Mode Selector, Quick Start, mode: new, mode: refresh, Skill Contract, Handoff Summary, Data Sources, Instructions, Mode: new — nine steps, Mode: refresh — nine steps, Decision Gates, Reference Materials, Save Results, Next Best Skill

### geo-content-optimizer
Path: `seo-geo/implement/geo-content-optimizer/SKILL.md`

'Use when the user asks to "optimize for AI citations"; improves citation readiness for ChatGPT, Perplexity, AI Overviews, Gemini, and Claude. Not for structural on-page SEO — use on-page-seo-checker; not for net-new drafting — use content-writer. AI引用优化/GEO优化/AI搜索'

Sections: GEO Content Optimizer, What This Skill Does, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Example, GEO Optimization Checklist, Save Results, Reference Materials, Next Best Skill

### page-play-builder
Path: `seo-geo/implement/page-play-builder/SKILL.md`

'Use when the user asks to "build programmatic SEO pages", "generate pages at scale", "rank on a high-authority third-party site", "borrow domain authority", "build a vs / alternative page", "do local SEO", "optimize a Google Business Profile", or "fix NAP" — one page-build router with four modes: programmatic (template × dataset systems), parasite (barnacle publishing on Medium/Reddit/LinkedIn/GitHub), comparison (vs / alternative pages in four formats), and local (GBP + NAP + citations + location pages), each with its own thin/duplicate, honesty, or reputation-abuse guardrail. Not for finding what to target — use keyword-research or content-gap-analysis; not for drafting one standalone article — use content-writer; not for scoring a page for publish — use content-quality-auditor. 程序化SEO/批量页面/寄生SEO/借势权重/对比页/vs页/替代页/本地SEO/谷歌商家档案/NAP一致性'

Sections: Page Play Builder, Quick Start, Mode Selector, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### serp-markup-builder
Path: `seo-geo/implement/serp-markup-builder/SKILL.md`

'Use when the user asks to "optimize meta tags", "write title tags / meta descriptions", "add Open Graph or Twitter cards", or "generate schema / JSON-LD" for FAQ, HowTo, Article, Product, or LocalBusiness rich-result candidates. Produces title/description options, an OG+Twitter block, and validated JSON-LD for the document head. Not for body copy — use content-writer; not for crawl/index technical issues — use technical-seo-checker. 标题优化/元描述/Schema标记/结构化数据'

Sections: SERP Markup Builder, Mode Selector, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Mode `meta` — title / description / social tags, Mode `schema` — JSON-LD structured data, Decision Gates, Example, Save Results, Reference Materials, Next Best Skill

### competitor-analysis
Path: `seo-geo/survey/competitor-analysis/SKILL.md`

'Use when the user asks to "analyze competitors" or "竞品分析"; benchmarks competitor keywords, content, backlinks, AI citations, and traffic share into strengths, weaknesses, and an action plan. Not for a pairwise topic-coverage gap map — use content-gap-analysis. 竞品分析/竞争对手'

Sections: Competitor Analysis, Quick Start, Skill Contract, Handoff Summary, Data Sources, Decision Gates, Instructions, Example, Advanced Analysis Types, Content Gap Analysis, Video Benchmarking, Link Intersection, SERP Feature Analysis, Historical Tracking, Save Results, Reference Materials, Next Best Skill

### content-gap-analysis
Path: `seo-geo/survey/content-gap-analysis/SKILL.md`

'Use when the user asks to "find content gaps", "竞品写了什么", or "还应该写什么"; builds a competitor-relative coverage map of missing topics, keyword gaps, and editorial-calendar opportunities. Not for raw keyword demand discovery — use keyword-research. 内容缺口/选题规划'

Sections: Content Gap Analysis, Quick Start, Skill Contract, Handoff Summary, Data Sources, Decision Gates, Instructions, Example, Advanced Analysis, Competitive Cluster Comparison, Temporal Gap Analysis, Intent-Based Gaps, Save Results, Reference Materials, Next Best Skill

### keyword-research
Path: `seo-geo/survey/keyword-research/SKILL.md`

'Use when the user asks to "find keywords", "挖词", or "搜什么词"; prioritizes search volume, keyword difficulty, intent, and topic clusters from provided or connected data. Not for competitor-relative coverage gaps — use content-gap-analysis. 关键词研究/内容选题'

Sections: Keyword Research, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Impact × Confidence lens (optional, layers onto Phase 5), Example, Save Results, Reference Materials, Next Best Skill

### serp-analysis
Path: `seo-geo/survey/serp-analysis/SKILL.md`

'Use when the user asks to "analyze the SERP" or "SERP分析"; maps SERP features, layout, ranking factors, search intent, AI Overviews, and snippet opportunities for a query. Not for keyword demand discovery — use keyword-research. SERP分析/搜索结果'

Sections: SERP Analysis, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Example, Advanced Analysis, Multi-Keyword SERP Comparison, Historical SERP Changes, Local SERP Variations, Mobile vs Desktop SERP, Video SERP / YouTube Outliers, Save Results, Reference Materials, Next Best Skill

### content-quality-auditor
Path: `seo-geo/tune/content-quality-auditor/SKILL.md`

'Use when auditing content quality, E-E-A-T, or publish readiness; runs a typed 80-item CORE-EEAT profile with evidence coverage, veto checks, and a fix plan. Not for structural tags/headers alone — use on-page-seo-checker; not for domain/citation trust — use domain-authority-auditor. 内容质量/EEAT评分'

Sections: Content Quality Auditor, When This Must Trigger, Quick Start, Skill Contract, Instructions, Runtime Reads, Runtime Contract, Required Setup, Data Sources, Evidence Procedure, High-Risk Content, Report, CORE-EEAT Audit, Verdict and Handoff, §2 CORE-EEAT Worked Examples, §3 CORE-EEAT Guardrails, §5 CORE-EEAT Translation, Persistence, Validation Checkpoints, Reference Materials, Next Best Skill

### on-page-seo-checker
Path: `seo-geo/tune/on-page-seo-checker/SKILL.md`

'Use when the user asks to "audit on-page SEO" or "diagnose why a single page dropped"; scores titles, meta, header structure, keyword placement, links, and images with prioritized fixes. Not for E-E-A-T / publish-readiness scoring — use content-quality-auditor; not for crawl / CWV / indexing — use technical-seo-checker. 页面SEO审计/排名诊断'

Sections: On-Page SEO Checker, What This Skill Does, Quick Start, Audit a Single Page, Compare Against Competitors, Audit Content Before Publishing, Site-Wide / Bulk Audit (5+ URLs), Skill Contract, Handoff Summary, Data Sources, Instructions, Decision Gates, Example, Save Results, Reference Materials, Next Best Skill

### site-structure-optimizer
Path: `seo-geo/tune/site-structure-optimizer/SKILL.md`

'Use when the user asks to "plan my site structure", "design the page hierarchy / navigation / URL taxonomy", "fix internal linking", or "find orphan pages"; runs two modes — architecture (hierarchy, nav, URL patterns, hub/spoke clusters, Mermaid site maps) and linking (link graph, authority flow, anchor text, orphan disposition, source/target/anchor plan) — and outputs a structure score /100 plus a handoff summary. Not for external backlinks — use offsite-signal-analyzer; not for XML sitemap or indexation issues — use technical-seo-checker. 网站架构/信息架构/站点地图/内链优化'

Sections: Site Structure Optimizer, Mode Selector, Quick Start, architecture mode, linking mode, Skill Contract, Handoff Summary, Data Sources, Instructions, Mode: architecture, Mode: linking, Site-Map Diagram (optional, linking mode), Decision Gates, Example, Save Results, Reference Materials, Next Best Skill

### technical-seo-checker
Path: `seo-geo/tune/technical-seo-checker/SKILL.md`

'Use when the user asks to "check technical SEO"; audits crawlability, indexing, Core Web Vitals, robots.txt, sitemaps, canonicals, redirects, and migrations. Not for on-page tags or content — use on-page-seo-checker. 技术SEO/网站速度'

Sections: Technical SEO Checker, What This Skill Does, Quick Start, Full Technical Audit, Specific Issue Check, Pre-Migration Audit, LLM Crawler Handling (GPTBot / ClaudeBot / PerplexityBot), Site-Wide / Bulk Audit (5+ URLs), Skill Contract, Handoff Summary, Data Sources, Instructions, Audit Notes, Decision Gates, Example, Save Results, Reference Materials, Next Best Skill

### advocacy-program-designer
Path: `social/craft/advocacy-program-designer/SKILL.md`

'Use when the user asks to "design an employee advocacy program", "set up founder-led sharing", or "build a share kit for the team"; produces an advocacy program blueprint in two modes — participation-driven opt-in (default) or top-down assigned with its coercion and authenticity risks flagged — with a voluntary opt-in roster spec submitted as channel-registry proposal events, share kits with mandatory per-person variation, staggered human posting windows plus anti-pod guardrails (no coordinated identical reshares, no engagement rings), per-person material-connection disclosure lines per FTC and 《互联网广告管理办法》, and a Slack/Teams distribution spec. Not for paid creator campaigns — use campaign-planner. 员工倡导/创始人IP分享/内部分享计划/披露合规'

Sections: Advocacy Program Designer, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### short-video-scripter
Path: `social/craft/short-video-scripter/SKILL.md`

'Use when the user asks to "script this short video", "write a TikTok / Reels / Shorts script", "给这条抖音或视频号视频写脚本", or "fix the hook — viewers drop off in the first seconds"; produces timestamped beat-sheet scripts on the retention-gate model (0-2s hook / 2-5s confirmation / 5-15s payoff / loop-or-CTA) with per-scene script lines, on-screen text for muted viewing, asset keywords, and 9:16 format-param rows per platform norm card for TikTok, Reels, Shorts, 抖音, and 视频号 — plus 2-3 hook options from named hook families and an AI-content disclosure line by default on realistic synthetic media. Spec-only: rendering, TTS, and publishing stay with the user''s own tools — no pipelines, no upload automation. Not for creator video briefs — use brief-generator; long-form video SEO belongs to content-writer. 短视频脚本/抖音分镜/开头钩子/竖屏9:16'

Sections: Short Video Scripter, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Runtime Reads, Procedure, Save Results, Reference Materials, Next Best Skill

### social-calendar-builder
Path: `social/craft/social-calendar-builder/SKILL.md`

'Use when the user asks to "build our social posting calendar", "set weekly slots and queue depth per channel", or "plan the evergreen recycle rotation"; produces the always-on brand calendar — pillar allocation with hero/hub/help balance and give:ask targets (all labeled Estimated starting heuristics to calibrate against own analytics, never scored rules), per-channel recurring slots with queue depth, a batching workflow, an evergreen recycle cycle with freshness re-checks, deliberate open slots for realtime/trend moments fed by trend-spotter go/skip verdicts, and first-comment/publish-order ops — cadence commitments filed to the channel registry, and no batch ships to the queue without a SHIP verdict from social-quality-auditor pre-publish mode. Not for repurposing an existing asset or the paid-amplification calendar — use content-amplifier. 社媒排期/内容日历/栏目配比/常青循环复用'

Sections: Social Calendar Builder, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### social-creative-builder
Path: `social/craft/social-creative-builder/SKILL.md`

'Use when the user asks to "turn this idea into posts for every platform", "write the X thread / LinkedIn post / 小红书 note", or "spec the carousel slides"; turns one idea into N platform-native ready-to-paste packages — post/thread, caption, Threads text, 小红书 note, link post with first-comment placement — each adapted per the dated platform norm card (never verbatim cross-posting), every product claim held to approved claims-ledger wording or flagged [needs source], every variant tagged {formula | hook family | CTA type | signal optimized}, plus a carousel slide-spec mode (intro/content/outro slide roles, per-element char budgets, 小红书 3:4 / IG 4:5 / LinkedIn document PDF artboards, text-safe-zone + alt-text checklist). Not for creator deliverable briefs — use brief-generator; not for repurposing existing assets with paid boost — use content-amplifier. 社媒文案/一稿多发改写/小红书笔记/轮播图脚本'

Sections: Social Creative Builder, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### channel-portfolio-planner
Path: `social/explore/channel-portfolio-planner/SKILL.md`

'Use when the user asks to "pick which social channels to run", "should we be on X platform or 小红书", or "plan our organic social channel portfolio"; produces an audience/objective-first portfolio with capability/access matrix, cadence-budget reality check, declared ECHO operating profile, boundary routing, and proposed-state registry events. Not for recording canonical channel facts — use channel-registry. 社媒渠道选择/渠道组合规划/平台能力矩阵/自然社媒'

Sections: Channel Portfolio Planner, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### participation-warmup-planner
Path: `social/explore/participation-warmup-planner/SKILL.md`

'Use when the user asks to "plan the participation ramp before we promote", "how much account history or karma do we need in this community", or "design entry incentives and member lifecycle for our own Discord"; produces the per-community pre-promotion warming plan — account-history/tenure expectations (Estimated, named sources), a give-before-ask ledger spec, a per-community etiquette + rule digest with last-verified dates, and the warming → active graduation criteria that channel-registry requires as state-transition evidence — plus the owned-community variant (entry paths + member lifecycle for your own Discord/Slack/forum/企业微信私域). Not for launch-day submissions or T-0 threads — use community-launch-runner. 社区预热/先给后取/账号养成/毕业标准'

Sections: Participation Warmup Planner, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### platform-norm-profiler
Path: `social/explore/platform-norm-profiler/SKILL.md`

'Use when the user asks to "build the norm card for this platform", "what are the char limits and visible-fold cutoffs here", "is the LinkedIn link-in-first-comment thing documented or folklore", or "which of our platform cards are stale"; maintains the dated, versioned per-platform norm cards in the references/platforms/ pack — char limits, visible-fold cutoffs, hashtag norms, format/aspect specs, link and first-comment placement, disclosure-label mechanics, algorithm emphases (e.g. 小红书 search+saves weighting) — every row labeled platform-documented (official doc, Measured) or Estimated-folklore (named source) with last-verified and review-by dates, and any card past its review date flagged stale rather than trusted. Extends the single pack in place; never forks a second one. Not for picking which channels to run — use channel-portfolio-planner. 平台规范卡/字符限制/折叠线/话题标签/算法侧重/过期标记'

Sections: Platform Norm Profiler, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### voice-dossier-builder
Path: `social/explore/voice-dossier-builder/SKILL.md`

'Use when the user asks to "codify how our founder sounds", "build a founder voice dossier", or "set our content pillars"; runs an 80%-extraction interview over the user''s OWN posts, emails, and decks (never competitor scraping, never an invented persona) and produces the versioned voice record — a per-platform register map (incl. 小红书/微信公众号), banned phrases, per-context disclosure lines (the ECHO C2 upstream), a few-shot bank built exclusively from own posts, and 3-5 content pillars with Estimated %-allocations — submitted via memory/events/channels.ndjson for channel-registry to store as voice-dossier.md, the record every Craft-phase skill reads first. Not for the brand-level voice canon — use brand-language-codifier; not for audience/persona research — use audience-mapper. 声音档案/品牌语气/创始人语气/内容支柱/披露声明'

Sections: Voice Dossier Builder, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### crisis-response-planner
Path: `social/host/crisis-response-planner/SKILL.md`

'Use when the user asks to "build our social crisis protocol", "mentions are exploding — what do we do first", or "when do we pause the posting queue"; produces a 1-5 severity ladder with tunable Estimated trigger thresholds (mention-velocity multiples vs the 7-day listening baseline, sentiment flip, journalist/regulator contact, employee-conduct class), the first-mechanical-action rule — pause ALL scheduled posts AND paid amplification, with dated state markers dropped to the channels proposal protocol and reconciled post-incident — a pre-approved holding-statement library with committed update cadences, when-NOT-to-post rules, a spokesperson/approval matrix, and a post-crisis retro template; re-runs the social-quality-auditor pre-publish gate before un-pausing the queue. Not for email deliverability incidents (blocklist, spam-rate spikes) — use deliverability-qa; inside a launch window launch-day-conductor owns incident handling. 社媒危机预案/暂停队列/声明库/发言人矩阵'

Sections: Crisis Response Planner, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### engagement-inbox-manager
Path: `social/host/engagement-inbox-manager/SKILL.md`

'Use when the user asks to "triage our comments, DMs, and mentions", "draft replies to this thread", "can we repost this fan post", or "set up inbox SLAs and an escalation path"; produces a ranked triage queue with register detection (sincere / ironic / performative / parasocial, sentiment-inversion table included — "this is so bad" under a comedy register is praise), a commenter taxonomy (troll monitor-only / rager / misguided / unhappy-customer / advocate) with a response-tier ladder and per-channel SLAs, an escalation matrix ending at the crisis path, a moderation ladder plus house rules for owned spaces, and a UGC curation-and-rights mode whose dated permission entries route to the channel registry — every reply is a ranked DRAFT a human posts; nothing is ever auto-sent. Not for launch-window feedback triage — use launch-feedback-synthesizer. 评论私信提及分诊/语域识别/回复草稿/UGC授权'

Sections: Engagement Inbox Manager, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### social-quality-auditor
Path: `social/host/social-quality-auditor/SKILL.md`

'Use when the user asks to "audit our social presence" or "is this batch safe to publish"; runs either the typed ECHO asset gate or a separate program-maturity profile, with channel-truth, claim, disclosure, manipulation, UGC-rights, and denominator checks. Not for creator deliverables — use creator-content-auditor; not for launch readiness — use launch-readiness-auditor. 社媒资产门/运营成熟度/发布前放行'

Sections: Social Quality Auditor, When This Must Trigger, Quick Start, Skill Contract, Data Sources, Instructions, Runtime Reads, Runtime and Setup, Profile Procedure, §2 ECHO Worked Examples, §3 ECHO Guardrails, §5 ECHO Translation, Report and Verdict, Validation Checkpoints, Persistence, Reference Materials, Next Best Skill

### social-selling-planner
Path: `social/host/social-selling-planner/SKILL.md`

'Use when the user asks to "set up my founder social-selling routine", "build a daily engagement block for target accounts", or "turn funding / hiring signals into selling plays"; produces the founder/seller daily operating block — a time-boxed engagement-block spec (substantive value-add comments on target-account posts, never a pitch), warm-touch-before-ask cadence rules, trigger-response plays consuming the social-pulse-monitor B2B trigger watchlist (funding / hiring / launch signals), and a quarterly diagnostic that reads LinkedIn SSI as an input diagnostic only (Estimated, vendor-defined — never a target metric). All volume norms are Estimated/community-derived; all execution is human — zero mass-DM, zero connection-request automation, zero engagement automation (LinkedIn UA §8.2 red line); 1:1 pitch and DM mechanics route to outreach-manager. Not for cold email sequences — use cold-outbound-sequencer. 社交销售/创始人日常互动块/热身触达节奏/触发信号剧本'

Sections: Social Selling Planner, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### dark-social-attributor
Path: `social/observe/dark-social-attributor/SKILL.md`

'Use when the user asks to "figure out where our direct traffic really comes from", "measure dark social", "add a how-did-you-hear-about-us field", or "show social drives signups without click data"; produces a share-link/UTM hygiene spec for owned share surfaces, a self-reported attribution field design that replaces an existing form field (free-text first, coded later), a GA4 direct-traffic decomposition read (deep-URL directs, mobile-app skew, private-push correlation) with every derived number hard-labeled Estimated/proxy, and a branded-search-lift proxy from GSC plus Wikipedia pageviews — the declared dark-social method behind ECHO O2. Not for paid-channel attribution reconciliation (platform-claimed vs analytics conversions) — use attribution-reconciler. 暗社交归因/直接流量分解/自报来源字段/分享链路UTM'

Sections: Dark Social Attributor, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Runtime Reads, Procedure, Save Results, Reference Materials, Next Best Skill

### share-of-voice-tracker
Path: `social/observe/share-of-voice-tracker/SKILL.md`

'Use when the user asks to "track our share of voice", "what share of the conversation do we own vs competitors", or "trend our SOV this quarter"; computes SOV% = brand mentions ÷ (brand + competitor panel mentions) per platform per period on a LOCKED competitor panel — a panel switch invalidates the trend (restart the series and log the break; the ECHO O3 rule) — plus a sentiment-weighted SOV variant (sentiment labeled Estimated unless human-coded) and a Wikipedia-pageviews attention-share alternative; built from keyless listening connectors, gdelt.py news echo, and user exports — public counts only, closed platforms are never scraped. Not for backlink or offsite SEO signals — use offsite-signal-analyzer. 声量份额/竞品声量对比/提及份额/注意力份额'

Sections: Share of Voice Tracker, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### social-measurement-loop
Path: `social/observe/social-measurement-loop/SKILL.md`

'Use when the user asks to "run the weekly social readout", "which denominator does our engagement rate use", or "which posts won this week and what changes next cycle"; produces the organic-social metric dictionary (every rate names its denominator — ERR engagement-by-reach vs ERI by-impressions vs ER-by-follower — locked across periods), median-not-mean per-post rollups with organic and boosted separated, EMV as labeled exec-translation only (never inside any score), an attributed CHAOSS/Orbit-style community-health readout with employees excluded, and the best/worst-performer write-back the next calendar cycle consumes. Not for dollar-ROI math or the ECHO profile result gate verdict — use roi-calculator and social-quality-auditor. 社媒周报/互动率分母/指标字典/复盘回写'

Sections: Social Measurement Loop, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

### social-pulse-monitor
Path: `social/observe/social-pulse-monitor/SKILL.md`

'Use when the user asks to "monitor brand mentions", "set up social listening", "did anything spike about us this week", or "watch these accounts for buying triggers"; runs always-on keyless listening — a versioned listening-query architecture (brand variants incl. misspellings and 中文 names, exclusion terms, per-source syntax for HN Algolia / Bluesky / GDELT / Tavily), a mention sweep with six-class triage (crisis / bug / lead / praise / question / spam) each routed with an SLA, a 7-day rolling baseline with spike flags (the crisis trigger input), a B2B trigger watchlist (funding / hiring / launch signals), and an explicit coverage disclosure where X/IG/TikTok/LinkedIn/小红书 numbers are proxy-labeled, never Measured. Not for launch-window telemetry (T-0→T+30 rank and review polling) — use launch-monitor. 舆情监听/品牌提及监测/基线突刺/触发信号'

Sections: Social Pulse Monitor, Quick Start, Skill Contract, Handoff Summary, Data Sources, Instructions, Save Results, Reference Materials, Next Best Skill

