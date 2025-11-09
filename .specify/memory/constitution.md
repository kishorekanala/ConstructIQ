<!-- 
=============================================================================
SYNC IMPACT REPORT
=============================================================================
Version: 1.0.0 → 1.1.0 (MINOR bump - expanded FPDL domain scope + new principle)
Ratification Date: 2025-11-09
Last Amendment Date: 2025-11-09

CHANGES:
✅ Updated project purpose: FPDL now covers wardrobes, furniture, landscaping 
   (gardens, plants, trees), and non-rectangular shapes
✅ Added Principle VII: Domain Comprehensiveness & Real-World Accuracy
   - Support multiple room shapes (rectangular, L-shaped, triangular, polygonal)
   - Include interior elements (wardrobes, furniture, fixtures)
   - Support landscaping features (gardens, plants, trees, outdoor elements)
   - Extensible schema for future construction elements
✅ Updated Performance & Scale section to account for complex geometries
✅ Expanded FPDL Language Principles with shape and element taxonomy
✅ Added extensibility guidance for future domain elements

TEMPLATES REQUIRING UPDATES:
✅ spec-template.md: Already includes general requirements (no changes needed)
✅ tasks-template.md: Already generic (no changes needed)
✅ plan-template.md: Already generic (no changes needed)

FOLLOW-UP TODOS:
- Define FPDL schema for polygon shapes, wardrobes, furniture, landscaping in Phase 1
- Create geometry validation tests for non-rectangular room shapes
- Establish performance benchmarks for complex landscaping (50+ trees/plants)
- Document construction element taxonomy in FPDL specification guide
=============================================================================
-->

# ConstructIQ Constitution

**Project**: Floor Plan Definition Language (FPDL) Web Application  
**Purpose**: Enable construction planners to specify comprehensive floor plans using FPDL, 
including room layouts (any shape), interior elements (wardrobes, furniture, fixtures), 
landscaping features (gardens, plants, trees), and generate floor plan images programmatically 
with full 2D geometry support

## Core Principles

### I. Test-First Development (NON-NEGOTIABLE)

Every feature MUST follow the Test-Driven Development (TDD) lifecycle:
- Tests are written **first**, reviewed and approved by stakeholders
- Tests fail initially (Red phase)
- Implementation follows to make tests pass (Green phase)
- Refactoring improves code structure without changing behavior (Refactor phase)

**Why**: Test-first ensures specifications are executable, requirements are unambiguous, and regressions are caught immediately. This is particularly critical for FPDL parsing and rendering where correctness directly impacts construction planning.

### II. Modular Architecture with Clear Contracts

The application MUST decompose into independently testable modules:
- **FPDL Parser Module**: Standalone parser; input = YAML/JSON FPDL spec, output = validated AST with geometry verification
- **Geometry Engine Module**: Shape validation and calculations; input = room/element geometry, output = validated coordinates + collision detection
- **Layout Engine Module**: Spatial relationships; input = parsed rooms/elements with geometry, output = relative positions and containment hierarchy
- **Renderer Module**: Visual generation; input = layout + styles, output = SVG/PNG with all elements (rooms, furniture, landscaping)
- **Web API Layer**: HTTP interface; input = user requests, output = JSON responses
- **Persistence Layer**: Abstractly defined storage; swappable implementations

Each module MUST expose clear, versioned contracts (input/output schemas). No module may access internals of another; all communication via contracts.

**Why**: Modular design enables parallel development, independent testing, simplified debugging, and future scaling. For FPDL covering rooms, furniture, and landscaping, clear module boundaries prevent cascading geometry errors.

### III. Code Quality & Maintainability Standards

All code MUST adhere to:
- **Static analysis**: Zero critical linter warnings; style guide enforced by automated tools (ESLint/Pylint)
- **Type safety**: Use type hints/declarations throughout; no untyped dynamic assignments in critical paths
- **Documentation**: Every public function/class MUST include purpose, parameters, return values, and exception scenarios
- **Simplicity**: Prefer explicit, readable code over clever optimizations; document non-obvious patterns
- **DRY principle**: Duplicate logic MUST be refactored into reusable utilities; justified exceptions documented

**Why**: High code quality reduces defects, onboarding time, and maintenance burden. For a DSL-based tool, clarity is essential for user trust.

### IV. Performance & Scale Requirements (NON-NEGOTIABLE)

The application MUST meet these performance gates:
- **FPDL Parsing**: <100ms for specifications up to 1000 rooms
- **Layout Rendering**: <200ms p95 latency for SVG generation
- **API Response Time**: <500ms p95 for all endpoints (inclusive of database queries)
- **Memory**: <200MB for typical floor plan operations
- **Concurrent Users**: Support at least 100 simultaneous connections
- **Rendering Quality**: Minimum 1200x800px output; scalable to 4K without artifacts

Benchmarks MUST be established in Phase 1 and validated in CI/CD. Any change that degrades performance >10% MUST justify the trade-off in PR comments.

