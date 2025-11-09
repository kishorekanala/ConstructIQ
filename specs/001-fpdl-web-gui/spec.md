# Feature Specification: FPDL Web Application with Modern GUI# Feature Specification: FPDL Web Application with Modern GUI



**Feature Branch**: `001-fpdl-web-gui`  **Feature Branch**: `001-fpdl-web-gui`  

**Created**: 2025-11-09  **Created**: 2025-11-09  

**Status**: Draft  **Status**: Draft  

**Input**: Build comprehensive floor planning web app with FPDL language support and modern non-traditional GUI**Input**: Build comprehensive floor planning web app with FPDL language support and modern non-traditional GUI



## User Scenarios & Testing *(mandatory)*## User Scenarios & Testing *(mandatory)*



### User Story 1 - Construction Planner Creates Floor Plan (Priority: P1)<!--

  IMPORTANT: User stories should be PRIORITIZED as user journeys ordered by importance.

Construction planners are professionals who need to design detailed floor plans efficiently. They think in spatial terms and want to go from idea to visual representation quickly without wrestling with complex tools.  Each user story/journey must be INDEPENDENTLY TESTABLE - meaning if you implement just ONE of them,

  you should still have a viable MVP (Minimum Viable Product) that delivers value.

**Why this priority**: This is the core MVP flow—if planners can't create and visualize plans, the entire application fails. Every other feature depends on this working well.  

  Assign priorities (P1, P2, P3, etc.) to each story, where P1 is the most critical.

**Independent Test**: Can be fully tested by: (1) creating a new floor plan project, (2) defining rooms using FPDL syntax via the editor, (3) seeing the visual render update in real-time, and (4) exporting as PNG/SVG. This flow delivers complete value independently—a planner could use just this feature to design a simple floor plan.  Think of each story as a standalone slice of functionality that can be:

  - Developed independently

**Acceptance Scenarios**:  - Tested independently

  - Deployed independently

1. **Given** a construction planner opens the web application, **When** they click "New Floor Plan", **Then** they see a blank editor with FPDL syntax guidance and a live preview pane  - Demonstrated to users independently

-->

2. **Given** a planner is in the FPDL editor, **When** they write room definitions with dimensions (e.g., `rooms: bedroom: dimensions: width: 4.5 length: 3.2`), **Then** the preview pane updates in real-time showing the room as a shape with dimensions labeled

### User Story 1 - [Brief Title] (Priority: P1)

3. **Given** a planner has defined a room with rectangular dimensions, **When** they modify the dimensions, **Then** the preview updates within 100ms and shows the new size immediately (no page refresh required)

[Describe this user journey in plain language]

4. **Given** a planner defines an L-shaped room using polygon coordinates, **When** they save, **Then** the system validates the polygon is non-self-intersecting and renders it correctly

**Why this priority**: [Explain the value and why it has this priority level]

5. **Given** a planner has created multiple rooms, **When** they detect rooms overlap in the preview, **Then** the editor shows a red error underline and an actionable message: "Room 'Kitchen' overlaps Room 'Dining' from x=2.0-4.5m. Move or resize to eliminate overlap."

**Independent Test**: [Describe how this can be tested independently - e.g., "Can be fully tested by [specific action] and delivers [specific value]"]

---

**Acceptance Scenarios**:

### User Story 2 - Add Interior Elements (Wardrobes, Furniture, Fixtures) (Priority: P2)

1. **Given** [initial state], **When** [action], **Then** [expected outcome]

Construction planners need to plan not just room layouts but also where furniture and built-in elements fit. This is critical for spatial planning—a narrow bedroom can't fit a king bed; a kitchen needs appliance placement planned.2. **Given** [initial state], **When** [action], **Then** [expected outcome]



**Why this priority**: P2 because core room layout (US1) is MVP. Interior elements make the plan complete and usable for actual construction/furniture planning. Delivers high value once room layouts work.---



**Independent Test**: Can be fully tested by: (1) creating rooms from US1, (2) adding furniture (bed, sofa) and wardrobes to rooms, (3) seeing them render with correct footprints and checking for conflicts with room boundaries, (4) exporting the plan. This story is independently valuable—planners can now design interior layouts.### User Story 2 - [Brief Title] (Priority: P2)



**Acceptance Scenarios**:[Describe this user journey in plain language]



1. **Given** a room is defined, **When** the planner adds furniture via FPDL (e.g., `furniture: bed_1: type: bed dimensions: width: 1.4 length: 1.9 position: x: 0.5 y: 0.5`), **Then** the furniture appears in the preview with a distinct visual representation (symbol/outline)**Why this priority**: [Explain the value and why it has this priority level]



