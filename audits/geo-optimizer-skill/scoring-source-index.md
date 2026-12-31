# Static scoring source extracts

Source excerpts; upstream MIT copyright 2026 Juan Camilo Auriti. Not executed.

### src/geo_optimizer/core/access_gate.py:21 — evaluate_access_gate

```python
def evaluate_access_gate(result: AuditResult) -> AccessGate:
    """The gate for ``result``: reasons that block, warnings that restrict, otherwise pass."""
    reasons: list[str] = []
    warnings: list[str] = []

    if result.http_status >= 400:
        reasons.append(f"The page answers HTTP {result.http_status}")
    cdn = result.cdn_check
    # The check compares the AI user agents with a browser request. Without a browser answer of 200 there is nothing
    # to compare with (measured on stackoverflow.com: the browser got 403 too), so only a comparison counts.
    if cdn.checked and cdn.browser_status in (200, 203) and cdn.block_pattern == "blanket":
        reasons.append("A CDN or firewall blocks every AI crawler tested")
    elif cdn.checked and cdn.browser_status in (200, 203) and cdn.any_blocked:
        refused = [b["bot"] for b in cdn.bot_results if b.get("blocked") or b.get("challenge_detected")]
        warnings.append("A CDN or firewall refuses some crawlers tested: " + ", ".join(refused))
    if result.meta.x_robots_noindex:
        reasons.append("X-Robots-Tag: noindex")
    blocked_citation = sorted(CITATION_BOTS.intersection(result.robots.bots_blocked))
    if result.robots.found and blocked_citation and len(blocked_citation) == len(CITATION_BOTS):
        reasons.append("robots.txt disallows every citation bot")
    elif blocked_citation:
        warnings.append("robots.txt disallows some citation bots: " + ", ".join(blocked_citation))
    js = result.js_rendering
    if js.checked and js.js_dependent and js.has_empty_root and js.raw_word_count < JS_CRITICAL_WORDS:
        # An empty application root and almost no text: measured on excalidraw.com (1 word). A tiny static page
        # such as example.com (25 words, no empty root) is not a script shell and only warns below.
        reasons.append(
            f"Empty application shell: {_words(js.raw_word_count)} in the raw HTML, the rest needs JavaScript"
        )
    elif js.checked and js.js_dependent:
        warnings.append(f"Little readable text without JavaScript: {_words(js.raw_word_count)} in the raw HTML")
    if result.meta.has_noai:
        warnings.append("meta robots asks AI engines not to use the content (noai)")

    status = "blocked" if reasons else "warn" if warnings else "pass"
    return AccessGate(status=status, reasons=reasons, warnings=warnings)
```

### src/geo_optimizer/core/agent_access.py:143 — _compute_overall_status

```python
def _compute_overall_status(result: AgentAccessResult) -> str:
    """Derive overall_status from blocking_issues and warnings."""
    if result.blocking_issues:
        # CDN blocks or robots blocks are hard blockers
        hard_blockers = [
            i for i in result.blocking_issues if "CDN" in i or "robots.txt blocks" in i or "unreachable" in i.lower()
        ]
        if hard_blockers:
            return "blocked"
        return "partial"
    if result.warnings:
        return "partial"
    if result.passing:
        return "accessible"
    return "unknown"
```

### src/geo_optimizer/core/align.py:200 — analyze_alignment

```python
def analyze_alignment(url: str, prompts: list[str], skipped: int = 0) -> AlignResult:
    """Fetch ``url`` (anti-SSRF checks included) and align ``prompts`` with its text."""
    target = normalize_url_scheme(url)
    result = AlignResult(url=target, skipped_prompts=skipped)
    response, error = fetch_url(target)
    if error or response is None:
        result.error = error or "No response"
        return result
    items = align_prompts(prompts, extract_surfaces(BeautifulSoup(response.text, "html.parser")))
    result.items = items
    result.prompts = len(items)
    result.skipped_prompts += len(prompts) - len(items)
    result.covered = sum(i.status == "covered" for i in items)
    result.partial = sum(i.status == "partial" for i in items)
    result.uncovered = sum(i.status == "uncovered" for i in items)
    result.mean_score = round(sum(i.score for i in items) / len(items), 2) if items else 0.0
    return result
```

### src/geo_optimizer/core/audit_attribution.py:19 — _FAITHFUL_THRESHOLD

```python
_FAITHFUL_THRESHOLD = 0.6
```

### src/geo_optimizer/core/audit_attribution.py:20 — _PARAPHRASED_THRESHOLD

```python
_PARAPHRASED_THRESHOLD = 0.35
```

### src/geo_optimizer/core/audit_attribution.py:64 — _analyze_attribution

```python
def _analyze_attribution(
    source: str, llm_text: str, query: str, provider: str, model: str
) -> CitationAttributionResult:
    """Compare LLM response sentences against source content."""
    source_sentences = _split_sentences(source)
    llm_sentences = _split_sentences(llm_text)

    if not llm_sentences:
        return CitationAttributionResult(checked=True, query=query, llm_provider=provider, llm_model=model)

    segments: list[AttributionSegment] = []
    faithful_count = 0

    for llm_sent in llm_sentences:
        best_match, best_score = _find_best_match(llm_sent, source_sentences)
        faithfulness = _classify_faithfulness(best_score)
        if faithfulness == "faithful" or faithfulness == "paraphrased":
            faithful_count += 1
        segments.append(
            AttributionSegment(
                llm_text=llm_sent[:200],
                source_text=best_match[:200] if best_match else "",
                similarity=round(best_score, 4),
                faithfulness=faithfulness,
            )
        )

    faithfulness_score = faithful_count / len(segments) if segments else 0.0

    # Details analysis
    details_lost = [s[:100] for s in source_sentences[:50] if not _has_match(s, llm_sentences)][:5]
    details_added = [seg.llm_text[:100] for seg in segments if seg.faithfulness == "hallucinated"][:5]

    return CitationAttributionResult(
        checked=True,
        query=query,
        segments=segments[:20],
        faithfulness_score=round(faithfulness_score, 4),
        details_lost=details_lost,
        details_added=details_added,
        llm_provider=provider,
        llm_model=model,
    )
```

### src/geo_optimizer/core/audit_context_window.py:118 — _compute_truncation_risk

```python
def _compute_truncation_risk(total_tokens: int) -> str:
    """Determine truncation risk based on token count vs RAG chunk sizes."""
    if total_tokens <= 400:
        return "none"
    if total_tokens <= 2000:
        return "low"
    if total_tokens <= 8000:
        return "medium"
    return "high"
```

### src/geo_optimizer/core/audit_context_window.py:129 — _compute_score

```python
def _compute_score(
    front_loaded_ratio: float,
    filler_ratio: float,
    truncation_risk: str,
    total_key: int,
    total_words: int,
) -> int:
    """Compute context efficiency score (0-100)."""
    score = 0

    # Front-loading quality (max 35): key info concentrated in first 30%
    if front_loaded_ratio >= 0.5:
        score += 35
    elif front_loaded_ratio >= 0.3:
        score += 20
    elif front_loaded_ratio > 0:
        score += 10

    # Low filler ratio (max 25): less boilerplate = better
    if filler_ratio <= 0.02:
        score += 25
    elif filler_ratio <= 0.05:
        score += 15
    elif filler_ratio <= 0.10:
        score += 8

    # Truncation risk (max 20): lower risk = better
    risk_scores = {"none": 20, "low": 15, "medium": 8, "high": 0}
    score += risk_scores.get(truncation_risk, 0)

    # Key info density (max 20): more key info per word = better
    if total_words > 0:
        density = total_key / total_words
        if density >= 0.02:
            score += 20
        elif density >= 0.01:
            score += 12
        elif density > 0:
            score += 5

    return min(score, 100)
```

### src/geo_optimizer/core/audit_decay.py:124 — _compute_risk

```python
def _compute_risk(signals: list[DecaySignal]) -> str:
    """Classify decay risk based on signal count and types."""
    if not signals:
        return "low"
    high_types = {"temporal", "event"}
    high_count = sum(1 for s in signals if s.decay_type in high_types)
    if high_count >= 3 or len(signals) >= 6:
        return "high"
    if high_count >= 1 or len(signals) >= 3:
        return "medium"
    return "low"
```

### src/geo_optimizer/core/audit_decay.py:137 — _compute_evergreen

```python
def _compute_evergreen(signals: list[DecaySignal]) -> int:
    """Compute evergreen score: 100 minus penalties per signal."""
    score = 100
    for s in signals:
        if s.decay_type in {"temporal", "event"}:
            score -= 8
        elif s.decay_type == "statistical":
            score -= 5
        else:
            score -= 3
    return max(score, 0)
```

### src/geo_optimizer/core/audit_embedding.py:21 — _RETRIEVAL_THRESHOLD

```python
_RETRIEVAL_THRESHOLD = 0.45
```

### src/geo_optimizer/core/audit_instruction.py:103 — _analyze_actions

```python
def _analyze_actions(body) -> tuple[int, int]:
    """Count labeled vs unlabeled interactive elements."""
    labeled = 0
    unlabeled = 0

    for btn in body.find_all("button"):
        if _has_label(btn):
            labeled += 1
        else:
            unlabeled += 1

    # Links that look like CTAs (role=button or class containing btn/button/cta)
    for a in body.find_all("a", href=True):
        role = (a.get("role") or "").lower()
        classes = " ".join(a.get("class", []))
        if role == "button" or re.search(r"\b(?:btn|button|cta)\b", classes, re.IGNORECASE):
            if _has_label(a):
                labeled += 1
            else:
                unlabeled += 1

    return labeled, unlabeled
```

### src/geo_optimizer/core/audit_instruction.py:140 — _analyze_forms

```python
def _analyze_forms(body) -> tuple[int, int, int]:
    """Analyze form inputs for machine-readability."""
    inputs = body.find_all(["input", "select", "textarea"])
    total = 0
    labeled = 0
    typed = 0

    for inp in inputs:
        inp_type = (inp.get("type") or "").lower()
        # Skip hidden and submit inputs
        if inp_type in ("hidden", "submit", "image", "reset"):
            continue
        total += 1

        # Check if labeled
        if _input_has_label(inp, body):
            labeled += 1

        # Check if explicitly typed
        if inp.name == "select" or inp.name == "textarea" or inp_type in _INPUT_TYPES_EXPLICIT:
            typed += 1

    return total, labeled, typed
```

### src/geo_optimizer/core/audit_instruction.py:181 — _action_clarity_score

```python
def _action_clarity_score(labeled: int, unlabeled: int) -> int:
    """Score action clarity 0-100."""
    total = labeled + unlabeled
    if total == 0:
        return 100  # No actions = no problem
    ratio = labeled / total
    return min(int(ratio * 100), 100)
```

### src/geo_optimizer/core/audit_instruction.py:190 — _form_readability_score

```python
def _form_readability_score(total: int, labeled: int, typed: int) -> int:
    """Score form machine-readability 0-100."""
    if total == 0:
        return 100  # No forms = no problem
    label_ratio = labeled / total
    type_ratio = typed / total
    return min(int(label_ratio * 60 + type_ratio * 40), 100)
```

### src/geo_optimizer/core/audit_instruction.py:199 — _compute_readiness_score

```python
def _compute_readiness_score(
    action_score: int,
    form_score: int,
    stateful_urls: bool,
    has_aria_live: bool,
    has_error_roles: bool,
) -> int:
    """Compute overall readiness score (0-100)."""
    score = 0

    # Action clarity (max 30)
    score += int(action_score * 0.3)

    # Form readability (max 30)
    score += int(form_score * 0.3)

    # Workflow linearity (max 15)
    if stateful_urls:
        score += 15

    # Error recovery (max 25)
    if has_aria_live:
        score += 15
    if has_error_roles:
        score += 10

    return min(score, 100)
```

