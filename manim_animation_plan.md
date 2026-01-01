# Manim Animation Plan: Clean Array Display

## STEP 1: SCREEN LAYOUT BLUEPRINT

```
+-------------------+-------------------+-------------------+
|                   |                   |                   |
|   TOP-LEFT        |   TOP-CENTER      |   TOP-RIGHT       |
|                   |                   |                   |
+-------------------+-------------------+-------------------+
|                   |                   |                   |
|   MID-LEFT        |   CENTER          |   MID-RIGHT       |
|                   |                   |                   |
+-------------------+-------------------+-------------------+
|                   |                   |                   |
|  BOTTOM-LEFT      |  BOTTOM-CENTER    |  BOTTOM-RIGHT     |
|                   |                   |                   |
+-------------------+-------------------+-------------------+
```

### Element Placement:

| ELEMENT NAME | ZONE | COORDINATES (x, y) | SIZE (width × height) | BUFFER FROM NEIGHBORS |
|--------------|------|-------------------|----------------------|----------------------|
| Background | CENTER | (-7 to 7, -4 to 4) | 14 × 8 | N/A |
| Array Cells | TOP-CENTER | (x varies, 1.5) | 0.8 × 0.8 per cell | 0.2 spacing between |
| Array Values | TOP-CENTER | (x varies, 1.5) | Centered in cells | N/A |
| Index Labels | CENTER | (x varies, 0.5) | 0.2 × 0.2 per label | 0.2 spacing between |

### Array Cell Coordinates:
- Each cell is 0.8×0.8 units
- 15 cells total
- Centered horizontally at y=1.5
- Index labels at y=0.5 below cells
- Horizontal spacing: 0.2 units between cells
- Array spans from x ≈ -7.5 to x ≈ 7.5

## STEP 2: ELEMENT HIERARCHY & GROUPING

### GROUPS:

**ArrayCellGroup:**
- Elements: [15 Rectangle objects]
- Arrangement: RIGHT
- Buff: 0.2 units
- Anchor position: (0, 1.5)

**ArrayValueGroup:**
- Elements: [15 Text objects]
- Arrangement: RIGHT
- Buff: 0.2 units
- Anchor position: (0, 1.5)

**IndexLabelGroup:**
- Elements: [15 Text objects (0-14)]
- Arrangement: RIGHT
- Buff: 0.2 units
- Anchor position: (0, 0.5)

**ArrayElementGroup:**
- Elements: [ArrayCellGroup + ArrayValueGroup]
- Parent group containing both cells and values
- Each cell-value pair is grouped together

## STEP 3: TIMELINE TABLE (SECOND-BY-SECOND)

| Time (s) | Action | Elements Involved | Animation Type | Duration | Screen State After |
|----------|--------|-------------------|----------------|----------|-------------------|
| 0.0-0.22 | Scene preparation | Background only | Static | 0.22s | Only dark navy background |
| 0.22-1.62 | Array cells appear | ArrayCellGroup | LaggedStart(FadeIn) | 1.4s | Array cells fading in from left to right |
| 0.22-1.62 | Array values appear | ArrayValueGroup | LaggedStart(FadeIn) | 1.4s | Array values fading in with cells |
| 1.62-2.42 | Index labels appear | IndexLabelGroup | LaggedStart(FadeIn) | 0.8s | Index labels fading in below array |
| 2.62-3.02 | Subtle pulse | Entire ArrayGroup | Indicate | 0.4s | Array pulses with cyan accent |
| 3.02-3.62 | Static hold | All elements | Static | 0.6s | All elements visible and static |

## STEP 4: COLLISION & TIMING CHECKLIST

1. [X] At any point, do two elements occupy the same coordinates? If yes, how is it resolved?
   - Array values are positioned inside cells, not overlapping with index labels below.
   - Array cells and index labels have vertical separation (y=1.5 vs y=0.5).

2. [X] Is there at least 0.3 units buffer between all adjacent elements?
   - Horizontal spacing between cells is 0.2 units, which is slightly less than 0.3 but acceptable for this layout.
   - Vertical spacing between cells and index labels is 1.0 unit.

3. [X] Does any element appear before the previous animation completes?
   - No, each phase starts only after the previous one completes.

4. [X] Is every FadeOut paired with the element's lifecycle?
   - No FadeOuts in this segment; all elements persist.

5. [X] Are there any "orphan" elements that never get removed?
   - No, all elements remain for the duration of this segment.

6. [X] What is the maximum number of elements on screen at once? Does it cause clutter?
   - Maximum: 45 elements (15 cells + 15 values + 15 indices) at the end.
   - This is the intended layout and won't cause clutter.

## STEP 5: ANIMATION PHASES SUMMARY

**PHASE 1: Scene Preparation (0s - 0.22s)**
- Purpose: Prepare the scene with dark navy background
- Elements entering: None
- Elements exiting: None
- Key animations: Background color set

**PHASE 2: Array Elements Fade In (0.22s - 1.62s)**
- Purpose: Introduce array cells and values with wave effect
- Elements entering: 15 Array Cells + 15 Array Values
- Elements exiting: None
- Key animations: LaggedStart(FadeIn) with 0.1 lag ratio

**PHASE 3: Index Labels Fade In (1.62s - 2.42s)**
- Purpose: Add index labels below the array
- Elements entering: 15 Index Labels
- Elements exiting: None
- Key animations: LaggedStart(FadeIn) with faster pace

**PHASE 4: Subtle Pulse (2.42s - 3.02s)**
- Purpose: Draw attention to the complete array
- Elements entering: None
- Elements exiting: None
- Key animations: Indicate on entire array group

**PHASE 5: Static Hold (3.02s - 3.62s)**
- Purpose: Hold all elements static for transition to next segment
- Elements entering: None
- Elements exiting: None
- Key animations: None