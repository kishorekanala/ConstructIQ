# ConstructIQ Constitution Amendment Summary
## Version 1.0.0 → 1.1.0

**Amendment Date**: November 9, 2025  
**Type**: MINOR (Expanded domain scope + new principle)  
**Ratification Status**: ✅ Complete

---

## Amendment Rationale

The original v1.0.0 constitution focused on rectangular rooms and walls. Real-world construction planning requires support for:
- **Non-rectangular structures**: L-shaped kitchens, circular dining areas, triangular attics
- **Interior design elements**: Wardrobes, furniture placement, appliances, bathroom/kitchen fixtures
- **Outdoor planning**: Gardens, landscaping, trees, plants, hardscape features
- **Construction-planner workflow**: Holistic design that integrates rooms, furniture, and landscaping

This amendment brings FPDL into alignment with real construction planning practices.

---

## Changes Made

### 1. Project Purpose (Updated)
**Before:**  
"Enable construction planners to specify floor plans using FPDL and generate floor plan images programmatically"

**After:**  
"Enable construction planners to specify comprehensive floor plans using FPDL, including room layouts (any shape), interior elements (wardrobes, furniture, fixtures), landscaping features (gardens, plants, trees), and generate floor plan images programmatically with full 2D geometry support"

**Impact**: Sets expectation that FPDL is comprehensive, not just room-layout focused.

---

### 2. New Principle VII: Domain Comprehensiveness & Real-World Accuracy (ADDED)

**Principle VII - Key Requirements:**

**Room & Structure Elements:**
- Rooms of any shape: rectangular, L-shaped, T-shaped, polygonal, circular, triangular
- Wall types: solid, glass, partial, curved
- Doors, windows, stairs, ramps, elevators with accessibility specifications

**Interior Elements:**
- Built-in wardrobes and storage with dimensions and styles
- Movable furniture with footprints (beds, sofas, tables, chairs)
- Fixtures: bathrooms (toilets, sinks, tubs), kitchens (appliances, counters)
- Accessibility features: grab bars, wheelchair spaces

**Landscaping & Outdoor:**
- Gardens and beds with plantings
- Individual plants/trees with species, size, growth potential
- Outdoor furniture, structures (patios, pergolas), water features (pools, fountains)
- Hardscape: pathways, driveways, terracing

**Extensibility:**
- Custom properties for non-standard elements
- Documented, versioned element taxonomy
- Mechanism for future elements (utilities, HVAC zones)

**Status**: NON-NEGOTIABLE principle (like Principles I, IV)

**Impact**: 
- FPDL schema must support polygons, curved shapes, multiple element types
- Parser must validate shapes geometrically (no overlaps, valid polygons)
- Renderer must support symbol libraries (furniture, plants, fixtures)
- Tests must cover diverse shape types and element categories

---

### 3. Modular Architecture (Updated)

**Added Module:**
- **Geometry Engine Module**: New; handles shape validation, polygon calculations, collision detection

**Updated Module Descriptions:**
- **Parser**: Now includes "geometry verification" output
- **Layout Engine**: Now includes "containment hierarchy" for nested elements (furniture in rooms, plants in gardens)
- **Renderer**: Now explicitly supports "all elements (rooms, furniture, landscaping)"

**Impact**: 
- 2 new modules (Geometry Engine, extended Renderer)
- New contracts for geometry validation
- Collision detection tests required

---

### 4. Performance & Scale Section (EXPANDED)

**New Parsing Targets:**
- Geometry Validation: <50ms for complex polygon shapes (up to 100 vertices per shape)
- Collision Detection: <100ms for checking 500+ element overlaps

**Expanded Rendering Targets:**
- Added: "Landscaping with 50+ plants/trees: <400ms rendering time"

**Expanded Data Capacity:**
- Maximum floor plan size: 10,000 m² → **100,000 m²** (large estates)
- Added: Maximum interior elements (furniture, fixtures): 5,000
- Added: Maximum landscaping elements (plants, trees): 5,000
- Added: Maximum vertices per polygon shape: 100

**New Scaling Feature:**
- Geometry acceleration: Spatial indexing (R-tree or quadtree) for collision detection

**Impact**: 
- Performance tests must cover polygon validation, collision detection
- Database schema must support element type indexing
- Rendering must use spatial acceleration for 5000+ element scenes

---

### 5. FPDL Language Principles (EXPANDED)

**Before:** 4 principles (naming, boundaries, validation, hints)

**After:** 6 principles + new subsection "Real-World Accuracy"

**New Principles:**
- **Shape Flexibility**: Support multiple shape definitions (rectangle, polygon, circle, predefined L/T shapes)
- **Element Taxonomy**: Organized categories (rooms, fixtures, furniture, landscaping) with standard properties
- **Real-World Accuracy**: Constraints like door swing clearance, wheelchair accessibility, plant growth zones

**New Hints Example:**
- Before: "Room width 0.5m likely typo"
- After: Also includes "Plant 'Oak' requires 8m radius; conflicts with room 'Bedroom'" and "Furniture 'Bed' extends outside room by 0.2m"

**Impact**: 
- FPDL schema must define shape types, element categories, and constraint rules
- Linter must validate geometric and construction-specific constraints
- Documentation must include plant/furniture libraries and dimension standards

---

### 6. Web UI Principles (ENHANCED)

**Added:**
- Interactive editing: Click elements, drag, resize handles
- Construction vocabulary: Labels use planner terminology ("Master Bedroom", "Built-in Wardrobe")
- Separate layer export for rooms/furniture/landscaping