### src/geo_optimizer/core/audit_instruction.py:228 — _compute_level

```python
def _compute_level(score: int) -> str:
    """Map score to readiness level."""
    if score >= 80:
        return "advanced"
    if score >= 50:
        return "ready"
    if score >= 20:
        return "basic"
    return "none"
```

### src/geo_optimizer/core/audit_persistence.py:110 — _compute_persistence

```python
def _compute_persistence(turns: list[TurnResult], total: int) -> int:
    """Compute persistence score (0-100)."""
    if not turns or total == 0:
        return 0
    mentioned_turns = sum(1 for t in turns if t.brand_mentioned)
    return int((mentioned_turns / total) * 100)
```

### src/geo_optimizer/core/audit_platform.py:56 — _score_chatgpt

```python
def _score_chatgpt(robots, llms, content, citability, schema) -> PlatformScore:
    """ChatGPT favors: community signals, structured answers, Wikipedia-style."""
    score = 0
    strengths: list[str] = []
    recs: list[str] = []

    # GPTBot access
    if any(b == "GPTBot" for b in robots.bots_allowed):
        score += 15
        strengths.append("GPTBot allowed in robots.txt")
    else:
        recs.append("Allow GPTBot in robots.txt")

    # llms.txt
    if llms.found:
        score += 15
        strengths.append("llms.txt present")
    else:
        recs.append("Add /llms.txt for LLM-friendly site summary")

    # FAQ schema (ChatGPT loves Q&A format)
    if schema.has_faq:
        score += 15
        strengths.append("FAQ schema present")
    else:
        recs.append("Add FAQPage schema for Q&A-style answers")

    # Content structure
    if content.has_h1 and content.word_count >= 300:
        score += 10
        strengths.append("Well-structured content")

    # Citability
    if citability.total_score >= 60:
        score += 15
        strengths.append(f"Citability score {citability.total_score}/100")
    elif citability.total_score >= 40:
        score += 8

    # Organization schema (entity clarity)
    if schema.has_organization:
        score += 10
        strengths.append("Organization schema present")
    else:
        recs.append("Add Organization schema for entity clarity")

    # HowTo schema
    if schema.has_howto:
        score += 10
        strengths.append("HowTo schema present")

    # Article schema
    if schema.has_article:
        score += 10
        strengths.append("Article schema present")

    return PlatformScore(platform="chatgpt", score=min(score, 100), strengths=strengths, recommendations=recs)
```

### src/geo_optimizer/core/audit_platform.py:115 — _score_perplexity

```python
def _score_perplexity(robots, llms, content, citability, signals) -> PlatformScore:
    """Perplexity favors: source diversity, citation density, freshness."""
    score = 0
    strengths: list[str] = []
    recs: list[str] = []

    # PerplexityBot access
    if any(b == "PerplexityBot" for b in robots.bots_allowed):
        score += 15
        strengths.append("PerplexityBot allowed")
    else:
        recs.append("Allow PerplexityBot in robots.txt")

    # llms.txt with links (source diversity)
    if llms.found and llms.has_links:
        score += 15
        strengths.append("llms.txt with links")
    elif llms.found:
        score += 8
        recs.append("Add links in llms.txt for source diversity")
    else:
        recs.append("Add /llms.txt with links to key resources")

    # Citation density (Perplexity values inline citations)
    if citability.total_score >= 70:
        score += 20
        strengths.append(f"High citability ({citability.total_score}/100)")
    elif citability.total_score >= 50:
        score += 12

    # Freshness
    if signals and signals.has_freshness:
        score += 15
        strengths.append("Content freshness signals present")
    else:
        recs.append("Add dateModified schema or freshness indicators")

    # Content depth
    if content.word_count >= 500:
        score += 10
        strengths.append("Substantial content depth")
    elif content.word_count >= 300:
        score += 5

    # External links (source diversity)
    if content.has_links and content.external_links_count >= 3:
        score += 10
        strengths.append("External links for source diversity")
    else:
        recs.append("Add external links to authoritative sources")

    # RSS feed
    if signals and signals.has_rss:
        score += 10
        strengths.append("RSS feed available")

    return PlatformScore(platform="perplexity", score=min(score, 100), strengths=strengths, recommendations=recs)
```

### src/geo_optimizer/core/audit_platform.py:174 — _score_google_ai

```python
def _score_google_ai(robots, schema, meta, content, citability, signals=None, js_rendering=None) -> PlatformScore:
    """Google AI Overviews favors: indexable HTML, structured data, traditional SEO, freshness.

    Per Google's AI optimization guide, machine-readable AI files (llms.txt,
    .well-known/ai.txt) are NOT used by Google AI. We score crawlable/SSR content,
    schema, meta, freshness, and image quality instead.
    """
    score = 0
    strengths: list[str] = []
    recs: list[str] = []

    # Googlebot alimenta sia Search sia AI Overviews/AI Mode; Google-Extended
    # non incide su Search né su AI Overviews (Google, Common crawlers doc)
    if "Googlebot" not in robots.bots_blocked:
        score += 10
        strengths.append("Googlebot allowed (feeds Search and AI Overviews)")
    elif "Googlebot" in robots.bots_blocked:
        recs.append("Allow Googlebot in robots.txt: it feeds both Google Search and AI Overviews")

    # Schema richness (Google loves structured data)
    if schema.schema_richness_score >= SCORING["schema_richness"]:
        score += 20
        strengths.append(f"Rich schema ({schema.schema_richness_score} types)")
    elif schema.any_schema_found:
        score += 10
        recs.append("Add more schema types for richer structured data")
    else:
        recs.append("Add JSON-LD schema markup")

    # Meta tags (traditional SEO)
    if meta.has_title and meta.has_description and meta.has_canonical:
        score += 15
        strengths.append("Complete meta tags")
    else:
        recs.append("Complete title, description, and canonical meta tags")

    # Open Graph
    if meta.has_og_title and meta.has_og_description:
        score += 10
        strengths.append("Open Graph tags present")

    # Citability
    if citability.total_score >= 60:
        score += 15
        strengths.append(f"Citability score {citability.total_score}/100")
    elif citability.total_score >= 40:
        score += 8

    # Content quality
    if content.has_h1 and content.word_count >= 300:
        score += 10
        strengths.append("Quality content structure")

    # Freshness (Google values recently-updated content)
    if signals and signals.has_freshness:
        score += 4
        strengths.append("Content freshness signals present")
    else:
        recs.append("Add dateModified / lastmod freshness signals")

    # SSR-safe content (Google AI needs crawlable HTML, not JS-only)
    if js_rendering and js_rendering.checked and not js_rendering.js_dependent:
        score += 3
        strengths.append("Content available without JS (SSR-safe)")
    elif js_rendering and js_rendering.checked and js_rendering.js_dependent:
        recs.append("Serve content server-side; Google AI may not execute your JS")

    # Image alt quality (Google surfaces images in AI results)
    img_alt = next((m for m in citability.methods if m.name == "image_alt_quality"), None)
    if img_alt and img_alt.detected:
        score += 3
        strengths.append("Descriptive image alt text")
    elif img_alt and not img_alt.detected:
        recs.append("Add descriptive alt text to images")

    # sameAs links (domain authority proxy)
    if schema.has_sameas:
        score += 10
        strengths.append("sameAs links for authority signals")
    else:
        recs.append("Add sameAs links to social profiles and Wikipedia")

    return PlatformScore(platform="google_ai", score=min(score, 100), strengths=strengths, recommendations=recs)
```

### src/geo_optimizer/core/audit_rag.py:121 — _compute_score

```python
def _compute_score(
    total: int,
    in_range: int,
    avg_words: float,
    has_definition: bool,
    heading_ratio: float,
    anchors: int,
) -> int:
    """Compute RAG chunk readiness score (0-100)."""
    score = 0

    # Section count (max 25): having multiple sections is good
    if total >= 5:
        score += 25
    elif total >= 3:
        score += 15
    elif total >= 1:
        score += 5

    # Sections in optimal range (max 30)
    if total > 0:
        ratio = in_range / total
        score += int(ratio * 30)

    # Average section length (max 15): penalize too short or too long
    if _OPTIMAL_MIN_WORDS <= avg_words <= _OPTIMAL_MAX_WORDS:
        score += 15
    elif 50 <= avg_words <= 250:
        score += 8

    # Definition opening (max 10)
    if has_definition:
        score += 10

    # Heading boundaries (max 10)
    if heading_ratio >= 0.8:
        score += 10
    elif heading_ratio >= 0.5:
        score += 5

    # Anchor sentences (max 10)
    if anchors >= 5:
        score += 10
    elif anchors >= 2:
        score += 5

    return min(score, 100)
```

### src/geo_optimizer/core/audit_sentiment.py:106 — _analyze_response

```python
def _analyze_response(brand: str, response: LLMResponse) -> BrandSentimentResult:
    """Analyze LLM response text for sentiment signals."""
    text = response.text.lower()
    words = set(re.findall(r"\b[a-z]+(?:-[a-z]+)*\b", text))

    positive = sorted(_POSITIVE_WORDS & words)
    negative = sorted(_NEGATIVE_WORDS & words)

    pos_count = len(positive)
    neg_count = len(negative)
    total = pos_count + neg_count

    if total == 0:
        score = 0
        sentiment = "neutral"
    else:
        score = int(((pos_count - neg_count) / total) * 100)
        if score >= 30:
            sentiment = "positive"
        elif score <= -30:
            sentiment = "negative"
        else:
            sentiment = "neutral"

    strength = _classify_strength(text)

    return BrandSentimentResult(
        checked=True,
        brand=brand,
        overall_score=score,
        sentiment=sentiment,
        positive_phrases=positive,
        negative_phrases=negative,
        recommendation_strength=strength,
        llm_provider=response.provider,
        llm_model=response.model,
        raw_response=response.text[:2000],
    )
```

### src/geo_optimizer/core/citability.py:949 — _compute_freshness_level

```python
def _compute_freshness_level(days_old: float) -> str:
    """Map content age in days to a freshness level string (#401).

    Levels (AutoGEO, arXiv:2510.11438 preprint):
    - very_fresh: < 3 months (FRESHNESS_VERY_FRESH_DAYS)
    - fresh:      3-6 months (FRESHNESS_FRESH_DAYS)
    - aging:      6-12 months (FRESHNESS_AGING_DAYS)
    - stale:      > 12 months
    """
    if days_old < FRESHNESS_VERY_FRESH_DAYS:
        return "very_fresh"
    if days_old < FRESHNESS_FRESH_DAYS:
        return "fresh"
    if days_old < FRESHNESS_AGING_DAYS:
        return "aging"
    return "stale"
```

### src/geo_optimizer/core/citability.py:967 — _freshness_citability_score

```python
def _freshness_citability_score(freshness_level: str) -> int:
    """Return citability score points for a given freshness level (#401).

    This is the CITABILITY score, separate from the GEO signals_freshness score.
    """
    return {
        "very_fresh": 4,
        "fresh": 3,
        "aging": 2,
        "stale": 0,
    }.get(freshness_level, 0)
```

### src/geo_optimizer/core/citability.py:2736 — detect_temporal_coherence