2. **Given** furniture is placed in a room, **When** the furniture extends outside the room boundary, **Then** the editor flags this with a warning: "Bed extends 0.3m outside room boundary. Reposition or resize room." and shows a visual overflow indicator**Independent Test**: [Describe how this can be tested independently]



3. **Given** a planner defines a wardrobe in FPDL, **When** they specify wardrobe dimensions and door style (hinged, sliding, etc.), **Then** the wardrobe renders with the correct door swing path and highlights if it would hit furniture**Acceptance Scenarios**:



4. **Given** fixtures like toilets, sinks, kitchen appliances are in FPDL, **When** they're placed in a room, **Then** they render with standard construction symbols (toilet bowl, sink outline, stove silhouette) that match construction drawing conventions1. **Given** [initial state], **When** [action], **Then** [expected outcome]



5. **Given** a bathroom design, **When** the planner queries accessibility zones (e.g., wheelchair turning radius), **Then** the system overlays a visual zone showing required clearance and highlights conflicts---



---### User Story 3 - [Brief Title] (Priority: P3)



### User Story 3 - Landscaping & Outdoor Design (Priority: P2)[Describe this user journey in plain language]



Construction planners may design entire properties, not just buildings. Landscaping affects property appeal, value, and usability. Planners need to visualize gardens, plants, and outdoor hardscape.**Why this priority**: [Explain the value and why it has this priority level]



**Why this priority**: P2 because landscaping is valuable for complete property design but less critical than building interiors. Enables full-property planning.**Independent Test**: [Describe how this can be tested independently]



**Independent Test**: Can be fully tested by: (1) creating a building footprint, (2) adding garden areas, plants, and trees to the outdoor space, (3) seeing them render with appropriate plant symbols and sizes, (4) checking for conflicts (tree shadows on buildings, plants overlapping), (5) exporting the full property plan. Valuable independently for landscape architects.**Acceptance Scenarios**:



**Acceptance Scenarios**:1. **Given** [initial state], **When** [action], **Then** [expected outcome]



1. **Given** a floor plan with building footprint defined, **When** the planner adds a garden bed area, **Then** the garden renders as a bounded region with a distinct fill color and planting area indicator---



2. **Given** a planner wants to add a plant via FPDL, **When** they specify plant type, species (e.g., "Oak tree"), and mature size, **Then** the system displays the tree with a size circle showing mature growth potential (8-10m for oak) and warns if it would shade critical areas[Add more user stories as needed, each with an assigned priority]



3. **Given** landscaping elements are placed, **When** a tree's growth radius would conflict with building structures or other plants, **Then** the system warns: "Oak (8m radius) overlaps building by 1.5m. Relocate plant or check clearance with architect."### Edge Cases



4. **Given** water features are defined (pool, fountain, retention pond), **When** they're placed on the plan, **Then** they render with appropriate symbols and show grading/drainage flow directions<!--

  ACTION REQUIRED: The content in this section represents placeholders.

5. **Given** outdoor hardscape is defined (pathway, patio, driveway), **When** the planner specifies materials and dimensions, **Then** the rendering shows pattern/texture representing the material (brick, concrete, etc.)  Fill them out with the right edge cases.

-->

---

- What happens when [boundary condition]?

### User Story 4 - Real-Time Collaboration & Version History (Priority: P3)- How does system handle [error scenario]?



Construction teams often work together. A team lead might share a floor plan with a landscape architect, who adds elements, and the planner merges comments. Version history lets teams revert mistakes and track design evolution.## Requirements *(mandatory)*



**Why this priority**: P3 because single-user editing (P1, P2) is MVP. Collaboration is valuable for team workflows but can be added after core editing works.<!--

  ACTION REQUIRED: The content in this section represents placeholders.

**Independent Test**: Can be fully tested by: (1) one user creating and sharing a plan, (2) another user opening the shared plan, (3) seeing real-time updates when either user edits, (4) viewing version history showing who changed what and when, (5) rolling back to a prior version. Independently valuable for team planning.  Fill them out with the right functional requirements.

-->

**Acceptance Scenarios**:

### Functional Requirements

1. **Given** a planner has created a floor plan, **When** they share it with colleagues (via link or email), **Then** collaborators see the plan open in real-time; edits from any user appear within 2 seconds on all connected clients

- **FR-001**: System MUST [specific capability, e.g., "allow users to create accounts"]

