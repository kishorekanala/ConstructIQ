# ConstructIQ Development Guidance

**Purpose**: Runtime guidance for developers to apply the Constitution in day-to-day work.  
**Link**: See `.specify/memory/constitution.md` for governance principles.

---

## Quick Reference: The 6 Principles

| Principle | What It Means | Your Action |
|-----------|---------------|------------|
| **I. Test-First (MANDATORY)** | Write tests before code; Red → Green → Refactor | Start every feature with test definitions approved by stakeholders |
| **II. Modular Architecture** | Independent, testable modules with clear contracts | Decompose features into parser/layout/renderer modules; define input/output schemas |
| **III. Code Quality** | Type hints, linting, documentation, simplicity | Run linter pre-commit; add docstrings to all public functions; use type hints |
| **IV. Performance (MANDATORY)** | Hit latency/throughput targets; benchmark regressions | Profile new code; document performance impact >10% in PR comments |
| **V. User Experience** | Clear errors, consistent API, accessible UI | Test keyboard nav; write actionable error messages; keep FPDL syntax intuitive |
| **VI. Observability** | Structured logging, metrics, tracing | Use JSON logging; instrument critical paths; enable debugging without code access |

---

## Development Checklist: Pre-Commit

Before committing code, run:

```bash
# Linting and formatting
npm run lint  # or: python -m pylint src/
npm run format  # or: black src/

# Type checking
npm run type-check  # or: python -m mypy src/

# Unit tests (fast subset)
npm run test:unit  # or: pytest tests/unit/ -v

# Performance check (if modified critical paths)
npm run benchmark:parse  # Record baseline
npm run benchmark:render  # Record baseline
```

If any check fails, fix it. PRs with failing checks will not be reviewed.

---

## Development Workflow: TDD in Practice

### Step 1: Define Acceptance Tests (RED phase)
Create test file `tests/unit/test_fpdl_parser.py` (example):

```python
import pytest
from src.parser import FPDLParser

def test_parse_simple_apartment():
    """Room definitions should parse into AST with correct coordinates"""
    fpdl_spec = """
    rooms:
      kitchen:
        dimensions:
          width: 5.55
          length: 2.86
    """
    parser = FPDLParser()
    ast = parser.parse(fpdl_spec)
    
    assert ast['rooms']['kitchen']['width'] == 5.55
    assert ast['rooms']['kitchen']['length'] == 2.86

def test_invalid_room_overlaps():
    """Overlapping rooms should raise clear, actionable error"""
    fpdl_spec = """
    rooms:
      kitchen:
        position: { x_start: 0, y_start: 0, x_end: 5, y_end: 5 }
      bathroom:
        position: { x_start: 3, y_start: 3, x_end: 8, y_end: 8 }
    """
    parser = FPDLParser()
    
    with pytest.raises(ValueError) as exc_info:
        parser.parse(fpdl_spec)
    
    # Error message MUST be actionable
    assert "overlap" in str(exc_info.value).lower()
    assert "3.0-5.0" in str(exc_info.value)  # Coordinates of conflict
```

**Get approval**: Review these tests with stakeholder before writing any implementation.

### Step 2: Verify Tests Fail (RED)
```bash
pytest tests/unit/test_fpdl_parser.py -v
# Expected: FAILED test_parse_simple_apartment
```

### Step 3: Implement (GREEN)
Create `src/parser.py` with minimal implementation:

```python
class FPDLParser:
    def parse(self, fpdl_spec):
        # Minimal implementation that makes tests pass
        ...
```

Run tests again:
```bash
pytest tests/unit/test_fpdl_parser.py -v
# Expected: PASSED
```

### Step 4: Refactor (REFACTOR)
- Improve code clarity and efficiency
- Add docstrings
- Run tests to ensure behavior unchanged
- Add type hints

```python
def parse(self, fpdl_spec: str) -> dict[str, Any]:
    """
    Parse FPDL specification into abstract syntax tree.
    
    Args:
        fpdl_spec: YAML/JSON floor plan specification
    
    Returns:
        Dictionary with parsed rooms and walls; validated coordinates
    
    Raises:
        ValueError: If rooms overlap, dimensions invalid, or syntax error
    """
    ...
```

---

## Performance Standards: How to Benchmark