```python
def detect_temporal_coherence(soup, clean_text: str | None = None) -> MethodScore:
    """Detect temporal signal coherence across schema dates and visible content dates.

    Compares dateModified/datePublished from JSON-LD schema with visible
    'Last updated' / 'Updated' patterns in text. Coherent dates (< 30 days
    apart) get full score; incoherent dates (> 90 days) get a warning.
    """
    body_text = clean_text or _get_clean_text(soup)
    dates_found: dict[str, datetime] = {}

    # 1. Schema JSON-LD: dateModified, datePublished
    for item in _iter_jsonld_objects(soup):
        for key in ("dateModified", "datePublished"):
            if key in item:
                parsed = _parse_date_flexible(str(item[key]))
                if parsed:
                    dates_found[f"schema_{key}"] = parsed

    # 2. Meta tag article:modified_time / article:published_time
    for meta_prop, label in [
        ("article:modified_time", "meta_modified"),
        ("article:published_time", "meta_published"),
    ]:
        meta = soup.find("meta", attrs={"property": meta_prop})
        if meta and meta.get("content"):
            parsed = _parse_date_flexible(meta["content"])
            if parsed:
                dates_found[label] = parsed

    # 3. Visible pattern in text: "Last updated: DATE", "Updated: DATE"
    matches = _UPDATED_DATE_RE.findall(body_text)
    for i, match in enumerate(matches[:3]):  # Max 3 match
        parsed = _parse_date_flexible(match)
        if parsed:
            dates_found[f"visible_updated_{i}"] = parsed

    # 4. Calculate coherence
    date_values = list(dates_found.values())
    is_coherent = False
    is_incoherent = False
    max_diff_days = 0

    if len(date_values) >= 2:
        # Calculate the maximum difference between all pairs
        for i in range(len(date_values)):
            for j in range(i + 1, len(date_values)):
                diff = abs((date_values[i] - date_values[j]).days)
                max_diff_days = max(max_diff_days, diff)

        if max_diff_days <= 30:
            is_coherent = True
        elif max_diff_days > 90:
            is_incoherent = True

    # Score
    score = 0
    if len(date_values) >= 2 and is_coherent:
        score = 4  # Full score: dates present and coherent
    elif len(date_values) >= 2 and not is_incoherent:
        score = 2  # Dates present, moderate difference (30-90 days)
    elif len(date_values) == 1:
        score = 1  # Only one date found
    # If incoherent (> 90 days) or no dates: score = 0

    return MethodScore(
        name="temporal_coherence",
        label="Temporal Signal Coherence",
        detected=len(date_values) >= 2 and is_coherent,
        score=min(score, 4),
        max_score=4,
        impact="+8%",
        details={
            "dates_found": {k: v.isoformat() for k, v in dates_found.items()},
            "date_count": len(date_values),
            "max_diff_days": max_diff_days,
            "is_coherent": is_coherent,
            "is_incoherent": is_incoherent,
        },
    )
```

### src/geo_optimizer/core/citability.py:3596 — _compute_grade

```python
def _compute_grade(total: int) -> str:
    """Calculate the citability grade from the total score.

    Fix #26: usa le stesse bande di SCORE_BANDS in config.py
    per coerenza con il GEO score.
    """
    if total >= 86:
        return "excellent"
    if total >= 68:
        return "good"
    if total >= 36:
        return "foundation"
    return "critical"
```

### src/geo_optimizer/core/citation_quality.py:72 — analyze_snapshot_citation_quality

```python
def analyze_snapshot_citation_quality(
    snapshot: AnswerSnapshot,
    target_domain: str = "",
) -> CitationQualityReport:
    """Analizza il contesto di ciascuna citazione e assegna tier/score."""
    normalized_target = target_domain.lower().strip()
    entries: list[CitationQualityResult] = []
    total = len(snapshot.citations)

    for citation in snapshot.citations:
        if normalized_target and citation.domain != normalized_target:
            continue
        snippet = _context_snippet(snapshot.answer_text, citation)
        tier, label, cue = _tier_from_snippet(snippet)
        position_score = _position_score(citation.position, total)
        overall_score = max(1, (6 - tier) * 2 + position_score)
        entries.append(
            CitationQualityResult(
                url=citation.url,
                domain=citation.domain,
                position=citation.position,
                tier=tier,
                tier_label=label,
                cue=cue,
                position_score=position_score,
                overall_score=overall_score,
                context_snippet=snippet,
            )
        )

    entries.sort(key=lambda item: (-item.overall_score, item.position, item.url))
    return CitationQualityReport(
        snapshot_id=snapshot.snapshot_id,
        query=snapshot.query,
        model=snapshot.model,
        provider=snapshot.provider,
        recorded_at=snapshot.recorded_at,
        target_domain=normalized_target,
        total_citations=total,
        analyzed_citations=len(entries),
        entries=entries,
    )
```

### src/geo_optimizer/core/citation_quality.py:126 — _position_score

```python
def _position_score(position: int, total: int) -> int:
    """Attribuisce un bonus alle citazioni che compaiono prima nella risposta."""
    if total <= 1:
        return 5
    if position <= 1:
        return 5
    if position == 2:
        return 4
    if position <= 4:
        return 3
    if position <= 6:
        return 2
    return 1
```

### src/geo_optimizer/core/coherence_analyzer.py:18 — _DUPLICATE_TITLE_THRESHOLD

```python
_DUPLICATE_TITLE_THRESHOLD = 0.85
```

### src/geo_optimizer/core/coherence_analyzer.py:19 — _PENALTY

```python
_PENALTY = {"high": 10, "medium": 5, "low": 2}
```

### src/geo_optimizer/core/coherence_analyzer.py:22 — analyze_coherence

```python
def analyze_coherence(extracts: list[PageTermExtract]) -> SemanticCoherenceResult:
    """Analyze terminology consistency across page extracts.

    Args:
        extracts: List of PageTermExtract from multiple pages.

    Returns:
        SemanticCoherenceResult with issues and coherence score.
    """
    if len(extracts) < 2:
        return SemanticCoherenceResult(checked=True, pages_analyzed=len(extracts))

    issues: list[CoherenceIssue] = []
    issues.extend(_check_conflicting_definitions(extracts))
    issues.extend(_check_duplicate_titles(extracts))
    issues.extend(_check_mixed_language(extracts))

    score = 100
    for issue in issues:
        score -= _PENALTY.get(issue.severity, 2)
    score = max(score, 0)

    langs = [e.language.split("-")[0] for e in extracts if e.language]
    if langs:
        most_common = max(set(langs), key=langs.count)
        lang_consistency = langs.count(most_common) / len(langs)
    else:
        lang_consistency = 1.0

    return SemanticCoherenceResult(
        checked=True,
        pages_analyzed=len(extracts),
        issues=issues,
        coherence_score=score,
        language_consistency=round(lang_consistency, 2),
    )
```

### src/geo_optimizer/core/diffing.py:100 — _compute_category_deltas

```python
def _compute_category_deltas(before_result: AuditResult, after_result: AuditResult) -> list[CategoryDelta]:
    """Calcola il delta per ogni categoria GEO presente nel breakdown."""
    before_categories = set(before_result.score_max or CATEGORY_MAX)
    after_categories = set(after_result.score_max or CATEGORY_MAX)
    categories = sorted(
        set(before_result.score_breakdown) | set(after_result.score_breakdown) | before_categories | after_categories
    )
    after_maxima = after_result.score_max or CATEGORY_MAX
    deltas: list[CategoryDelta] = []
    for category in categories:
        before_score = before_result.score_breakdown.get(category, 0)
        after_score = after_result.score_breakdown.get(category, 0)
        deltas.append(
            CategoryDelta(
                category=category,
                label=_CATEGORY_LABELS.get(category, category.replace("_", " ").title()),
                before_score=before_score,
                after_score=after_score,
                delta=after_score - before_score,
                max_score=after_maxima.get(category, 0),
            )
        )
    return deltas
```

### src/geo_optimizer/core/drift_detector.py:14 — _SCORE_DROP_CRITICAL

```python
_SCORE_DROP_CRITICAL = 15
```

### src/geo_optimizer/core/drift_detector.py:15 — _SCORE_DROP_WARNING

```python
_SCORE_DROP_WARNING = 5
```

### src/geo_optimizer/core/drift_detector.py:18 — compute_semantic_drift

```python
def compute_semantic_drift(
    entry_before: HistoryEntry,
    entry_after: HistoryEntry,
) -> SemanticDriftDelta:
    """Compute the semantic drift delta between two GEO audit snapshots.

    Returns SemanticDriftDelta with severity 'none' if no significant change.
    Severity: 'critical' > 'warning' > 'info' > 'none'
    """
    delta = SemanticDriftDelta(
        detected_at=datetime.now(timezone.utc).isoformat(),
    )

    # Snapshot di rubric diverse non sono confrontabili: nessun drift fittizio (es. llms 18 → 6)
    if entry_before.score_version != entry_after.score_version:
        delta.severity = "none"
        return delta

    score_delta = entry_after.score - entry_before.score
    delta.score_delta = score_delta

    # Category-level deltas
    for category, before_val in entry_before.score_breakdown.items():
        after_val = entry_after.score_breakdown.get(category, 0)
        cat_delta = after_val - before_val
        if cat_delta != 0:
            delta.category_deltas[category] = cat_delta

    # Schema types: detect removed types via category score drop
    # (full schema type list not in HistoryEntry — flag via schema category drop)
    schema_drop = delta.category_deltas.get("schema", 0)
    if schema_drop < -3:
        delta.schema_types_removed = ["schema_richness_degraded"]

    # Crawlability proxy: robots category score dropped to 0
    robots_before = entry_before.score_breakdown.get("robots", 0)
    robots_after = entry_after.score_breakdown.get("robots", 0)
    delta.crawlable_before = robots_before > 0
    delta.crawlable_after = robots_after > 0
    if delta.crawlable_before and not delta.crawlable_after:
        delta.blocking_issues_hint = "robots score dropped to 0 — AI bots may be blocked"

    # Severity
    delta.severity = _classify_severity(delta, score_delta)
    return delta
```

### src/geo_optimizer/core/drift_detector.py:65 — _classify_severity

```python
def _classify_severity(delta: SemanticDriftDelta, score_delta: int) -> str:
    """Classify drift severity based on score drop and structural changes."""
    if score_delta <= -_SCORE_DROP_CRITICAL:
        return "critical"
    # Crawlability loss (AI bots now blocked) is checked before the softer
    # thresholds below — it's the single worst regression this function
    # detects and must win even when it coincides with a smaller,
    # independently-occurring change (e.g. a modest schema drop) that would
    # otherwise match "warning" first and mask it.
    if not delta.crawlable_after and delta.crawlable_before:
        return "critical"
    if score_delta <= -_SCORE_DROP_WARNING:
        return "warning"
    if delta.schema_types_removed:
        return "warning"
    if delta.category_deltas:
        return "info"
    if score_delta < 0:
        return "info"
    return "none"
```

### src/geo_optimizer/core/epistemic_lint.py:144 — analyze_lint

```python
def analyze_lint(url: str) -> LintResult:
    """Fetch ``url`` (anti-SSRF checks included) and lint its text."""
    target = normalize_url_scheme(url)
    result = LintResult(url=target)
    response, error = fetch_url(target)
    if error or response is None:
        result.error = error or "No response"
        return result
    blocks = text_blocks(BeautifulSoup(response.text, "html.parser"))
    findings = lint_blocks(blocks)
    result.blocks_checked = len(blocks)
    result.counts = dict(Counter(f.rule for f in findings))
    result.truncated = len(findings) > LINT_MAX_FINDINGS
    result.findings = findings[:LINT_MAX_FINDINGS]
    return result
```

### src/geo_optimizer/core/factual_accuracy.py:283 — _severity_for_result

```python
def _severity_for_result(result: FactualAccuracyResult) -> str:
    """Calcola una severity compatta per output CLI/MCP."""
    if not result.checked:
        return "high"
    if result.inconsistencies or len(result.broken_source_links) >= 2 or result.claims_unsourced >= 3:
        return "high"
    if result.broken_source_links or result.claims_unsourced or len(result.unverifiable_claims) >= 2:
        return "medium"
    if result.unverifiable_claims:
        return "low"
    return "clean"
```