**Why**: Construction planners expect responsive, reliable tools. Poor performance damages credibility and adoption. Clear gates prevent degradation over time.

### V. User Experience Consistency & Accessibility

All user-facing features MUST maintain:
- **Consistent Interaction Model**: FPDL syntax mirrors human mental models (e.g., room definitions use spatial intuition)
- **Error Messages**: Clear, actionable; hint toward resolution (e.g., "Room 'Bathroom' overlaps Room 'Kitchen' at x=5.5-7.4. Move or resize one.")
- **API Consistency**: All endpoints follow REST conventions; same error schema across all responses
- **Accessibility**: Web UI MUST support keyboard navigation, screen readers (WCAG 2.1 AA minimum); FPDL documentation in plain language
- **Validation Feedback**: Real-time linting of FPDL input; suggestions for common mistakes

**Why**: Construction professionals may not be programmers. UX consistency and accessibility reduce learning curves and errors, enabling adoption.

### VI. Observability & Debuggability

The system MUST emit structured, actionable telemetry:
- **Logging**: Structured JSON logs with context (operation ID, user ID, timestamp); DEBUG level for parser/renderer trace
- **Metrics**: Latency histograms, error rates, cache hit ratios; integrated with observability stack
- **Tracing**: Distributed traces for multi-step operations (parse → layout → render); enable pinpointing bottlenecks
- **Error Transparency**: Stack traces and intermediate states available in development; sanitized for production

**Why**: When floor plans fail to render or are malformed, construction planners need diagnostics. Observability enables rapid root-cause analysis and prevents repeated failures.

### VII. Domain Comprehensiveness & Real-World Accuracy (NON-NEGOTIABLE)

FPDL MUST support the full spectrum of construction planning elements:

**Room & Structure Elements**:
- Rooms of any shape: rectangular, L-shaped, T-shaped, polygonal, circular, triangular
- Different wall types: solid, glass, partial, curved
- Doors and windows: type (sliding, hinged, etc.), dimensions, accessibility
- Stairs, ramps, elevators, and level transitions

**Interior Elements** (wardrobes, furniture, fixtures):
- Built-in wardrobes and storage units with dimensions and door styles
- Movable furniture: beds, sofas, tables, chairs with approximate footprints
- Fixtures: bathrooms (toilets, sinks, tubs, showers), kitchens (appliances, counters)
- Appliances: specifications and placements
- Accessibility features: grab bars, wheelchair spaces, clearances

**Landscaping & Outdoor Elements**:
- Gardens and garden beds with dimensions and plantings
- Individual plants and trees: species, size, growth potential
- Outdoor furniture and structures: patios, pergolas, benches
- Water features: pools, fountains, retention ponds
- Hardscape: pathways, driveways, terracing

**Extensibility**:
- FPDL schema MUST include a mechanism for future elements (e.g., utilities, HVAC zones)
- Custom properties MUST be supported for non-standard construction elements
- Element taxonomy MUST be documented and versioned

**Why**: Construction planners think holistically about spaces—not just rooms, but how furniture fits, where wardrobes go, whether a garden suits the design. FPDL that omits these realities forces users to external tools and creates integration friction. Complete, real-world accuracy builds trust and enables adoption.



## Performance & Scale Requirements

### Parsing Performance Targets
- **FPDL Parsing**: <100ms for specifications up to 1000 rooms
- **Geometry Validation**: <50ms for complex polygon shapes (up to 100 vertices per shape)
- **Collision Detection**: <100ms for checking 500+ element overlaps

### Rendering Performance Targets
- SVG generation for complex floor plans (500+ elements): <300ms
- PNG rasterization (high-resolution): <500ms
- Landscaping with 50+ plants/trees: <400ms rendering time
- Incremental updates (when user modifies single element): <50ms

### Data Capacity
- Maximum floor plan size: 100,000 m² (supporting large estates and commercial properties)
- Maximum rooms per plan: 1,000
- Maximum wall segments per plan: 5,000
- Maximum interior elements (furniture, fixtures): 5,000
- Maximum landscaping elements (plants, trees, features): 5,000
- Maximum vertices per polygon shape: 100

### Scalability
- Horizontal scaling: Stateless API servers behind load balancer
- Caching: Parsed FPDL specs cached; parsed geometries cached; invalidate on spec change
- Database: Query indices on user_id, floor_plan_id, created_date, element_type
- Geometry acceleration: Spatial indexing (R-tree or quadtree) for collision detection

## Quality Assurance & Testing Standards

### Test Coverage Requirements
- **Unit Tests**: ≥85% coverage of all modules (logic paths, edge cases, error conditions)
- **Integration Tests**: ≥70% coverage; focus on module boundaries (parser→layout, layout→renderer)
- **End-to-End Tests**: Critical user journeys (create FPDL → render → export) MUST pass before release
- **Performance Tests**: Rendering and API response times MUST be validated in CI/CD

