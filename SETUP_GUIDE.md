## Quick Reference: Setting Up This Project

### For First-Time Users (Cloning from GitHub)

1. **Install uv** (one-time)
   ```bash
   pip install uv
   ```

2. **Clone & Setup**
   ```bash
   git clone <repo-url>
   cd Package-deepdive
   uv sync
   ```

3. **Run Everything**
   ```bash
   # All POCs at once
   uv run python run_all_pocs.py
   
   # Or individual POCs
   uv run python -m compatible.POC1_direct_invocation.main
   ```

### What Gets Installed
- `requests` 2.33.1+ (HTTP library)
- `urllib3` (networking)
- `charset-normalizer` (character encoding)
- `certifi` (SSL certificates)
- `idna` (domain name encoding)

All automatically managed by uv via `uv.lock` for 100% reproducibility!

### Why This Setup is Special

✓ **Reproducible**: `uv.lock` ensures everyone has identical dependency versions
✓ **Fast**: uv is 10-100x faster than pip
✓ **Easy**: One command (`uv sync`) sets everything up
✓ **No Conflicts**: Virtual environment isolated from system Python
✓ **Git-Friendly**: Just commit `pyproject.toml` and `uv.lock`

### File Responsibilities

| File | Purpose |
|------|---------|
| `pyproject.toml` | Declares what this project needs (human-editable) |
| `uv.lock` | Exact versions that work (auto-generated, read-only) |
| `.gitignore` | Prevents virtual env from being committed |
| `run_all_pocs.py` | Convenience script to run everything |
| `README.md` | Comprehensive documentation |

### Troubleshooting

```bash
# Clear everything and resync
uv sync --refresh

# Check what's installed
uv pip list

# Update all dependencies
uv sync --upgrade
```

### Adding New Dependencies

Instead of manually editing `pyproject.toml`:

```bash
# Let uv handle it
uv add package-name

# This updates both pyproject.toml and uv.lock
```

### Key Takeaway

This project is reproducible because:
1. Dependencies are declared in `pyproject.toml`
2. Specific versions are locked in `uv.lock`
3. `uv sync` recreates the exact environment every time
4. No guessing about what "works" - version matching is guaranteed!