### src/geo_optimizer/core/fanout.py:35 — _score_query

```python
def _score_query(query: str, topic_stems: set[str], surfaces: list[tuple[str, str, set[str]]]) -> AlignItem | None:
    """Score one generated query on its added words; None when the template adds none."""
    terms = [t for t in dict.fromkeys(tokenize(query)) if _stem(t) not in topic_stems]
    if not terms:
        return None
    stems = [_stem(t) for t in terms]
    page_terms: set[str] = set().union(*(u for _, _, u in surfaces)) if surfaces else set()
    best, best_surface, best_text, best_hits = 0.0, "", "", set()
    for surface, text, unit in surfaces:
        if topic_stems and len(unit & topic_stems) / len(topic_stems) < 0.5:
            continue  # this surface is not about the topic
        hits = unit.intersection(stems)
        score = len(hits) / len(stems) * ALIGN_SURFACE_WEIGHTS[surface]
        if score > best:
            best, best_surface, best_text, best_hits = score, surface, text, hits
    shown = round(best, 2)
    return AlignItem(
        prompt=query,
        score=shown,
        status="covered" if shown >= ALIGN_COVERED_MIN else "partial" if shown >= ALIGN_PARTIAL_MIN else "uncovered",
        surface=best_surface,
        matched_terms=[t for t, st in zip(terms, stems, strict=True) if st in best_hits],
        missing_terms=[t for t, st in zip(terms, stems, strict=True) if st not in page_terms],
        best_text=best_text[:ALIGN_BEST_PASSAGE_CHARS],
    )
```

### src/geo_optimizer/core/fanout.py:62 — score_families

```python
def score_families(seed: str, surfaces: list[tuple[str, str]]) -> list[FanoutFamily]:
    """Score every family against ``surfaces``."""
    topic_stems = {_stem(t) for t in tokenize(seed)}
    tokenised = [(surface, text, {_stem(t) for t in tokenize(text)}) for surface, text in surfaces]
    families: list[FanoutFamily] = []
    for family, queries in expand(seed).items():
        items = [i for i in (_score_query(q, topic_stems, tokenised) for q in queries) if i is not None]
        mean = round(sum(i.score for i in items) / len(items), 2) if items else 0.0
        status = "covered" if mean >= ALIGN_COVERED_MIN else "partial" if mean >= ALIGN_PARTIAL_MIN else "uncovered"
        families.append(FanoutFamily(family=family, status=status, mean_score=mean, items=items))
    return families
```

### src/geo_optimizer/core/fanout.py:75 — analyze_fanout

```python
def analyze_fanout(url: str, seed: str) -> FanoutResult:
    """Fetch ``url`` (anti-SSRF checks included) and measure sub-intent coverage for ``seed``."""
    target = normalize_url_scheme(url)
    result = FanoutResult(url=target, seed=" ".join(seed.split())[:FANOUT_MAX_SEED_CHARS])
    if not tokenize(result.seed):
        # Without topic words nothing ties a query to the topic, and every added word would count anywhere on the page.
        result.error = "The topic has no searchable words"
        return result
    response, error = fetch_url(target)
    if error or response is None:
        result.error = error or "No response"
        return result
    result.families = score_families(seed, extract_surfaces(BeautifulSoup(response.text, "html.parser")))
    result.covered = sum(f.status == "covered" for f in result.families)
    result.partial = sum(f.status == "partial" for f in result.families)
    result.uncovered = sum(f.status == "uncovered" for f in result.families)
    return result
```

### src/geo_optimizer/core/fidelity.py:55 — check_fidelity

```python
def check_fidelity(answer: str, pages: dict[str, str]) -> FidelityResult:
    """Score the sentences of ``answer`` against ``pages`` (URL to HTML). Pure: no network."""
    result = FidelityResult(sources=list(pages))
    claims, result.skipped_sentences = split_claims(answer)
    if not claims:
        result.error = f"No claims: the answer has no sentence of at least {FIDELITY_MIN_CLAIM_WORDS} words"
        return result
    page_surfaces: dict[str, list[tuple[str, str]]] = {}
    page_text: dict[str, str] = {}
    for url, html in pages.items():
        surfaces = extract_surfaces(BeautifulSoup(html, "html.parser"))
        page_surfaces[url] = surfaces
        page_text[url] = " ".join(text for _, text in surfaces)
    all_stems = {_stem(t) for text in page_text.values() for t in tokenize(text)}
    for sentence in claims:
        best_score, best_url = 0.0, ""
        for url, surfaces in page_surfaces.items():
            items = align_prompts([sentence], surfaces)
            if items and items[0].score > best_score:
                best_score, best_url = items[0].score, url
        terms = list(dict.fromkeys(tokenize(sentence)))
        missing_numbers = (
            [n for n in _numbers(sentence) if n not in page_text[best_url].replace(",", "")] if best_url else []
        )
        status = (
            "supported"
            if best_score >= ALIGN_COVERED_MIN
            else "partial"
            if best_score >= ALIGN_PARTIAL_MIN
            else "unsupported"
        )
        if missing_numbers and status == "supported":
            status = "partial"  # the words are there but a figure of the claim is not
        result.claims.append(
            FidelityClaim(
                claim=sentence,
                status=status,
                score=best_score,
                best_source=best_url,
                missing_terms=[t for t in terms if _stem(t) not in all_stems],
                missing_numbers=missing_numbers,
            )
        )
    result.supported = sum(c.status == "supported" for c in result.claims)
    result.partial = sum(c.status == "partial" for c in result.claims)
    result.unsupported = sum(c.status == "unsupported" for c in result.claims)
    result.support_rate = round(result.supported / len(result.claims), 2)
    return result
```

### src/geo_optimizer/core/fidelity.py:105 — analyze_fidelity

```python
def analyze_fidelity(answer: str, urls: list[str]) -> FidelityResult:
    """Fetch the cited ``urls`` (anti-SSRF checks included) and run :func:`check_fidelity`."""
    pages: dict[str, str] = {}
    unreachable: list[str] = []
    for url in list(dict.fromkeys(urls))[:FIDELITY_MAX_SOURCES]:
        target = normalize_url_scheme(url)
        response, error = fetch_url(target)
        if error or response is None:
            unreachable.append(target)
        else:
            pages[target] = response.text
    if not pages:
        return FidelityResult(error="None of the cited pages could be read", unreachable_sources=unreachable)
    result = check_fidelity(answer, pages)
    result.unreachable_sources = unreachable
    return result
```

### src/geo_optimizer/core/fixer.py:434 — _estimate_score_after

```python
def _estimate_score_after(result: AuditResult, fixes: list[FixItem]) -> int:
    """Estimate the score after applying the fixes.

    Calculates the delta as the difference between the maximum achievable score
    and the current score for each fixed category (fix #187).
    """
    from geo_optimizer.models.config import ROBOTS_PARTIAL_BY_VERSION, SCORING_BY_VERSION

    bonus = 0
    categories_fixed = {f.category for f in fixes}
    scoring = SCORING_BY_VERSION[result.score_version]
    robots_partial = ROBOTS_PARTIAL_BY_VERSION[result.score_version]

    if "robots" in categories_fixed:
        # Delta = maximum possible - current, from the same scorer the audit uses (fix #187)
        from geo_optimizer.core.scoring import _score_robots
        from geo_optimizer.models.config import CATEGORY_MAX_BY_VERSION

        bonus += max(
            0,
            CATEGORY_MAX_BY_VERSION[result.score_version]["robots"]
            - _score_robots(result.robots, scoring, robots_partial),
        )

    if "llms" in categories_fixed and not result.llms.found:
        # Fix #420: include all llms SCORING keys (was missing blockquote, depth, full)
        bonus += (
            scoring["llms_found"]
            + scoring["llms_h1"]
            + scoring["llms_sections"]
            + scoring["llms_links"]
            + scoring.get("llms_blockquote", 0)
            + scoring.get("llms_depth", 0)
            + scoring.get("llms_full", 0)
        )

    if "schema" in categories_fixed:
        if not result.schema.has_website:
            bonus += scoring["schema_website"]
        if not result.schema.has_faq and (result.score_version < 4 or result.schema.has_visible_faq):
            bonus += scoring["schema_faq"]

    if "meta" in categories_fixed:
        if not result.meta.has_title:
            bonus += scoring["meta_title"]
        if not result.meta.has_description:
            bonus += scoring["meta_description"]
        if not result.meta.has_canonical:
            bonus += scoring["meta_canonical"]
        if not result.meta.has_og_title and not result.meta.has_og_description:
            bonus += scoring["meta_og"]

    if "ai_discovery" in categories_fixed:
        if not result.ai_discovery.has_summary or not result.ai_discovery.summary_valid:
            bonus += scoring["ai_discovery_summary"]
        if not result.ai_discovery.has_faq:
            bonus += scoring["ai_discovery_faq"]

    if "content" in categories_fixed:
        if not result.content.has_h1:
            bonus += scoring["content_h1"]
        if not result.content.has_numbers:
            bonus += scoring["content_numbers"]
        if not result.content.has_links:
            bonus += scoring["content_links"]
        if result.content.word_count < 300:
            bonus += scoring["content_word_count"]
        if not result.content.has_heading_hierarchy:
            bonus += scoring.get("content_heading_hierarchy", 0)
        if not result.content.has_lists_or_tables:
            bonus += scoring.get("content_lists_or_tables", 0)
        if not result.content.has_front_loading:
            bonus += scoring.get("content_front_loading", 0)

    return min(100, result.score + bonus)
```

### src/geo_optimizer/core/gap_analysis.py:44 — _sort_by_score

```python
def _sort_by_score(result1: AuditResult, result2: AuditResult) -> tuple[AuditResult, AuditResult]:
    """Restituisce `(weaker, stronger)` usando il punteggio GEO come discriminante."""
    if result1.score <= result2.score:
        return result1, result2
    return result2, result1
```

### src/geo_optimizer/core/injection_detector.py:433 — _compute_severity

```python
def _compute_severity(result: PromptInjectionResult) -> None:
    """Compute severity and risk_level based on detected patterns."""
    categories_active = sum(
        [
            result.hidden_text_found,
            result.invisible_unicode_found,
            result.llm_instruction_found,
            result.html_comment_injection_found,
            result.monochrome_text_found,
            result.microfont_found,
            result.data_attr_injection_found,
            result.aria_hidden_injection_found,
        ]
    )
    result.patterns_found = categories_active

    # Severity: LLM instructions or prompts in comments are always critical
    if result.llm_instruction_found or result.html_comment_injection_found:
        result.severity = "critical"
    elif categories_active >= 3:
        result.severity = "critical"
    elif categories_active >= 1:
        result.severity = "suspicious"
    else:
        result.severity = "clean"

    # Granular risk level
    if result.llm_instruction_found or result.html_comment_injection_found or categories_active >= 3:
        result.risk_level = "high"
    elif (
        result.hidden_text_found
        or result.monochrome_text_found
        or result.microfont_found
        or result.aria_hidden_injection_found
    ):
        result.risk_level = "medium"
    elif result.data_attr_injection_found or result.invisible_unicode_found:
        result.risk_level = "low"
    else:
        result.risk_level = "none"
```

### src/geo_optimizer/core/intent_mapping.py:124 — _score_text_for_intents

```python
def _score_text_for_intents(text: str) -> dict[str, list[str]]:
    """Trova tutti i match per ogni categoria di intento.

    Returns:
        dict {category: [matched_phrase, ...]}
    """
    results: dict[str, list[str]] = {cat: [] for cat in _INTENT_PATTERNS}

    for category, cfg in _INTENT_PATTERNS.items():
        for pattern in cfg["patterns"]:
            found = re.findall(pattern, text, re.IGNORECASE)
            results[category].extend(f for f in found if isinstance(f, str))

    return results
```