### Testing Pyramid
```
           E2E (5-10%)
        /\
       /  \
      / Integration (20-30%)
     /    \
    / Unit (60-75%)
   /      \
  /________\
```

### Test Organization
- `tests/unit/`: Individual module tests (parser, layout engine, renderer)
- `tests/integration/`: Module interaction tests
- `tests/e2e/`: User workflow tests (FPDL input → image output)
- `tests/performance/`: Latency benchmarks and load tests

## User Experience Consistency

### FPDL Language Principles
- **Intuitive Naming**: Properties use construction terminology: room, wardrobe, garden bed, plant species (not coords, vertices, shapes)
- **Clear Boundaries**: YAML structure reflects spatial hierarchy: property → zones → buildings → floor → rooms → wardrobes, elements → landscaping
- **Shape Flexibility**: Support multiple shape definitions: rectangle (default), polygon (vertices), circle (center + radius), predefined (L-shape, T-shape)
- **Element Taxonomy**: Organized categories (rooms, fixtures, furniture, landscaping) with standardized properties per category
- **Validation Early**: Parse-time errors for malformed FPDL; geometry validation (overlaps, invalid shapes) at parse time; runtime errors only for rendering/export
- **Helpful Hints**: Linter suggests fixes (e.g., "Room width 0.5m likely typo (min 1.5m)", "Plant 'Oak' requires 8m radius; conflicts with room 'Bedroom'", "Furniture 'Bed' extends outside room by 0.2m")

### Real-World Accuracy
- **Shape Support**: Rooms may be any polygon; examples: rectangular bedrooms, L-shaped kitchens, circular dining areas
- **Interior Elements**: Wardrobes, furniture, fixtures placed with precise coordinates/orientations; dimensions respected in collision checks
- **Landscaping Integration**: Plants/trees show as symbols with species info; gardens/beds show boundaries; outdoor furniture positioned accurately
- **Construction Constraints**: Door swing clearance, wheelchair accessibility, plant growth zones validated automatically

### Web UI Principles
- **Real-Time Feedback**: FPDL editor shows geometry errors/warnings as user types; visual preview updates incrementally
- **Visual Consistency**: All floor plans rendered with consistent color scheme, line styles, annotations, element symbols
- **Exportable Output**: PNG, SVG, and PDF formats with customizable resolution/scale; separate layers for rooms/furniture/landscaping
- **Interactive Editing**: Click elements to edit properties; drag to reposition; resize handles for shapes
- **Construction Vocabulary**: Labels use planner terminology ("Master Bedroom", "En-Suite", "Built-in Wardrobe", not "Room_001", "Element_X")

## Development Workflow

### Code Review Requirements
All PRs MUST be reviewed for:
1. **Principle Compliance**: Does it follow TDD, modularity, code quality, performance gates?
2. **Test Coverage**: Are new code paths covered? Do tests validate requirements?
3. **Documentation**: Are changes documented (code comments, CHANGELOG entry)?
4. **Performance Impact**: Run benchmarks; document if ≥10% change occurs
5. **Accessibility**: User-facing changes MUST be tested for keyboard/screen reader compatibility

### Release Process
1. All tests pass (unit, integration, E2E, performance)
2. No critical linter warnings
3. Performance benchmarks meet gates (or trade-off justified)
4. CHANGELOG updated with version, features, breaking changes
5. Tagged in git; deployed to staging for final validation
6. Approved for production release

### Compliance Checks
- **Pre-commit**: Linter, type checker, fast unit tests
- **Pre-push**: Full test suite + performance benchmarks
- **CI/CD**: Enforce all principle gates before merge
- **Code review**: Manual verification of principle compliance and test quality

## Governance

### Authority
This constitution supersedes all other practices and conventions in the ConstructIQ project. Any deviation MUST be explicitly approved and documented.

### Amendment Procedure
1. **Proposal**: Document rationale and specific changes (new principle, modified requirement, etc.)
2. **Discussion**: Team review; identify impact on existing code and processes
3. **Vote**: Unanimous approval required for breaking changes; majority for additions/clarifications
4. **Migration**: Create tasks to bring existing code into compliance within 2 sprints
5. **Documentation**: Update constitution with version bump (semantic versioning) and amendment date

### Versioning Policy
- **MAJOR**: Principle removed or fundamentally redefined (breaking change to development practices)
- **MINOR**: New principle added or requirement expanded materially (new compliance tasks)
- **PATCH**: Clarifications, wording, non-semantic refinements (no new compliance burden)

### Compliance Audit
- Monthly: Review PR compliance with principles (automated gates + manual sampling)
- Quarterly: Update performance benchmarks; identify drift from standards
- Annually: Full constitution review; propose amendments based on lessons learned

### Guidance
Development teams MUST reference `.specify/guidance/development.md` for runtime practices (branch naming, commit messages, task organization). The constitution defines *what* principles apply; guidance defines *how* to apply them.

---

**Version**: 1.1.0 | **Ratified**: 2025-11-09 | **Last Amended**: 2025-11-09