2. **Given** multiple users editing simultaneously, **When** they modify conflicting elements (e.g., both resize the same room), **Then** the system resolves the conflict by latest-write-wins and notifies both users of the conflict resolution- **FR-002**: System MUST [specific capability, e.g., "validate email addresses"]  

- **FR-003**: Users MUST be able to [key interaction, e.g., "reset their password"]

3. **Given** a plan has been edited several times, **When** the planner views version history, **Then** they see a timeline of all versions with author, timestamp, and summary of changes (e.g., "Added 3 rooms", "Resized kitchen", "Added landscaping")- **FR-004**: System MUST [data requirement, e.g., "persist user preferences"]

- **FR-005**: System MUST [behavior, e.g., "log all security events"]

4. **Given** a planner views an old version, **When** they click "Revert to this version", **Then** the plan reverts to that state and creates a new version entry in history showing the revert action

*Example of marking unclear requirements:*

5. **Given** a plan is shared for feedback, **When** collaborators add comments on specific elements (room, furniture, plants), **Then** comments are linked to those elements and visible on the rendered preview with annotation markers

- **FR-006**: System MUST authenticate users via [NEEDS CLARIFICATION: auth method not specified - email/password, SSO, OAuth?]

---- **FR-007**: System MUST retain user data for [NEEDS CLARIFICATION: retention period not specified]



### User Story 5 - Export & Sharing (Priority: P2)### Key Entities *(include if feature involves data)*



Planners need to share designs with stakeholders (architects, contractors, clients, inspectors). Export in multiple formats enables integration with other tools and allows stakeholders without ConstructIQ access to review plans.- **[Entity 1]**: [What it represents, key attributes without implementation]

- **[Entity 2]**: [What it represents, relationships to other entities]

**Why this priority**: P2 because export is essential for real-world workflows. Planners need to give clients PDFs and architects need SVGs for their tools.

## Performance & UX Consistency Requirements *(constitution-driven)*

**Independent Test**: Can be fully tested by: (1) creating a complete floor plan, (2) exporting as PNG, PDF, SVG, and FPDL format, (3) opening exported files in external tools (image viewer, PDF reader, vector editor), (4) verifying all elements (rooms, furniture, landscaping) are visible and positioned correctly. Independently valuable for sharing work.

<!--

**Acceptance Scenarios**:  ACTION REQUIRED: Verify alignment with ConstructIQ Constitution.

  All features MUST specify performance targets and accessibility requirements.

1. **Given** a complete floor plan, **When** the planner clicks "Export", **Then** they see options: PNG (raster), PDF (printable), SVG (vector, editable), FPDL (raw data for backup/sharing)-->



2. **Given** export is initiated, **When** the planner selects PNG with 300 DPI high resolution, **Then** the export completes within 5 seconds and produces a high-quality PNG suitable for printing (4K resolution)### Performance Targets



3. **Given** export to PDF is selected, **When** the planner adds metadata (title, author, date, scale), **Then** the PDF includes these fields, proper scaling annotations, and dimension labels on the drawing- **Response Time**: [e.g., "Parsing FPDL MUST complete in <100ms", "Rendering MUST complete in <200ms p95"]

- **Throughput**: [e.g., "System MUST handle 100 concurrent users", "Process 1000 room specifications per minute"]

4. **Given** export to SVG, **When** the planner opens the SVG in a vector editor (Inkscape, Adobe Illustrator), **Then** all elements (rooms, furniture, plants) are selectable individual objects with proper layers (rooms/furniture/landscaping layers)- **Memory**: [e.g., "Operation MUST use <50MB memory per user session"]

- **Cache Efficiency**: [e.g., "Parsed specifications MUST be cached; cache hit ratio ≥80% on repeat operations"]

5. **Given** a planner needs to share a plan with a colleague who doesn't have ConstructIQ, **When** they export as FPDL and send the file, **Then** the colleague can import it into ConstructIQ and it loads with all original elements intact and editable

### User Experience & Accessibility

---

- **Error Messages**: All error conditions MUST provide clear, actionable messages (e.g., "Room 'X' overlaps with Room 'Y' at coordinates [...]")

### Edge Cases- **Validation**: [e.g., "FPDL input MUST be validated in real-time as user types; linter hints MUST appear within 500ms"]

- **Accessibility**: [e.g., "Web UI MUST support keyboard navigation; all operations accessible via Tab+Enter", "WCAG 2.1 AA compliance required"]

- What happens when a planner defines a room with zero or negative dimensions? → System MUST reject with error: "Room dimensions must be positive (>0.5m minimum)"- **Documentation**: Plain-language examples and error resolution guides (not just API docs)