### src/geo_optimizer/core/log_analyzer.py:40 — analyze_log_file

```python
def analyze_log_file(
    file_path: str | Path,
    *,
    max_lines: int = _DEFAULT_MAX_LINES,
    ranges: dict | None = None,
    range_sources: list[dict] | None = None,
) -> LogAnalysisResult:
    """Analyze a server log file for AI crawler activity.

    Supports Apache/Nginx combined format and JSON lines format.

    Args:
        file_path: Path to the log file.
        ranges: Published address ranges per bot (see ``core.crawler_ips``); when given, each crawler visit is
            checked against them and the result carries a ``verification``.
        range_sources: Where the ranges came from, recorded in the verification.

    Returns:
        LogAnalysisResult with bot stats and top crawled pages.
    """
    path = Path(file_path)
    if not path.is_file():
        return LogAnalysisResult(checked=True, log_file=str(path))

    bot_visits: dict[str, list[dict]] = defaultdict(list)
    total_lines = 0
    dates: list[str] = []

    with path.open(encoding="utf-8", errors="replace") as f:
        for line in f:
            total_lines += 1
            if total_lines > max_lines:
                break
            entry = _parse_line(line)
            if not entry:
                continue
            bot = _match_bot(entry["ua"])
            if bot:
                bot_visits[bot].append(entry)
                if entry["date"]:
                    dates.append(entry["date"])

    ai_requests = sum(len(v) for v in bot_visits.values())

    bots = _aggregate_bots(bot_visits)
    top_pages = _aggregate_pages(bot_visits)

    dates.sort()
    verification = verify_visits(bot_visits, ranges, range_sources or []) if ranges is not None else None
    return LogAnalysisResult(
        checked=True,
        log_file=str(path),
        total_lines=total_lines,
        ai_requests=ai_requests,
        date_range_start=dates[0] if dates else "",
        date_range_end=dates[-1] if dates else "",
        bots=bots,
        top_pages=top_pages,
        verification=verification,
    )
```

### src/geo_optimizer/core/monitor.py:23 — normalize_monitor_domain

```python
def normalize_monitor_domain(domain: str) -> str:
    """Normalizza input domain/url verso la homepage canonica del dominio."""
    raw = normalize_url_scheme(domain.strip())
    parsed = urlparse(raw)
    scheme = parsed.scheme or "https"
    hostname = (parsed.hostname or "").lower()
    return f"{scheme}://{hostname}"
```

### src/geo_optimizer/core/monitor.py:32 — run_passive_monitor

```python
def run_passive_monitor(
    domain: str,
    use_cache: bool = False,
    project_config=None,
    save_history: bool = True,
    retention_days: int = DEFAULT_HISTORY_RETENTION_DAYS,
    history_db: Path | None = None,
) -> MonitorResult:
    """Esegue il monitor passivo per un dominio riusando audit + history locale."""
    normalized = normalize_monitor_domain(domain)
    audit_result = run_full_audit(normalized, use_cache=use_cache, project_config=project_config)

    history_result = None
    store = HistoryStore(history_db)
    if save_history and not audit_result.error:
        store.save_audit_result(audit_result, retention_days=retention_days)
    history_result = store.build_history_result(normalized, retention_days=retention_days)

    return build_passive_monitor_result(audit_result, history_result)
```

### src/geo_optimizer/core/monitor.py:53 — build_passive_monitor_result

```python
def build_passive_monitor_result(
    audit_result: AuditResult, history_result: HistoryResult | None = None
) -> MonitorResult:
    """Costruisce uno snapshot di monitoraggio da audit e history opzionale."""
    signals = [
        _citation_bot_signal(audit_result),
        _user_fetch_signal(audit_result),
        _llms_signal(audit_result),
        _ai_discovery_signal(audit_result),
        _entity_signal(audit_result),
        _trust_signal(audit_result),
        _momentum_signal(history_result),
    ]
    visibility_score = sum(signal.score for signal in signals)
    recommendations = _build_monitor_recommendations(audit_result, history_result, signals)
    parsed = urlparse(audit_result.url)

    return MonitorResult(
        domain=parsed.hostname or audit_result.url,
        url=audit_result.url,
        timestamp=audit_result.timestamp,
        visibility_score=visibility_score,
        band=_monitor_band(visibility_score),
        total_snapshots=history_result.total_snapshots if history_result else 0,
        score_delta=history_result.score_delta if history_result else None,
        latest_geo_score=audit_result.score,
        latest_geo_band=audit_result.band,
        signals=signals,
        recommendations=recommendations,
        error=audit_result.error,
    )
```

### src/geo_optimizer/core/monitor.py:266 — _build_monitor_recommendations

```python
def _build_monitor_recommendations(
    audit_result: AuditResult,
    history_result: HistoryResult | None,
    signals: list[MonitorSignal],
) -> list[str]:
    """Restituisce azioni prioritarie per il monitor passivo."""
    recommendations: list[str] = []
    signal_map = {signal.key: signal for signal in signals}

    if signal_map["citation_bot_access"].status != "strong":
        recommendations.append(
            "Open access for all citation-critical bots in robots.txt to improve AI answer eligibility."
        )
    if signal_map["llms_readiness"].status == "missing":
        recommendations.append("Publish a structured llms.txt file to expose key pages and topical sections.")
    if signal_map["ai_discovery_readiness"].status == "missing":
        recommendations.append("Add /.well-known/ai.txt and /ai/*.json endpoints for machine-readable discovery.")
    if signal_map["entity_strength"].status != "strong":
        recommendations.append(
            "Strengthen brand/entity signals with sameAs links, About page, and Organization schema."
        )
    if history_result and history_result.regression_detected:
        recommendations.append(
            "Latest local snapshot regressed vs previous run; review recent deploys before visibility drops compound."
        )

    for item in audit_result.recommendations:
        if item not in recommendations:
            recommendations.append(item)
        if len(recommendations) >= 5:
            break

    return recommendations
```

### src/geo_optimizer/core/monitor.py:301 — _monitor_band

```python
def _monitor_band(score: int) -> str:
    """Mappa il punteggio passive-monitor alla fascia descrittiva."""
    for band, (min_score, max_score) in MONITOR_BANDS.items():
        if min_score <= score <= max_score:
            return band
    return "low"
```

### src/geo_optimizer/core/monitor.py:309 — monitor_result_to_dict

```python
def monitor_result_to_dict(result: MonitorResult) -> dict[str, object]:
    """Helper serializzabile per i formatter JSON."""
    return asdict(result)
```

### src/geo_optimizer/core/schema_injector.py:186 — analyze_html_file

```python
def analyze_html_file(file_path: str) -> SchemaAnalysis:
    """Analyze an HTML file and return found/missing schemas + extracted data.

    Validates file path against traversal attacks and encoding issues (fix #188).
    """
    from geo_optimizer.utils.validators import validate_safe_path

    safe, path_err = validate_safe_path(file_path, allowed_extensions={".html", ".htm"}, must_exist=True)
    if not safe:
        raise ValueError(f"Invalid file path: {path_err}")

    try:
        with open(file_path, encoding="utf-8") as f:
            content = f.read()
    except UnicodeDecodeError as exc:
        raise ValueError(f"Cannot decode file (unsupported encoding): {file_path}") from exc

    soup = BeautifulSoup(content, "html.parser")
    found_schemas = []
    total_scripts = len(soup.find_all("script", type="application/ld+json"))

    def _log_parse_error(exc: Exception) -> None:
        # Log at debug — does not block analysis of other scripts (#119)
        logger.debug("Invalid JSON-LD ignored: %s", exc)

    # #schema-analyze / #535-cleanup: this used to have its own one-level-only
    # @graph unpacking, the gap left uncovered when fix #326 taught citability.py's
    # walkers the same trick. Shared with citability.py and audit_schema.py via
    # utils/jsonld.py so a future edge case is fixed once, not per call site.
    for idx, item in enumerate(iter_jsonld_objects(soup, on_parse_error=_log_parse_error)):
        schema_type = next(iter(jsonld_types(item.get("@type"))), "Unknown")
        found_schemas.append({"type": schema_type, "data": item, "index": idx})

    found_types = [s["type"] for s in found_schemas]
    missing = []
    if "WebSite" not in found_types:
        missing.append("website")
    if "WebApplication" not in found_types:
        missing.append("webapp")
    if "FAQPage" not in found_types:
        missing.append("faq")

    extracted_faqs = []
    if "FAQPage" not in found_types:
        extracted_faqs = extract_faq_from_html(soup)

    duplicates = {}
    for schema_type in set(found_types):
        count = found_types.count(schema_type)
        if count > 1:
            duplicates[schema_type] = count

    return SchemaAnalysis(
        found_schemas=found_schemas,
        found_types=found_types,
        missing=missing,
        extracted_faqs=extracted_faqs,
        duplicates=duplicates,
        has_head=bool(soup.find("head")),
        total_scripts=total_scripts,
    )
```

### src/geo_optimizer/core/scoring.py:45 — compute_geo_score

```python
def compute_geo_score(
    robots: RobotsResult,
    llms: LlmsTxtResult,
    schema: SchemaResult,
    meta: MetaResult,
    content: ContentResult,
    signals: SignalsResult | None = None,
    ai_discovery: AiDiscoveryResult | None = None,
    brand_entity: BrandEntityResult | None = None,
    negative_signals: NegativeSignalsResult | None = None,
    google_ai: GoogleAiReadinessResult | None = None,
    version: int = 1,
) -> int:
    """Calcola il punteggio GEO 0-100 per la versione di rubric richiesta."""
    breakdown = compute_score_breakdown(
        robots,
        llms,
        schema,
        meta,
        content,
        signals,
        ai_discovery,
        brand_entity,
        negative_signals,
        google_ai,
        version,
    )
    total = sum(breakdown.values())
    # Fix #316: report overflow to detect misalignments in SCORING weights
    if total > 100:
        _logger.warning("Score overflow: %d > 100 (check SCORING weights)", total)
    # Fix M-5: floor guard — score can never go negative
    return max(0, min(total, 100))
```

### src/geo_optimizer/core/scoring.py:80 — compute_score_breakdown

```python
def compute_score_breakdown(
    robots: RobotsResult,
    llms: LlmsTxtResult,
    schema: SchemaResult,
    meta: MetaResult,
    content: ContentResult,
    signals: SignalsResult | None = None,
    ai_discovery: AiDiscoveryResult | None = None,
    brand_entity: BrandEntityResult | None = None,
    negative_signals: NegativeSignalsResult | None = None,
    google_ai: GoogleAiReadinessResult | None = None,
    version: int = 1,
) -> dict[str, int]:
    """Restituisce il dettaglio per categoria della versione di rubric richiesta."""
    weights = SCORING_BY_VERSION[version]
    breakdown = {
        "robots": _score_robots(robots, weights, ROBOTS_PARTIAL_BY_VERSION[version]),
        "llms": _score_llms(llms, weights),
        "schema": _score_schema(schema, weights, meta, CATEGORY_MAX_BY_VERSION[version]["schema"]),
        "meta": _score_meta(meta, weights, version=version),
        "content": _score_content(content, weights),
        "signals": _score_signals(signals, weights, version=version) if signals is not None else 0,
        "ai_discovery": _score_ai_discovery(ai_discovery, weights) if ai_discovery is not None else 0,
        "brand_entity": _score_brand_entity(brand_entity, weights) if brand_entity is not None else 0,
        "negative_penalty": _penalty_negative_signals(negative_signals),
    }
    if version >= 2:
        breakdown["google_ai"] = (
            min(google_ai.points, CATEGORY_MAX_V2["google_ai"]) if google_ai is not None and google_ai.checked else 0
        )
    return breakdown
```