### Rendering Performance (example)
Target: <200ms p95 for SVG generation

```python
# tests/performance/test_renderer.py
import time
from statistics import mean, quantiles

def test_renderer_latency():
    renderer = Renderer()
    spec = load_sample_floor_plan()
    
    times = []
    for _ in range(100):
        start = time.perf_counter()
        svg = renderer.render(spec)
        times.append(time.perf_counter() - start)
    
    p95_latency = quantiles(times, n=20)[18]  # 95th percentile
    
    print(f"p95 latency: {p95_latency * 1000:.1f}ms")
    assert p95_latency < 0.200, f"Exceeded target <200ms; got {p95_latency*1000:.1f}ms"
```

Run before and after changes:
```bash
pytest tests/performance/test_renderer.py -v -s

# Output: p95 latency: 185.3ms ✓
```

If performance degrades >10%, document the trade-off in PR:
```
Performance impact:
- Renderer p95 latency: 185ms → 198ms (+7%) ✓ within tolerance
  Reason: Added room label rendering; negligible user impact
```

---

## Code Quality: Type Hints & Documentation

### Type Hints (Required)
```python
# BAD: No types
def parse_room(room_data):
    return {"width": room_data["w"], "length": room_data["l"]}

# GOOD: Clear types
from typing import TypedDict

class RoomDimensions(TypedDict):
    width: float  # meters
    length: float  # meters

def parse_room(room_data: dict[str, Any]) -> RoomDimensions:
    """Parse room dimensions from FPDL specification."""
    return {"width": room_data["w"], "length": room_data["l"]}
```

### Documentation (Required)
```python
def render(self, floor_plan: FloorPlan, format: str = "svg") -> str:
    """
    Render floor plan to visual format.
    
    Args:
        floor_plan: Parsed floor plan with room definitions and walls
        format: Output format; "svg" or "png" (default: svg)
    
    Returns:
        SVG or PNG image data as string (SVG) or bytes (PNG)
    
    Raises:
        ValueError: If format unsupported or floor_plan malformed
        MemoryError: If floor plan exceeds 200MB memory threshold
    
    Example:
        >>> fp = FloorPlan(rooms=[...], walls=[...])
        >>> svg = renderer.render(fp, format="svg")
        >>> with open("floor_plan.svg", "w") as f:
        ...     f.write(svg)
    
    Performance:
        Typical latency <200ms p95 for standard apartment (≤100 rooms)
        See `tests/performance/test_renderer.py` for benchmarks
    """
    ...
```

---

## Error Messages: Make Them Actionable

### Bad Error Message
```
ValueError: Invalid room specification
```

### Good Error Message
```
ValueError: Room 'Bathroom' (x=5.55-7.42, y=5.37-7.0) overlaps with Room 'Kitchen' (x=0-5.55, y=4.14-7.0)
Recommendation: Move 'Bathroom' to the right (increase x_start) or resize it to avoid overlap
```

Implementation:
```python
def validate_rooms(rooms: dict[str, Room]) -> None:
    for i, (name1, room1) in enumerate(rooms.items()):
        for name2, room2 in list(rooms.items())[i+1:]:
            if rooms_overlap(room1, room2):
                raise ValueError(
                    f"Room '{name1}' ({_coords(room1)}) overlaps with Room '{name2}' ({_coords(room2)})\n"
                    f"Recommendation: Adjust positions to eliminate overlap"
                )

def _coords(room: Room) -> str:
    return f"x={room.x_start}-{room.x_end}, y={room.y_start}-{room.y_end}"
```

---

## Testing Coverage Targets

- **Unit tests**: ≥85% coverage of all modules
  ```bash
  pytest tests/unit/ --cov=src --cov-report=term-missing
  ```

- **Integration tests**: ≥70% coverage of module boundaries
  ```bash
  pytest tests/integration/ --cov=src
  ```

- **Critical paths**: 100% coverage (FPDL parser, layout engine, error handling)

If coverage below target, PR review will be blocked.

---

## Code Review Checklist

When reviewing PRs, verify:

- [ ] **Principle I (Test-First)**: Tests written and approved before implementation? All tests passing?
- [ ] **Principle II (Modularity)**: Changes respect module boundaries? No cross-module coupling?
- [ ] **Principle III (Code Quality)**: Linting passes? Type hints present? Docstrings updated?
- [ ] **Principle IV (Performance)**: Benchmarks run? No >10% regression? Trade-offs documented?
- [ ] **Principle V (UX)**: Error messages actionable? API consistent? Accessibility tested (if UI)?
- [ ] **Principle VI (Observability)**: Critical paths logged with context? Metrics added if needed?

Approve only when all checks pass.

---

## Accessibility: Keyboard Navigation & Screen Readers

For web UI components:

1. **Keyboard Navigation**: All interactive elements must be reachable via Tab key
   ```html
   <button onclick="...">Create Floor Plan</button>  <!-- ✓ Tab-accessible -->
   <div onclick="...">Delete</div>  <!-- ✗ Not keyboard accessible -->
   ```

2. **Screen Reader Labels**: Use semantic HTML and ARIA
   ```html
   <input type="text" aria-label="Floor plan name" placeholder="e.g., Studio Apt">
   <!-- Tells screen readers: "This field is for floor plan name" -->
   ```

3. **Color Contrast**: Text MUST have ≥4.5:1 contrast ratio
   ```css
   /* ✓ WCAG AA compliant */
   background: #ffffff;  /* white */
   color: #000000;       /* black (21:1 ratio) */
   
   /* ✗ WCAG AA failure */
   background: #ffffff;
   color: #cccccc;       /* too light (3.2:1 ratio) */
   ```

Test with keyboard only (no mouse) and a screen reader (NVDA, JAWS, VoiceOver).

---

## Git Workflow & Branch Naming

### Branch Naming
```
feature/001-fpdl-parser       # Feature branch
fix/parser-overlap-detection  # Bug fix
docs/constitution             # Documentation
chore/update-dependencies     # Maintenance
```

### Commit Messages
```
feat(parser): Add FPDL validation for overlapping rooms

- Validate room positions before creating AST
- Emit actionable error with coordinates of conflict
- Add 15 unit tests; 100% coverage

Performance: <1ms validation for typical apartment (50 rooms)
Tests: All passing; coverage 100%

Refs: #45
```

### PR Description Template
```markdown
## Description
[Explain what feature/fix this implements]

## User Story
Closes: #[issue number]

## Testing
- [x] Unit tests written and passing (coverage ≥85%)
- [x] Integration tests covering module boundaries
- [x] Manual testing of [specific scenario]
- [x] Performance benchmarks run (no regression)

## Principles Checklist
- [x] Test-first: Tests approved before implementation
- [x] Modular: Respects module contracts
- [x] Code quality: Linting ✓, Type hints ✓, Docs ✓
- [x] Performance: <200ms p95; benchmarks pass
- [x] UX: Error messages actionable; accessibility tested
- [x] Observability: Logging added; traces available

## Performance Impact
No significant impact; <1ms added per operation
```

---

## Logging Best Practices

Use structured JSON logging:

```python
import logging
import json

# Configure structured logging
logger = logging.getLogger(__name__)
handler = logging.StreamHandler()
handler.setFormatter(logging.JSONFormatter())
logger.addHandler(handler)

# Log with context
def render_floor_plan(floor_plan_id: str, user_id: str):
    logger.info(json.dumps({
        "event": "render_start",
        "floor_plan_id": floor_plan_id,
        "user_id": user_id,
        "timestamp": datetime.utcnow().isoformat(),
        "operation_id": uuid.uuid4().hex[:16]
    }))
    
    try:
        result = renderer.render(floor_plan)
        logger.info(json.dumps({
            "event": "render_complete",
            "floor_plan_id": floor_plan_id,
            "duration_ms": elapsed_ms,
            "status": "success"
        }))
    except Exception as e:
        logger.error(json.dumps({
            "event": "render_failed",
            "floor_plan_id": floor_plan_id,
            "error": str(e),
            "stack_trace": traceback.format_exc()
        }))
```

Output (human-readable via jq):
```bash
$ tail logs.json | jq .event
"render_start"
"render_complete"
```

---

## Questions?

- **Constitution**: See `.specify/memory/constitution.md`
- **Specifications**: Browse `/specs/` for feature detail
- **Templates**: Check `.specify/templates/` for spec/plan/tasks format
- **Code examples**: Explore `src/` for implementation patterns