**Impact**: 
- UI mockups must show element layers and interactive editing
- Accessibility testing must cover interactive geometry editing
- Export tests must validate layer separation

---

### 7. Data Capacity & Complexity

**New Maximum Limits Added:**
- 100,000 m² floor plan size (was 10,000 m²)
- 5,000 interior elements (furniture, fixtures)
- 5,000 landscaping elements (plants, trees, features)
- 100 vertices per polygon shape

**Impact**: 
- Performance tests must validate at scale limits
- Database must support efficient spatial queries
- Geometry engine must optimize for large element counts

---

## Version Bump Justification

**From v1.0.0 to v1.1.0: MINOR**

- ✅ **No breaking changes** to existing principles I-VI
- ✅ **New principle added** (Principle VII) = MINOR bump
- ✅ **Scope expanded materially** (shape types, element categories) = MINOR bump
- ✅ **No principle redefinition** = Not MAJOR
- ✅ **Non-semantic enhancements** to performance/UX = MINOR

Semantic versioning rule: MINOR version when new functionality added in backward-compatible manner.

---

## Implementation Roadmap

### Phase 1: Schema & Geometry (1-2 sprints)
- [ ] Define FPDL schema for polygons, shapes, element categories
- [ ] Implement Geometry Engine module (shape validation, collision detection)
- [ ] Create geometry validation tests (≥85% coverage)

### Phase 2: Interior Elements (1-2 sprints)
- [ ] Define furniture, wardrobe, fixture element types
- [ ] Implement interior element parsing and rendering
- [ ] Create furniture/fixture symbol library (SVG templates)

### Phase 3: Landscaping (1-2 sprints)
- [ ] Define plant, tree, garden, hardscape element types
- [ ] Implement landscaping element parsing and rendering
- [ ] Create plant/tree species database with growth dimensions

### Phase 4: Advanced Geometry (1 sprint)
- [ ] Implement spatial indexing (R-tree/quadtree) for collision detection
- [ ] Optimize renderer for 5000+ elements
- [ ] Performance benchmarking against new capacity limits

### Phase 5: UX & Construction Constraints (1-2 sprints)
- [ ] Interactive editing interface (click, drag, resize)
- [ ] Construction constraint validation (door clearance, accessibility, plant zones)
- [ ] Layer-based export (rooms, furniture, landscaping)

---

## Testing Requirements Added

### New Test Categories (per Principle VII)

**Geometry Tests:**
- Polygon shape validation (non-convex, concave, self-intersecting)
- Collision detection between elements
- Accessibility zone validation (door swing, wheelchair spaces)

**Element Type Tests:**
- Furniture placement and footprint validation
- Wardrobe dimension constraints
- Plant growth zone conflicts

**Integration Tests:**
- Elements placed correctly relative to rooms
- Furniture within room boundaries
- Landscaping outside building footprint

**Performance Tests:**
- Polygon validation <50ms
- Collision detection <100ms for 500 elements
- Rendering <400ms for 50+ plants

---

## Compliance Checklist for Features

Going forward, all features MUST align with Principle VII:

- [ ] **Shape Support**: Does feature handle non-rectangular geometries?
- [ ] **Element Taxonomy**: Are new elements categorized consistently (rooms/fixtures/furniture/landscaping)?
- [ ] **Constraint Validation**: Are construction constraints checked (overlaps, clearances, zones)?
- [ ] **Extensibility**: Can custom properties be added for future element types?
- [ ] **Real-World Accuracy**: Does feature match construction planner mental models?

---

## Suggested Commit Message

```
docs(constitution): amend to v1.1.0 - expanded FPDL domain (shapes, furniture, landscaping)

- Add Principle VII: Domain Comprehensiveness & Real-World Accuracy
  * Support rooms of any shape (polygonal, circular, L-shaped, etc.)
  * Include interior elements (wardrobes, furniture, fixtures)
  * Support landscaping (gardens, plants, trees, hardscape)
  * Extensible schema for future elements
  
- Add Geometry Engine module to architecture
- Expand performance targets:
  * Geometry validation <50ms, collision detection <100ms
  * Landscaping rendering (50+ plants): <400ms
  
- Expand data capacity:
  * Floor plan size: 10,000m² → 100,000m²
  * Interior elements: 5,000, Landscaping: 5,000
  * Polygon vertices: up to 100
  
- Enhance FPDL language principles with element taxonomy
- Add construction constraint validation (clearances, accessibility, growth zones)
- Add real-world accuracy linter hints

Version: 1.0.0 → 1.1.0 (MINOR: new principle + scope expansion)
```

---

## Transition Plan

**For Existing Code:**
- Current room-only implementation remains valid
- No retroactive changes required (backward compatible)
- New shape/element support optional in Phase 1

**For New Features:**
- MUST follow Principle VII requirements
- MUST include shape/element support per spec
- MUST validate construction constraints

**Timeline:**
- Weeks 1-4: Implement Phase 1-2 (geometry + interior elements)
- Weeks 5-6: Implement Phase 3-5 (landscaping + UX + constraints)
- Week 7+: Feature backlog aligned with Principle VII

---

## Questions & Support

- **Constitution Reference**: `.specify/memory/constitution.md` (v1.1.0)
- **Development Guidance**: `.specify/guidance/development.md`
- **Schema Specification**: To be created in Phase 1 planning docs

---

**Amendment Status**: ✅ Complete and Ready for Team Adoption  
**Next Review**: 2026-02-09 (quarterly audit)