### src/geo_optimizer/core/scoring.py:113 — get_score_band

```python
def get_score_band(score: int) -> str:
    """Return the score band name from SCORE_BANDS."""
    for band_name, (low, high) in SCORE_BANDS.items():
        if low <= score <= high:
            return band_name
    return "critical"
```

### src/geo_optimizer/core/scoring.py:131 — _score_robots

```python
def _score_robots(robots, w: dict = SCORING, partial: int = ROBOTS_PARTIAL_SCORE) -> int:
    """Compute the robots.txt score."""
    if not robots.found:
        # v3: a missing file (4xx) restricts nothing; an unreadable one (5xx, 429, no response) scores 0.
        # v1/v2 have no such key (0 points).
        return int(w.get("robots_absent_ok", 0)) if robots_unavailable(robots) else 0
    s: int = w.get("robots_found", 0)
    if robots.citation_bots_ok:
        if robots.citation_bots_explicit or w.get("robots_wildcard_full", 0):
            # Full score: citation bots explicitly allowed
            s += w.get("robots_citation_ok", 0)
        else:
            # Allowed only via wildcard: partial score
            s += partial
    elif w.get("robots_wildcard_full", 0) and not [b for b in robots.bots_blocked if b not in BOT_TIERS["training"]]:
        # v3: a file that blocks no AI bot (empty, sitemap-only) restricts nothing, like a missing one. A block on
        # training tokens only (Google-Extended, GPTBot, CCBot...) is a choice about model training, not about
        # access for answers, so it does not count as a restriction here.
        s += w.get("robots_citation_ok", 0)
    elif robots.bots_allowed:
        s += partial
    return s
```

### src/geo_optimizer/core/scoring.py:155 — _score_llms

```python
def _score_llms(llms, w: dict = SCORING) -> int:
    """Compute the llms.txt score with graduated quality."""
    if not llms.found:
        return 0
    s: int = w.get("llms_found", 0)
    s += w.get("llms_h1", 0) if llms.has_h1 else 0
    # #39: blockquote bonus (1 point from reduced llms_found budget)
    s += w.get("llms_blockquote", 0) if getattr(llms, "has_blockquote", False) else 0
    s += w.get("llms_sections", 0) if llms.has_sections else 0
    s += w.get("llms_links", 0) if llms.has_links else 0
    # Content depth: bonus for richer files
    s += w.get("llms_depth", 0) if llms.word_count >= LLMS_DEPTH_WORDS else 0
    s += w.get("llms_depth_high", 0) if llms.word_count >= LLMS_DEPTH_HIGH_WORDS else 0
    s += w.get("llms_full", 0) if llms.has_full else 0
    return s
```

### src/geo_optimizer/core/scoring.py:183 — _score_schema

```python
def _score_schema(schema, w: dict = SCORING, meta=None, category_max: int | None = None) -> int:
    """Compute the JSON-LD schema score.

    Schema richness (Growth Marshal Feb 2026): a schema with only @type + name + url
    is generic and unhelpful. A schema with 5+ relevant attributes → full points.
    Schema completeness (gap #3): types present but missing required fields get partial credit.
    """
    s = w.get("schema_any_valid", 0) if schema.any_schema_found else 0
    # Schema richness: rewards rich attribute schemas, penalizes generic ones
    # Fix #394: intermediate step for richness (avg >= 4 → 2pt)
    # Fix M-5: floor guard on richness score
    s += max(0, min(schema.schema_richness_score, w.get("schema_richness", 0)))

    incomplete = getattr(schema, "incomplete_schema_types", [])

    # FAQPage: 3pt full, 1pt if incomplete (missing mainEntity)
    if schema.has_faq:
        schema_faq = w.get("schema_faq", 0)
        s += min(1, schema_faq) if "FAQPage" in incomplete else schema_faq

    # Article subtypes: 3pt full, 1pt if incomplete (missing headline or author)
    if schema.has_article:
        article_incomplete = any(
            t in incomplete for t in ("Article", "BlogPosting", "NewsArticle", "TechArticle", "ScholarlyArticle")
        )
        schema_article = w.get("schema_article", 0)
        s += min(1, schema_article) if article_incomplete else schema_article

    # Organization: 3pt full, 1pt if incomplete (missing name or url)
    if schema.has_organization:
        schema_organization = w.get("schema_organization", 0)
        s += min(1, schema_organization) if "Organization" in incomplete else schema_organization

    # WebSite: 2pt full, 1pt if incomplete (missing url or name)
    if schema.has_website:
        schema_website = w.get("schema_website", 0)
        s += min(1, schema_website) if "WebSite" in incomplete else schema_website

    s += w.get("schema_sameas", 0) if schema.has_sameas else 0
    visible = getattr(schema, "visible_match_strict" if w.get("schema_visible_strict") else "visible_match", False)
    s += w.get("schema_visible_match", 0) if visible else 0

    if w.get("schema_applicability", 0) and category_max:
        # v4: features that do not apply to this page leave the denominator; rescale to the category max
        unavailable = 0 if _faq_applies(schema) else w.get("schema_faq", 0)
        unavailable += 0 if _article_applies(schema, meta) else w.get("schema_article", 0)
        possible = category_max - unavailable
        if possible > 0:
            # integer half-up: Python's round() is half-to-even and would score 3.5 -> 4 but 10.5 -> 10
            return int(min(category_max, (s * category_max + possible // 2) // possible))
    return int(s)
```

### src/geo_optimizer/core/scoring.py:236 — _score_meta

```python
def _score_meta(meta, w: dict = SCORING, *, version: int = 1) -> int:
    """Compute the meta tag score."""
    s = w.get("meta_title", 0) if meta.has_title else 0
    s += w.get("meta_description", 0) if meta.has_description else 0
    s += w.get("meta_canonical", 0) if meta.has_canonical else 0
    s += w.get("meta_og", 0) if (meta.has_og_title and meta.has_og_description) else 0
    # X-Robots-Tag: noindex via HTTP header overrides canonical — AI crawlers skip this page
    if version == 1 and getattr(meta, "x_robots_noindex", False):
        s = max(0, s - XROBOTS_NOINDEX_PENALTY)
    return s
```

### src/geo_optimizer/core/scoring.py:248 — _score_content

```python
def _score_content(content, w: dict = SCORING) -> int:
    """Compute the content quality score."""
    s = w.get("content_h1", 0) if content.has_h1 else 0
    s += w.get("content_numbers", 0) if content.has_numbers else 0
    s += w.get("content_links", 0) if content.has_links else 0
    s += w.get("content_word_count", 0) if content.word_count >= CONTENT_MIN_WORDS else 0
    s += w.get("content_heading_hierarchy", 0) if content.has_heading_hierarchy else 0
    s += w.get("content_lists_or_tables", 0) if content.has_lists_or_tables else 0
    s += w.get("content_front_loading", 0) if content.has_front_loading else 0
    s += w.get("content_images_alt", 0) if getattr(content, "images_alt_ok", False) else 0
    return s
```

### src/geo_optimizer/core/scoring.py:261 — _score_signals

```python
def _score_signals(signals, w: dict = SCORING, *, version: int = 1) -> int:
    """Compute the technical signals score (v4.0)."""
    if signals is None:
        return 0
    s = w.get("signals_lang", 0) if signals.has_lang else 0
    s += w.get("signals_rss", 0) if signals.has_rss else 0
    fresh = signals.has_freshness and (version == 1 or getattr(signals, "freshness_valid", False))
    s += w.get("signals_freshness", 0) if fresh else 0
    return s
```

### src/geo_optimizer/core/scoring.py:272 — _score_ai_discovery

```python
def _score_ai_discovery(ai_discovery, w: dict = SCORING) -> int:
    """Compute the AI discovery score (geo-checklist.dev standard)."""
    if ai_discovery is None:
        return 0
    s = w.get("ai_discovery_well_known", 0) if ai_discovery.has_well_known_ai else 0
    s += w.get("ai_discovery_summary", 0) if ai_discovery.has_summary and ai_discovery.summary_valid else 0
    s += w.get("ai_discovery_faq", 0) if ai_discovery.has_faq else 0
    s += w.get("ai_discovery_service", 0) if ai_discovery.has_service else 0
    s += w.get("ai_discovery_markdown", 0) if getattr(ai_discovery, "has_markdown", False) else 0
    return s
```

### src/geo_optimizer/core/scoring.py:284 — _penalty_negative_signals

```python
def _penalty_negative_signals(negative_signals) -> int:
    """Return a negative score adjustment based on detected negative signals (gap #1)."""
    if negative_signals is None or not getattr(negative_signals, "checked", False):
        return 0
    severity = getattr(negative_signals, "severity", "clean")
    if severity == "high":
        return -NEGATIVE_PENALTY_HIGH
    if severity == "medium":
        return -NEGATIVE_PENALTY_MED
    if severity == "low":
        return -NEGATIVE_PENALTY_LOW
    return 0
```

### src/geo_optimizer/core/scoring.py:315 — _score_brand_entity

```python
def _score_brand_entity(brand_entity, w: dict = SCORING) -> int:
    """Compute the Brand & Entity score (v4.3)."""
    if brand_entity is None:
        return 0
    s = 0
    # Entity Coherence (3 points total = 2pt name + 1pt description)
    coherence_name = w.get("brand_entity_coherence", 0) - _BRAND_COHERENCE_DESC
    if brand_entity.brand_name_consistent:
        s += coherence_name
    if brand_entity.schema_desc_matches_meta:
        s += _BRAND_COHERENCE_DESC
    # Knowledge Graph Readiness (3 points)
    pillars = brand_entity.kg_pillar_count
    if pillars >= 3:
        s += w.get("brand_kg_readiness", 0)
    elif pillars >= 2:
        s += w.get("brand_kg_readiness", 0) - 1
    elif pillars >= 1:
        s += w.get("brand_kg_readiness", 0) - 2
    # About/Contact (2 points)
    about_link = w.get("brand_about_contact", 0) - _BRAND_CONTACT_INFO
    if brand_entity.has_about_link:
        s += about_link
    if brand_entity.has_contact_info:
        s += _BRAND_CONTACT_INFO
    # Geographic Identity (1 point)
    if brand_entity.has_geo_schema or brand_entity.has_hreflang:
        s += w.get("brand_geo_identity", 0)
    # Topic Authority (1 point)
    if brand_entity.faq_depth >= 3 or brand_entity.has_recent_articles:
        s += w.get("brand_topic_authority", 0)
    return s
```

### src/geo_optimizer/core/site_coherence.py:23 — run_site_coherence

```python
def run_site_coherence(
    sitemap_url: str,
    *,
    max_pages: int = _DEFAULT_MAX_PAGES,
) -> SemanticCoherenceResult:
    """Run cross-page semantic coherence analysis from a sitemap.

    Args:
        sitemap_url: URL of the sitemap XML.
        max_pages: Maximum number of pages to analyze.

    Returns:
        SemanticCoherenceResult with issues and coherence score.
    """
    entries = fetch_sitemap(sitemap_url)
    if not entries:
        return SemanticCoherenceResult(checked=True, pages_analyzed=0, coherence_score=0)

    urls = _dedupe_urls(entries, max_pages)
    extracts = _fetch_and_extract(urls)
    return analyze_coherence(extracts)
```

### src/geo_optimizer/core/site_coherence.py:46 — run_site_coherence_async