- How does the system handle a very large floor plan (100,000 m²)? → Rendering MUST stay <400ms using spatial indexing; pagination/zoom enabled

- What if a planner accidentally saves over a plan they didn't mean to? → Version history and undo/redo MUST prevent data loss; can revert to any prior version## Success Criteria *(mandatory)*

- Can a single FPDL spec mix rectangular and polygon-shaped rooms? → YES, rooms can be any shape; system MUST handle mixed shape types

- What if two users try to delete the same element simultaneously? → Latest action wins; conflicting delete operations show a notification to affected users<!--

  ACTION REQUIRED: Define measurable success criteria.

## Requirements *(mandatory)*  These must be technology-agnostic and measurable.

  Include: performance metrics, user satisfaction, error reduction, adoption targets.

### Functional Requirements-->



- **FR-001**: System MUST parse FPDL specifications in YAML/JSON format and validate syntax within 100ms for typical plans (≤1000 elements)### Measurable Outcomes

- **FR-002**: System MUST support room definitions with rectangular, polygonal, circular, and predefined shapes (L-shape, T-shape); validate polygon non-self-intersection

- **FR-003**: System MUST render floor plans as interactive SVG in the web browser with real-time updates as FPDL is edited (update latency <100ms)- **SC-001**: [Measurable metric, e.g., "Users can complete account creation in under 2 minutes"]

- **FR-004**: System MUST support interior elements (wardrobes, furniture, fixtures, appliances) with position, dimension, and orientation metadata- **SC-002**: [Performance metric per constitution, e.g., "System handles 100 concurrent users without degradation"]

- **FR-005**: System MUST perform collision detection for all elements and provide actionable error messages identifying overlaps with element names and conflicting coordinates- **SC-003**: [User satisfaction metric, e.g., "90% of users successfully complete primary task on first attempt"]

- **FR-006**: System MUST support landscaping elements (gardens, plants, trees, water features, hardscape) with species/type metadata and visual symbol rendering- **SC-004**: [Error reduction, e.g., "Reduce FPDL parsing errors by 50% through improved validation messages"]

- **FR-007**: System MUST validate construction constraints: door swing clearance, wheelchair accessibility zones, plant growth zones, and provide visual overlays and warnings- **SC-005**: [Adoption metric, e.g., "80% of test users consider feature essential for workflow"]

- **FR-008**: System MUST provide real-time syntax linting in the FPDL editor with suggestions for common mistakes (typos, unrealistic dimensions, naming conventions)
- **FR-009**: System MUST export floor plans in PNG (300 DPI minimum), PDF (with metadata and scale), SVG (layered, vector), and FPDL formats
- **FR-010**: System MUST maintain version history of all floor plan changes with author, timestamp, and change summary; enable rollback to any prior version
- **FR-011**: System MUST support real-time collaborative editing where multiple users can view and edit the same plan simultaneously with conflict resolution
- **FR-012**: System MUST provide undo/redo functionality maintaining full history through all editing operations
- **FR-013**: System MUST support saving, loading, and organizing floor plans in user projects with search and filtering by name, date, tags
- **FR-014**: System MUST provide an interactive help system with in-app tutorials, FPDL syntax guide, and example floor plans
- **FR-015**: Users MUST authenticate before accessing the application; session management MUST expire after 30 minutes of inactivity

### Key Entities *(include if feature involves data)*

- **FloorPlan**: Top-level project containing rooms, interior elements, landscaping, metadata (name, owner, created_date, modified_date, version)
- **Room**: Spatial region defined by shape (rectangular/polygon/circle); has dimensions, position, orientation, doors/windows, fixtures
- **InteriorElement**: Furniture, wardrobe, or fixture with type, dimensions, position, orientation, material properties
- **LandscapeElement**: Garden, plant, tree, water feature, hardscape with type, species (if applicable), dimensions, position, growth data
- **Wall**: Edge between rooms; has thickness, material (solid/glass/partial), accessibility features (ramp, handrail)
- **Door/Window**: Opening in wall/room with type (swing direction, sliding, fixed), dimensions, accessibility properties
- **User**: Application user with authentication credentials, projects collection, preferences (theme, units, default dimensions)
- **Project**: Collection of floor plans owned by a user; has metadata (name, description, date created/modified, tags)

## Performance & UX Consistency Requirements *(constitution-driven)*

### Performance Targets

