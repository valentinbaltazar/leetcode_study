# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Repository Overview

This is a Python-based data structures and algorithms study repository. It contains solutions to LeetCode-style problems along with detailed code reviews.

## File Structure

- **Root directory**: Solution files (`*.py`) with corresponding review files (`*_review.md`)
- **spec_to_code/**: Implementation exercises where you write code to pass provided test specs

## Running Code

Run any solution file directly (most include their own unit tests):
```bash
python GroupAnagrams.py
python BankingSystem.py
```

For spec_to_code exercises with external test files:
```bash
cd spec_to_code
python test_bank_ledger.py
```

Tests use level-based unlocking via the `LEVEL` environment variable:
```bash
# Windows PowerShell
$env:LEVEL=3; python test_bank_ledger.py

# Windows CMD
set LEVEL=3 && python test_bank_ledger.py

# Unix/Mac
LEVEL=3 python test_bank_ledger.py
```

## Code Review Pattern

Each solution has a `_review.md` file containing:
- Feedback on what was done well
- Issues to fix with suggested corrections
- Complexity analysis (time/space)
- Progressive challenges to extend learning
