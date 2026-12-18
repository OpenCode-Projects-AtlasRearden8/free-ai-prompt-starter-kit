# Maintenance Checklist

Monthly and quarterly tasks to keep the Free AI Prompt Starter Kit fresh and accurate.

---

## Monthly (Run 1st of each month)

### 1. Link Verification
- [ ] Run automated link checker: `python3 maintenance/link-checker.py`
- [ ] Review any broken links in output
- [ ] Fix or remove dead links
- [ ] Update `last_verified` date in this file

### 2. Content Spot-Check
- [ ] Open 3 random resource files
- [ ] Verify content renders correctly in browser
- [ ] Check for outdated information (model versions, tool names)
- [ ] Verify difficulty badges still accurate

### 3. External Resource Audit
- [ ] Check referenced tools (Ollama, LM Studio, llama.cpp) for major version updates
- [ ] Verify model names still exist on Hugging Face
- [ ] Update any changed install commands

---

## Quarterly (Jan 1, Apr 1, Jul 1, Oct 1)

### 1. Full Content Review
- [ ] Read every .md file in `resources/`
- [ ] Verify accuracy against current best practices
- [ ] Add new prompting techniques if emerged
- [ ] Remove deprecated patterns

### 2. Structure Review
- [ ] Check `index.html` links match actual files
- [ ] Verify `README.md` table of contents is current
- [ ] Update version/date in footer
- [ ] Check printable resources still render correctly

### 3. Community Feedback
- [ ] Review GitHub issues/discussions for resource requests
- [ ] Add requested patterns if validated
- [ ] Credit contributors in CHANGELOG

### 4. Accessibility
- [ ] Run HTML through axe or WAVE checker
- [ ] Verify contrast ratios
- [ ] Check keyboard navigation on index.html
- [ ] Ensure alt text on any images

---

## Annual (Jan 1)

### 1. Architecture Review
- [ ] Evaluate if structure still serves audience
- [ ] Consider new categories (e.g., agents, RAG, eval frameworks)
- [ ] Update idea.md if scope changed
- [ ] Refresh LICENSE year if needed

### 2. Dependency Audit
- [ ] Check for new free resources to include
- [ ] Verify no paid resources accidentally added
- [ ] Update "Alternatives" in idea.md if landscape shifted

---

## Quick Commands

```bash
# Run link checker
python3 maintenance/link-checker.py

# Serve locally to test
python3 -m http.server 8000

# Check all .md files exist
find resources -name "*.md" | wc -l

# Validate HTML
tidy -e index.html 2>&1 | head -20
```

---

## Version Tracking

| Date | Version | Changes | Verified By |
|------|---------|---------|-------------|
| 2026-12-18 | 1.0.0 | Initial release | Asdale Dynamics, LLC |

---

## Emergency Fixes

If critical error found (medical inaccuracy, dangerous code):
1. Fix immediately
2. Commit with message: `fix: [description] - emergency`
3. Update this checklist date
4. Document in CHANGELOG.md

---

*This checklist is part of the Free AI Prompt Starter Kit. Keep it current.*