- **FPDL Parsing**: <100ms for specifications up to 1000 rooms (Principle IV of constitution)
- **Geometry Validation**: <50ms for complex polygon shapes (up to 100 vertices per shape)
- **Collision Detection**: <100ms for checking 500+ element overlaps
- **Real-Time Preview**: <100ms latency between user keystroke in editor and preview update
- **Rendering Performance**: 
  - SVG rendering: <300ms for complex floor plans (500+ elements)
  - PNG export (300 DPI): <500ms
  - PDF export: <800ms (includes layout + metadata)
  - Landscaping with 50+ plants/trees: <400ms rendering
- **API Response Times**: <500ms p95 for all endpoints (inclusive of database queries)
- **UI Responsiveness**: All user interactions (click, drag, type) MUST respond within 200ms
- **Concurrent Users**: System MUST support at least 100 simultaneous connections

### User Experience & Accessibility

- **Error Messages**: All error conditions MUST provide clear, actionable messages (e.g., "Room 'Kitchen' overlaps Room 'Dining' at x=2.0-4.5m; move or resize to eliminate overlap")
- **Validation**: Real-time linting of FPDL input as user types; linter hints appear within 500ms; suggestions for common mistakes
- **Accessibility**: Web UI MUST support WCAG 2.1 AA compliance including keyboard navigation (Tab key reaches all interactive elements), screen reader support (semantic HTML, ARIA labels), and sufficient color contrast (4.5:1 minimum)
- **Modern GUI**: Non-traditional design required—no legacy forms/buttons; use modern interaction patterns (drag-to-resize, real-time preview, collaborative cursor indicators, gesture support on mobile)
- **Documentation**: FPDL syntax guide, video tutorials, in-app help system, example floor plans with explanations
- **Visual Feedback**: Real-time preview, live element highlighting, dimension displays, grid alignment guides, snap-to-grid for precise positioning
- **Construction Vocabulary**: Labels and prompts use construction terminology ("Master Bedroom", "Built-in Wardrobe", "Sliding Door", "In-ground Pool") not technical jargon

## Success Criteria *(mandatory)*

- **SC-001**: Construction planners can create a multi-room floor plan (5+ rooms) from blank canvas to exported PNG/PDF within 15 minutes using FPDL syntax (measured via user testing)
- **SC-002**: Real-time preview updates within 100ms of FPDL edit; users perceive instant visual feedback (no perceptible lag)
- **SC-003**: System detects room/furniture/landscaping overlaps and provides actionable error messages; 95% of constraint violations caught and reported correctly
- **SC-004**: Collision detection, export, and rendering operations complete within published performance targets ≥95% of the time
- **SC-005**: Application load time (initial page load to interactive editor ready) is <3 seconds on standard broadband (5 Mbps)
- **SC-006**: Users rate the modern GUI as "intuitive and visually appealing" (>4/5 stars on usability survey); <5% of users find the interface confusing
- **SC-007**: At least 80% of construction planner users successfully create, edit, and export a floor plan on first attempt without support
- **SC-008**: Version history, undo/redo, and collaborative editing work reliably with zero data loss across 100+ revisions
- **SC-009**: Exported PNG/PDF/SVG files are import-compatible with industry-standard tools (Adobe Illustrator, AutoCAD, SketchUp) with element fidelity >95%
- **SC-010**: System handles 100 concurrent users with <500ms p95 latency for all operations; no dropped updates in collaborative sessions

## Assumptions

1. **Units**: Floor plans default to meters (m); users can switch to feet (ft) or millimeters (mm) in preferences. Conversion handled automatically.
2. **Coordinate System**: Origin (0,0) is bottom-left corner; X increases right, Y increases up (standard Cartesian). Rotations specified in degrees clockwise from 0-360.
3. **Shapes**: Rooms are defined as closed polygons; coordinates define vertices in counter-clockwise order for consistent geometry calculations.
4. **Furniture Placement**: Furniture is treated as rigid rectangles (no complex concave shapes) for collision detection; orientation specified by rotation angle.
5. **Landscaping**: Plants/trees are treated as circles (footprint = mature spread radius); exact species-to-dimensions mapping can be enhanced in future versions.
6. **Authentication**: Standard session-based authentication (username/password); OAuth2 single-sign-on available but optional.
7. **Browsers**: Modern browsers (Chrome, Firefox, Safari, Edge) with WebGL support for smooth rendering; IE11 not supported.
8. **Storage**: Floor plans stored as JSON documents in database; immutable version snapshots created on save for audit/rollback.
9. **Collaboration**: Real-time sync via WebSocket; conflicts resolved by latest-write-wins with user notification.
10. **Data Retention**: Free tier: plans deleted after 12 months of inactivity; Paid tier: indefinite retention. Deletion emails sent 30 days before removal.
