from manim import *

class CleanArrayDisplay(Scene):
    def construct(self):
        # Define colors
        BACKGROUND_COLOR = "#1a1a2e"
        ARRAY_CELL_FILL = "#3498db"
        ARRAY_CELL_STROKE = "#ffffff"
        ARRAY_VALUE_COLOR = "#ffffff"
        INDEX_LABEL_COLOR = "#b0b0b0"
        PULSE_COLOR = "#00d4ff"
        
        # Set background color
        self.camera.background_color = BACKGROUND_COLOR
        
        # Define position constants
        ARRAY_Y_POS = 1.5
        INDEX_Y_POS = 0.5
        CELL_WIDTH = 0.8
        CELL_HEIGHT = 0.8
        CELL_SPACING = 0.2
        
        # Array values and indices
        array_values = [2, 5, 8, 11, 14, 17, 20, 23, 26, 29, 32, 35, 38, 41, 44]
        array_indices = list(range(15))
        
        # Create array cells and values
        array_cells = VGroup()
        array_values_group = VGroup()
        array_elements = VGroup()  # Group of cell-value pairs
        
        for i, value in enumerate(array_values):
            # Create cell
            cell = Rectangle(
                width=CELL_WIDTH,
                height=CELL_HEIGHT,
                fill_color=ARRAY_CELL_FILL,
                fill_opacity=0.7,
                stroke_color=ARRAY_CELL_STROKE,
                stroke_width=2
            )
            
            # Position the cell
            if i == 0:
                cell.move_to(LEFT * 7 + ARRAY_Y_POS * UP)  # Start from left
            else:
                cell.next_to(array_cells[-1], RIGHT, buff=CELL_SPACING)
            
            array_cells.add(cell)
            
            # Create value text
            value_text = Text(str(value), font="CMU Serif", weight="NORMAL", color=ARRAY_VALUE_COLOR)
            value_text.scale(0.4)  # Make text smaller to fit in cell
            value_text.move_to(cell.get_center())
            array_values_group.add(value_text)
            
            # Group cell with its value
            cell_value_group = VGroup(cell, value_text)
            array_elements.add(cell_value_group)
        
        # Center the entire array
        array_elements.move_to(ORIGIN)
        array_elements.shift(ARRAY_Y_POS * UP)
        
        # Update positions after centering
        array_cells = VGroup(*[element[0] for element in array_elements])
        array_values_group = VGroup(*[element[1] for element in array_elements])
        
        # Create index labels
        index_labels = VGroup()
        for i, idx in enumerate(array_indices):
            index_text = Text(str(idx), font="CMU Serif", slant="ITALIC", color=INDEX_LABEL_COLOR)
            index_text.scale(0.3)  # Make index text smaller
            # Position directly below the corresponding cell
            index_text.next_to(array_cells[i], DOWN, buff=0.3)
            index_labels.add(index_text)
        
        # PHASE 1: Scene preparation (0.0s - 0.22s)
        # Only the background is visible
        self.wait(0.22)
        
        # PHASE 2: Array elements fade in (0.22s - 1.62s) = 1.4s
        # Array cells and values appear with LaggedStart
        self.play(
            LaggedStart(
                *[FadeIn(element, run_time=0.3) for element in array_elements],
                lag_ratio=0.1
            ),
            run_time=1.4
        )
        
        # PHASE 3: Index labels fade in (1.62s - 2.42s) = 0.8s
        self.play(
            LaggedStart(
                *[FadeIn(label, run_time=0.2) for label in index_labels],
                lag_ratio=0.08
            ),
            run_time=0.8
        )
        
        # Create a group containing all array elements for the pulse effect
        complete_array = VGroup(array_elements, index_labels)
        
        # PHASE 4: Subtle pulse at 2.42s - 3.02s = 0.4s (occurs at ~2.62s)
        # Wait until 2.62s from the start of this phase (which is 2.42s from start of scene)
        # Since we're currently at 2.42s, wait 0.2s to reach 2.62s
        self.wait(0.2)
        self.play(
            Indicate(complete_array, color=PULSE_COLOR, scale_factor=1.1, run_time=0.4)
        )
        
        # PHASE 5: Static hold (3.02s - 3.62s) = 0.6s
        self.wait(0.6)

if __name__ == "__main__":
    scene = CleanArrayDisplay()
    scene.render()