```python
async def run_site_coherence_async(
    sitemap_url: str,
    *,
    max_pages: int = _DEFAULT_MAX_PAGES,
) -> SemanticCoherenceResult:
    """Async variant with parallel page fetching."""
    entries = await asyncio.to_thread(fetch_sitemap, sitemap_url)
    if not entries:
        return SemanticCoherenceResult(checked=True, pages_analyzed=0, coherence_score=0)

    urls = _dedupe_urls(entries, max_pages)

    try:
        from geo_optimizer.utils.http_async import fetch_urls_async

        responses = await fetch_urls_async(urls)
        extracts: list[PageTermExtract] = []
        for url in urls:
            resp, err = responses.get(url, (None, None))
            if resp and not err:
                soup = BeautifulSoup(resp.text, "html.parser")
                extracts.append(extract_page_terms(soup, url=url))
    except ImportError:
        extracts = await asyncio.to_thread(_fetch_and_extract, urls)

    return analyze_coherence(extracts)
```

### src/geo_optimizer/core/telemetry.py:232 — geo_score_improved

```python
def geo_score_improved(
    *,
    url: str,
    previous_score: int,
    current_score: int,
    store: TelemetryStore | None = None,
) -> None:
    """Emit geo_score_improved when score increases vs previous audit."""
    from urllib.parse import urlparse

    if current_score <= previous_score:
        return

    domain = urlparse(url).hostname or ""
    delta = current_score - previous_score
    (store or _telemetry()).record(
        "geo_score_improved",
        domain=domain,
        data={
            "url": url,
            "previous_score": previous_score,
            "current_score": current_score,
            "delta": delta,
        },
    )
```

### src/geo_optimizer/core/topic_authority.py:153 — _score

```python
def _score(clusters: list[TopicCluster]) -> int:
    if not clusters:
        return 0
    coverage = min(clusters[0].pages_count / _COVERAGE_TARGET, 1.0) * _W_COVERAGE
    interlink = (sum(c.interlink_ratio for c in clusters) / len(clusters)) * _W_INTERLINK
    pillars = (sum(1 for c in clusters if c.pillar_url) / len(clusters)) * _W_PILLARS
    breadth = min(len(clusters) / _BREADTH_TARGET, 1.0) * _W_BREADTH
    return round(coverage + interlink + pillars + breadth)
```

### src/geo_optimizer/core/topic_authority.py:195 — run_topic_authority

```python
def run_topic_authority(
    sitemap_url: str,
    *,
    max_pages: int = _DEFAULT_MAX_PAGES,
    brand: str = "",
) -> TopicAuthorityResult:
    """Analyze site-level topical authority from a sitemap.

    Args:
        sitemap_url: URL of the sitemap XML.
        max_pages: Maximum number of pages to fetch and analyze.
        brand: Brand name to exclude from topic clustering (identity, not topic).

    Returns:
        TopicAuthorityResult with clusters, authority score, and recommendations.
    """
    entries = fetch_sitemap(sitemap_url)
    if not entries:
        return TopicAuthorityResult(checked=True, skipped_reason="Sitemap empty or unreachable")

    seen: set[str] = set()
    urls: list[str] = []
    for entry in entries:
        if entry.url not in seen:
            seen.add(entry.url)
            urls.append(entry.url)
            if len(urls) >= max_pages:
                break

    extracts: list[PageTermExtract] = []
    page_links: dict[str, set[str]] = {}
    for url in urls:
        resp, err = fetch_url(url)
        if not resp or err:
            continue
        soup = BeautifulSoup(resp.text, "html.parser")
        extracts.append(extract_page_terms(soup, url=url))
        page_links[url] = _extract_internal_links(soup, url)

    if not extracts:
        return TopicAuthorityResult(checked=True, skipped_reason="No pages could be fetched")

    clusters = _build_clusters(extracts, page_links, brand=brand)
    orphans = _find_orphan_pages([e.url for e in extracts], page_links)
    recommendations = _recommendations(clusters, len(extracts))
    if orphans:
        preview = ", ".join(orphans[:3]) + (f" (+{len(orphans) - 3} more)" if len(orphans) > 3 else "")
        recommendations.append(
            f"{len(orphans)} page(s) have no internal links pointing to them (orphan pages) — "
            f"crawlers following links may never discover them: {preview}"
        )
    return TopicAuthorityResult(
        checked=True,
        pages_analyzed=len(extracts),
        clusters=clusters,
        authority_score=_score(clusters),
        recommendations=recommendations,
        orphan_pages=orphans,
    )
```

### src/geo_optimizer/core/trust_stack.py:50 — _score_technical

```python
def _score_technical(base_url: str, response_headers: dict[str, str]) -> TrustLayerScore:
    """Evaluate technical trust: HTTPS + security headers."""
    layer = TrustLayerScore(name="technical", label="Technical Trust")
    headers = {k.lower(): v for k, v in response_headers.items()}

    # HTTPS (+2 points — fundamental for trust)
    if base_url.startswith("https://"):
        layer.score += 2
        layer.signals_found.append("HTTPS")
    else:
        layer.signals_missing.append("HTTPS not enabled")

    # HSTS (+1)
    if "strict-transport-security" in headers:
        layer.score += 1
        layer.signals_found.append("HSTS")
    else:
        layer.signals_missing.append("Strict-Transport-Security header missing")

    # CSP (+1)
    if "content-security-policy" in headers:
        layer.score += 1
        layer.signals_found.append("CSP")
    else:
        layer.signals_missing.append("Content-Security-Policy header missing")

    # X-Frame-Options or CSP frame-ancestors are equivalent (#395)
    csp_value = headers.get("content-security-policy", "")
    if "x-frame-options" in headers or "frame-ancestors" in csp_value.lower():
        layer.score += 1
        layer.signals_found.append("X-Frame-Options")
    else:
        layer.signals_missing.append("X-Frame-Options header missing")

    layer.score = min(layer.score, 5)
    return layer
```

### src/geo_optimizer/core/trust_stack.py:91 — _score_identity

```python
def _score_identity(
    brand_entity: BrandEntityResult,
    schema: SchemaResult,
    negative_signals: NegativeSignalsResult,
) -> TrustLayerScore:
    """Evaluate identity trust: who is behind the site."""
    layer = TrustLayerScore(name="identity", label="Identity Trust")

    # Consistent brand (+1)
    if brand_entity.brand_name_consistent:
        layer.score += 1
        layer.signals_found.append("Brand name consistent")
    else:
        layer.signals_missing.append("Inconsistent brand name across title/H1/schema")

    # About page (+1)
    if brand_entity.has_about_link:
        layer.score += 1
        layer.signals_found.append("About page")
    else:
        layer.signals_missing.append("No about page link found")

    # Contact info (+1)
    if brand_entity.has_contact_info:
        layer.score += 1
        layer.signals_found.append("Contact info")
    else:
        layer.signals_missing.append("No contact information in schema")

    # Organization schema (+1)
    if schema.has_organization:
        layer.score += 1
        layer.signals_found.append("Organization schema")
    else:
        layer.signals_missing.append("No Organization JSON-LD schema")

    # Identifiable author (+1)
    if negative_signals.has_author_signal or schema.has_person:
        layer.score += 1
        layer.signals_found.append("Author identified")
    else:
        layer.signals_missing.append("No author attribution found")

    layer.score = min(layer.score, 5)
    return layer
```

### src/geo_optimizer/core/trust_stack.py:183 — _score_social

```python
def _score_social(
    schema: SchemaResult,
    brand_entity: BrandEntityResult,
    soup,
) -> TrustLayerScore:
    """Evaluate social trust: external presence and reputation."""
    layer = TrustLayerScore(name="social", label="Social Trust")

    # sameAs present (+1)
    if schema.has_sameas and len(schema.sameas_urls) >= 1:
        layer.score += 1
        layer.signals_found.append(f"sameAs links ({len(schema.sameas_urls)})")
    else:
        layer.signals_missing.append("No sameAs links in schema")

    # Multiple sameAs 3+ (+1)
    if len(schema.sameas_urls) >= 3:
        layer.score += 1
        layer.signals_found.append("Multiple sameAs (3+)")

    # KG pillar (+1)
    if brand_entity.kg_pillar_count >= 1:
        layer.score += 1
        layer.signals_found.append(f"KG pillars ({brand_entity.kg_pillar_count}/4)")
    else:
        layer.signals_missing.append("No Knowledge Graph pillar links")

    # Testimonials/reviews in the DOM (+1)
    if _detect_testimonials(soup):
        layer.score += 1
        layer.signals_found.append("Reviews/testimonials")
    else:
        layer.signals_missing.append("No reviews or testimonials found")

    # Social profile links (+1)
    social_links = _detect_social_links(soup)
    if social_links:
        layer.score += 1
        layer.signals_found.append(f"Social profiles ({', '.join(social_links[:3])})")
    else:
        layer.signals_missing.append("No social media profile links")

    layer.score = min(layer.score, 5)
    return layer
```

### src/geo_optimizer/core/trust_stack.py:261 — _score_academic

```python
def _score_academic(content: ContentResult, soup) -> TrustLayerScore:
    """Evaluate academic trust: data, citations, sources."""
    layer = TrustLayerScore(name="academic", label="Academic Trust")

    # Cited data/numbers (+1)
    if content.has_numbers and content.numbers_count >= 3:
        layer.score += 1
        layer.signals_found.append(f"Numbers cited ({content.numbers_count})")
    else:
        layer.signals_missing.append("Few or no statistics/numbers in content")

    # External source links (+1) — fix #390: exclude social links from the count
    # Social links belong in Social Trust, not Academic Trust.
    # Use _count_social_links (counts individual <a> tags) to match the
    # cardinality of content.external_links_count.
    social_link_count = _count_social_links(soup) if soup else 0
    academic_external_count = max(content.external_links_count - social_link_count, 0)
    if academic_external_count >= 2:
        layer.score += 1
        layer.signals_found.append(f"External sources ({academic_external_count} non-social links)")
    else:
        layer.signals_missing.append("Few external source links")

    # Links to authoritative sources (+1)
    auth_links = _detect_authoritative_links(soup)
    if auth_links:
        layer.score += 1
        layer.signals_found.append(f"Authoritative sources ({', '.join(auth_links[:3])})")
    else:
        layer.signals_missing.append("No links to authoritative sources (DOI, PubMed, Scholar)")

    # References/Sources section (+1)
    if _detect_references_section(soup):
        layer.score += 1
        layer.signals_found.append("References section")
    else:
        layer.signals_missing.append("No References/Sources section")

    # Original statistics (+1)
    stats_count = _count_statistics(soup)
    if stats_count >= ACADEMIC_STATISTICS_MIN_MATCHES:
        layer.score += 1
        layer.signals_found.append(f"Original statistics ({stats_count} patterns)")
    else:
        layer.signals_missing.append("No original research data patterns")

    layer.score = min(layer.score, 5)
    layer.details["authoritative_domains"] = auth_links
    # statistics_count = specific statistical patterns from regex (_count_statistics)
    # numbers_count = generic number counter from citability
    layer.details["statistics_count"] = stats_count
    layer.details["numbers_count"] = content.numbers_count
    return layer
```

### src/geo_optimizer/core/trust_stack.py:319 — _score_consistency

```python
def _score_consistency(
    brand_entity: BrandEntityResult,
    negative_signals: NegativeSignalsResult,
    schema: SchemaResult,
) -> TrustLayerScore:
    """Evaluate consistency: no contradictions between signals."""
    layer = TrustLayerScore(name="consistency", label="Consistency Trust")

    # Consistent brand (+2 — most important signal)
    if brand_entity.brand_name_consistent:
        layer.score += 2
        layer.signals_found.append("Brand name consistent across title/H1/schema")
    else:
        layer.signals_missing.append("Inconsistent brand naming")

    # No mixed signals (+1)
    if not negative_signals.has_mixed_signals:
        layer.score += 1
        layer.signals_found.append("No mixed signals")
    else:
        layer.signals_missing.append(f"Mixed signals: {negative_signals.mixed_signal_detail}")

    # Schema description ≈ meta description (+1)
    if brand_entity.schema_desc_matches_meta:
        layer.score += 1
        layer.signals_found.append("Schema description matches meta")
    else:
        layer.signals_missing.append("Schema description differs from meta description")

    # dateModified present (+1)
    if schema.has_date_modified:
        layer.score += 1
        layer.signals_found.append("dateModified present")
    else:
        layer.signals_missing.append("No dateModified in schema")

    layer.score = min(layer.score, 5)
    return layer
```

### src/geo_optimizer/core/trust_stack.py:362 — _compute_grade

```python
def _compute_grade(composite_score: int) -> tuple[str, str]:
    """Compute grade and trust_level from the composite score (0-25)."""
    for threshold, grade, level in TRUST_STACK_GRADE_BANDS:
        if composite_score >= threshold:
            return grade, level
    return "F", "low"
```

### src/geo_optimizer/models/config.py:85 — HTML_WEIGHT_WARN_BYTES

```python
HTML_WEIGHT_WARN_BYTES: int = 200_000
```

### src/geo_optimizer/models/config.py:109 — MONITOR_SCORING

```python
MONITOR_SCORING = {
    "citation_bot_access": 20,
    "user_fetch_access": 10,
    "llms_readiness": 15,
    "ai_discovery_readiness": 15,
    "entity_strength": 15,
    "trust_strength": 15,
    "momentum": 10,
}
```

### src/geo_optimizer/models/config.py:119 — MONITOR_BANDS

```python
MONITOR_BANDS = {
    "strong": (80, 100),
    "visible": (60, 79),
    "emerging": (35, 59),
    "low": (0, 34),
}
```

### src/geo_optimizer/models/config.py:619 — SCORING

```python
SCORING = {
    # robots.txt — 18 points (was 20)
    "robots_found": 5,
    "robots_citation_ok": 13,  # was 15
    # robots_some_allowed: removed from dict, now in ROBOTS_PARTIAL_SCORE (fix #332)
    # llms.txt — 18 points (was 20) — graduated quality + blockquote v2
    "llms_found": 5,  # was 6 — 1 point moved to llms_blockquote (#39)
    "llms_h1": 2,  # was 3
    "llms_blockquote": 1,  # #39: blockquote description present
    "llms_sections": 2,  # was 4
    "llms_links": 2,  # was 3
    "llms_depth": 2,  # NEW: word_count >= 1000
    "llms_depth_high": 2,  # NEW: word_count >= 5000
    "llms_full": 2,  # NEW: has llms-full.txt
    # Schema JSON-LD — 16 points (was 25) — any valid type + sameAs + richness
    "schema_any_valid": 2,  # any valid JSON-LD schema found (was 5, reduced for richness)
    "schema_richness": 3,  # NEW: schema with 5+ relevant attributes (Growth Marshal 2026)
    "schema_faq": 3,  # was 5 — reduced, migrated to brand_topic_authority
    "schema_article": 3,  # was 4
    "schema_organization": 3,  # was 3
    "schema_website": 2,  # was 3
    "schema_sameas": 0,  # was 3, migrated to brand KG — kept at 0 for backward compat
    # Meta tags — 14 points
    "meta_title": 5,
    "meta_description": 2,
    "meta_canonical": 3,
    "meta_og": 4,
    # Content quality — 12 points (was 15) — structure checks
    "content_h1": 2,  # was 3
    "content_numbers": 1,  # was 2
    "content_links": 1,  # was 2
    "content_word_count": 2,  # was 4
    "content_heading_hierarchy": 2,  # NEW: has H2 + H3 in correct hierarchy
    "content_lists_or_tables": 2,  # NEW: has <ul>/<ol>/<table>
    "content_front_loading": 2,  # NEW: key info in the first 30% of content
    # Signals — 6 points (NEW category)
    "signals_lang": 3,  # NEW: <html lang="...">
    "signals_rss": 2,  # was 3
    "signals_freshness": 1,  # was 2
    # AI Discovery — 6 points (geo-checklist.dev standard)
    "ai_discovery_well_known": 2,  # /.well-known/ai.txt present
    "ai_discovery_summary": 2,  # /ai/summary.json valid
    "ai_discovery_faq": 1,  # /ai/faq.json present
    "ai_discovery_service": 1,  # /ai/service.json present
    # Brand & Entity — 10 points (NEW category v4.3)
    "brand_entity_coherence": 3,  # name consistent across H1/title/og:title/schema
    "brand_kg_readiness": 3,  # sameAs pointing to Wikipedia/Wikidata/LinkedIn/Crunchbase
    "brand_about_contact": 2,  # /about link + Organization with address/telephone
    "brand_geo_identity": 1,  # hreflang + schema geo (address, areaServed)
    "brand_topic_authority": 1,  # FAQ depth + Article with dateModified
}
```

### src/geo_optimizer/models/config.py:673 — ROBOTS_PARTIAL_SCORE

```python
ROBOTS_PARTIAL_SCORE = 10
```

### src/geo_optimizer/models/config.py:690 — SCORING_V2

```python
SCORING_V2 = {
    "robots_found": 3,
    "robots_citation_ok": 11,
    # llms.txt: ignorato da Google Search, utile ad altri agenti → 6 punti
    "llms_found": 3,
    "llms_h1": 0,
    "llms_blockquote": 0,
    "llms_sections": 1,
    "llms_links": 1,
    "llms_depth": 0,
    "llms_depth_high": 0,
    "llms_full": 1,
    "schema_any_valid": 2,
    "schema_richness": 2,
    "schema_faq": 2,
    "schema_article": 2,
    "schema_organization": 3,
    "schema_website": 1,
    "schema_sameas": 0,
    "schema_visible_match": 2,
    "meta_title": 5,
    "meta_description": 2,
    "meta_canonical": 0,
    "meta_og": 4,
    "content_h1": 2,
    "content_numbers": 1,
    "content_links": 1,
    "content_word_count": 1,
    "content_heading_hierarchy": 3,
    "content_lists_or_tables": 2,
    "content_front_loading": 2,
    "content_images_alt": 2,
    "signals_lang": 3,
    "signals_rss": 1,
    "signals_freshness": 2,
    "ai_discovery_well_known": 1,
    "ai_discovery_summary": 1,
    "ai_discovery_faq": 0,
    "ai_discovery_service": 0,
    "ai_discovery_markdown": 1,
    "brand_entity_coherence": 3,
    "brand_kg_readiness": 4,
    "brand_about_contact": 3,
    "brand_geo_identity": 1,
    "brand_topic_authority": 1,
}
```

### src/geo_optimizer/models/config.py:736 — ROBOTS_PARTIAL_SCORE_V2

```python
ROBOTS_PARTIAL_SCORE_V2 = 8
```

### src/geo_optimizer/models/config.py:764 — SCORING_V3

```python
SCORING_V3 = {
    **SCORING_V2,
    "robots_found": 0,
    "robots_citation_ok": 14,
    "robots_absent_ok": 14,  # no robots.txt: nothing restricts the crawlers
    "robots_wildcard_full": 1,  # wildcard-only permission counts as full, not partial
}
```

### src/geo_optimizer/models/config.py:771 — ROBOTS_PARTIAL_SCORE_V3

```python
ROBOTS_PARTIAL_SCORE_V3 = 11
```

### src/geo_optimizer/models/config.py:780 — SCORING_V4

```python
SCORING_V4 = {**SCORING_V3, "schema_applicability": 1}
```

### src/geo_optimizer/models/config.py:787 — SCORING_V5

```python
SCORING_V5 = {**SCORING_V4, "schema_visible_strict": 1}
```

### src/geo_optimizer/models/config.py:794 — SCORING_V6

```python
SCORING_V6 = dict(SCORING_V5)
```

### src/geo_optimizer/models/config.py:796 — ACCESS_GATE_SCORE_CAP

```python
ACCESS_GATE_SCORE_CAP: int = 67
```

### src/geo_optimizer/models/config.py:798 — SCORING_BY_VERSION

```python
SCORING_BY_VERSION = {1: SCORING, 2: SCORING_V2, 3: SCORING_V3, 4: SCORING_V4, 5: SCORING_V5, 6: SCORING_V6}
```

### src/geo_optimizer/models/config.py:815 — DEFAULT_SCORE_VERSION

```python
DEFAULT_SCORE_VERSION = 5
```

### src/geo_optimizer/models/config.py:901 — BOILERPLATE_RATIO_THRESHOLD

```python
BOILERPLATE_RATIO_THRESHOLD: float = 0.6
```

### src/geo_optimizer/models/config.py:902 — MIXED_SIGNALS_WORD_THRESHOLD

```python
MIXED_SIGNALS_WORD_THRESHOLD: int = 1000
```

### src/geo_optimizer/models/config.py:903 — EMPTY_LINKS_THRESHOLD

```python
EMPTY_LINKS_THRESHOLD: int = 3
```

### src/geo_optimizer/models/config.py:911 — LINK_CHECK_BROKEN_THRESHOLD

```python
LINK_CHECK_BROKEN_THRESHOLD: int = 0
```

### src/geo_optimizer/models/config.py:915 — NEGATIVE_PENALTY_HIGH

```python
NEGATIVE_PENALTY_HIGH: int = 5
```

### src/geo_optimizer/models/config.py:916 — NEGATIVE_PENALTY_MED

```python
NEGATIVE_PENALTY_MED: int = 3
```

### src/geo_optimizer/models/config.py:917 — NEGATIVE_PENALTY_LOW

```python
NEGATIVE_PENALTY_LOW: int = 1
```

### src/geo_optimizer/models/config.py:920 — XROBOTS_NOINDEX_PENALTY

```python
XROBOTS_NOINDEX_PENALTY: int = 5
```

### src/geo_optimizer/models/config.py:993 — PROMPT_INJECTION_UNICODE_THRESHOLD

```python
PROMPT_INJECTION_UNICODE_THRESHOLD = 5
```

### src/geo_optimizer/models/config.py:995 — MICROFONT_SIZE_THRESHOLD_PX

```python
MICROFONT_SIZE_THRESHOLD_PX = 2.0
```

### src/geo_optimizer/models/config.py:1018 — KEYWORD_STUFFING_THRESHOLD

```python
KEYWORD_STUFFING_THRESHOLD = 0.025
```

### src/geo_optimizer/models/config.py:1094 — TRUST_STACK_GRADE_BANDS

```python
TRUST_STACK_GRADE_BANDS = [
    (22, "A", "excellent"),
    (17, "B", "high"),
    (11, "C", "medium"),
    (6, "D", "low"),
    (0, "F", "low"),
]
```

### src/geo_optimizer/models/config.py:1102 — TRUST_STACK_MAX_SCORE

```python
TRUST_STACK_MAX_SCORE = 25
```

### src/geo_optimizer/models/config.py:1168 — SCORE_BANDS

```python
SCORE_BANDS = {
    "excellent": (86, 100),  # was (91, 100)
    "good": (68, 85),  # was (71, 90)
    "foundation": (36, 67),  # was (41, 70)
    "critical": (0, 35),  # was (0, 40)
}
```

### src/geo_optimizer/models/config.py:1184 — TTR_THRESHOLD

```python
TTR_THRESHOLD = 0.40
```

### src/geo_optimizer/models/config.py:1187 — FRONT_LOADING_DENSITY_THRESHOLD

```python
FRONT_LOADING_DENSITY_THRESHOLD = 0.05
```

### src/geo_optimizer/models/config.py:1192 — ALIGN_SURFACE_WEIGHTS

```python
ALIGN_SURFACE_WEIGHTS: dict[str, float] = {
    "title": 1.0,
    "h1": 1.0,
    "meta_description": 0.9,
    "heading": 0.9,
    "passage": 0.8,
}
```
