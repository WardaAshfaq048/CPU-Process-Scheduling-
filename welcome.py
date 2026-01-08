import tkinter as tk


class AnimatedButton(tk.Canvas):
    """Custom animated button with ripple effect"""

    def __init__(self, parent, text, command, **kwargs):
        super().__init__(parent, **kwargs)
        self.command = command
        self.text = text
        self.bg_color = "#ef476f"
        self.hover_color = "#d62828"
        self.ripple_color = "#ffffff"
        self.current_color = self.bg_color
        self.ripples = []
        self.bind("<Enter>", self.on_enter)
        self.bind("<Leave>", self.on_leave)
        self.bind("<Button-1>", self.on_click)
        self.bind("<ButtonRelease-1>", self.on_release)

        # Configure canvas
        self.config(width=200, height=50, highlightthickness=0)
        self.draw_button()

    def draw_button(self):
        self.delete("all")
        width = 200
        height = 50

        # Draw button background with rounded corners
        self.create_round_rect(2, 2, width - 2, height - 2, radius=20,
                               fill=self.current_color, outline="")

        # Draw button text
        self.create_text(width // 2, height // 2, text=self.text,
                         font=("Helvetica", 16, "bold"), fill="white")

        # Draw ripples
        for ripple in self.ripples:
            x, y, r, alpha = ripple
            if alpha > 0:
                # Use solid white for ripples instead of alpha
                self.create_oval(x - r, y - r, x + r, y + r, fill="white", outline="")

    def create_round_rect(self, x1, y1, x2, y2, radius=25, **kwargs):
        """Create rectangle with rounded corners"""
        points = [x1 + radius, y1,
                  x2 - radius, y1,
                  x2, y1,
                  x2, y1 + radius,
                  x2, y2 - radius,
                  x2, y2,
                  x2 - radius, y2,
                  x1 + radius, y2,
                  x1, y2,
                  x1, y2 - radius,
                  x1, y1 + radius,
                  x1, y1]
        return self.create_polygon(points, smooth=True, **kwargs)

    def on_enter(self, event):
        self.current_color = self.hover_color
        self.draw_button()

    def on_leave(self, event):
        self.current_color = self.bg_color
        self.draw_button()

    def on_click(self, event):
        # Create ripple effect
        self.ripples.append([event.x, event.y, 5, 100])
        self.animate_ripples()
        self.command()

    def on_release(self, event):
        pass

    def animate_ripples(self):
        for i, ripple in enumerate(self.ripples):
            ripple[2] += 4  # Increase radius
            ripple[3] -= 8  # Decrease alpha
            if ripple[3] <= 0:
                self.ripples.pop(i)

        self.draw_button()
        if self.ripples:
            self.after(30, self.animate_ripples)


class WelcomePage:
    def __init__(self, root):
        self.cpu_scheduler_gui = None
        self.root = root
        self.root.title("Process Scheduling - Welcome")

        # Get screen dimensions
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()

        # Set window to full screen or maximum size
        self.root.geometry(f"{screen_width}x{screen_height}")

        # Make window resizable for full screen
        self.root.resizable(True, True)

        # Optional: Make it truly fullscreen (removes window borders)
        # Uncomment the line below if you want true fullscreen
        # self.root.attributes('-fullscreen', True)

        # Add keyboard shortcut to exit fullscreen (Esc key)
        self.root.bind('<Escape>', lambda e: self.root.attributes('-fullscreen', False))

        # Set background color
        self.root.configure(bg="#2e1a47")

        # Create main canvas for animations
        self.canvas = tk.Canvas(self.root, bg="#2e1a47", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)

        # Bind to resize event to update canvas and elements
        self.canvas.bind("<Configure>", self.on_resize)

        # Initialize variables for dynamic sizing
        self.card_width = 700
        self.card_height = 350
        self.font_size = 36
        self.creators_font_size = 16

        # Create the UI elements
        self.create_ui()

    def on_resize(self, event):
        """Handle window resize to adjust elements dynamically"""
        self.update_ui_sizes(event.width, event.height)

    def update_ui_sizes(self, width, height):
        """Update UI elements based on window size"""
        # Clear canvas
        self.canvas.delete("all")

        # Calculate proportional sizes
        self.card_width = min(700, width * 0.8)  # 80% of width or max 700
        self.card_height = min(350, height * 0.7)  # 70% of height or max 350

        # Calculate font sizes based on window height
        self.font_size = max(24, int(height * 0.05))  # Minimum 24, proportional to height
        self.creators_font_size = max(12, int(height * 0.03))  # Minimum 12, proportional to height

        # Recreate gradient
        self.create_simple_gradient(width, height)

        # Recreate card
        self.create_card(width, height)

        # Recreate decorations
        self.add_decorations(width, height)

        # Update button position
        self.start_button.place(relx=0.5, rely=0.85, anchor="center")

    def create_ui(self):
        """Create all UI elements"""
        # Get initial dimensions
        width = self.root.winfo_width()
        height = self.root.winfo_height()

        # Create gradient
        self.create_simple_gradient(width, height)

        # Create card
        self.create_card(width, height)

        # Create button
        self.start_button = AnimatedButton(
            self.canvas,
            text="Start Simulation",
            command=self.open_main_page
        )
        self.start_button.place(relx=0.5, rely=0.85, anchor="center")

        # Add decorations
        self.add_decorations(width, height)

    def create_simple_gradient(self, width, height):
        """Create a simple gradient effect"""
        colors = ["#1a0f2e", "#2e1a47", "#3a2a5a", "#4a2d7f"]
        step = height // len(colors)

        for i, color in enumerate(colors):
            y1 = i * step
            y2 = (i + 1) * step if i < len(colors) - 1 else height
            self.canvas.create_rectangle(0, y1, width, y2, fill=color, outline="")

    def create_card(self, width, height):
        """Create the main card with title and creators info"""
        # Calculate card position (centered)
        card_x = (width - self.card_width) / 2
        card_y = (height - self.card_height) / 2

        # Create card shadow
        shadow_offset = 5
        self.canvas.create_rectangle(
            card_x + shadow_offset, card_y + shadow_offset,
            card_x + self.card_width + shadow_offset, card_y + self.card_height + shadow_offset,
            fill="#3a2a5a", outline=""
        )

        # Create card frame if it doesn't exist
        if not hasattr(self, 'card'):
            self.card = tk.Frame(self.canvas, bg="#5a3e7d", bd=0, highlightthickness=0)

        # Update card size and position
        self.card.place(x=card_x, y=card_y, width=self.card_width, height=self.card_height)

        # Clear existing widgets in card
        for widget in self.card.winfo_children():
            widget.destroy()

        # Project Title with animation
        self.title_label = tk.Label(
            self.card,
            text="Process Scheduling",
            font=("Helvetica", self.font_size, "bold"),
            fg="#f5f3f7",
            bg="#5a3e7d"
        )
        self.title_label.pack(pady=(30, 20))

        # Animate title
        self.title_colors = ["#f5f3f7", "#ffd166", "#06d6a0", "#ef476f", "#118ab2"]
        self.current_color_index = 0
        self.animate_title()

        # Creators Info with typing animation
        self.creators_text = "Created by:\nAliha Minahil - FA22-BSE-004\nMaira - FA22-BSE-018\nWarda Ashfaq - FA22-BSE-048\nZeemal  - FA22-BSE-051"
        self.creators_label = tk.Label(
            self.card,
            text="",
            font=("Helvetica", self.creators_font_size),
            fg="#f0e6fa",
            bg="#5a3e7d",
            justify="center"
        )
        self.creators_label.pack(pady=(0, 30))

        # Start typing animation
        self.type_animation(self.creators_text, self.creators_label)

    def animate_title(self):
        """Add animation to the title text"""
        self.title_label.config(fg=self.title_colors[self.current_color_index])
        self.current_color_index = (self.current_color_index + 1) % len(self.title_colors)
        self.root.after(2000, self.animate_title)

    def type_animation(self, text, label, index=0):
        """Typing animation for text"""
        if index <= len(text):
            current_text = text[:index]
            label.config(text=current_text)
            self.root.after(50, lambda: self.type_animation(text, label, index + 1))

    def add_decorations(self, width, height):
        """Add decorative elements to the UI"""
        # Add some decorative circles
        colors = ["#ef476f", "#06d6a0", "#118ab2", "#ffd166"]
        for i in range(4):
            x = width * 0.1 + i * (width * 0.2)  # Distribute evenly across width
            y = height * 0.2  # 20% from top
            size = 20 + i * 5
            color = colors[i]

            # Main circle
            self.canvas.create_oval(
                x - size, y - size,
                x + size, y + size,
                fill=color, outline=""
            )

        # Add decorative lines at the bottom
        for i in range(10):
            x1 = width * 0.05 + i * (width * 0.09)  # Distribute across width
            y1 = height * 0.9  # Near bottom
            x2 = x1 + (width * 0.05)
            y2 = height * 0.96  # Slightly lower

            color = "#5a3e7d" if i % 2 == 0 else "#6a4e8d"
            self.canvas.create_line(x1, y1, x2, y2, fill=color, width=3)

    def open_main_page(self):
        """Open the main simulation page"""
        # Change button text to show loading
        self.start_button.text = "Loading..."
        self.start_button.draw_button()

        # Simulate loading
        self.root.after(1000, lambda: setattr(self.start_button, 'text', "Starting..."))
        self.root.after(1000, lambda: self.start_button.draw_button())
        self.root.after(1500, lambda: self.show_transition_animation())

    def show_transition_animation(self):
        """Show a transition animation before going to the main page"""
        # Create a transition overlay
        overlay = tk.Canvas(self.root, bg="#2e1a47", highlightthickness=0)
        overlay.place(x=0, y=0, relwidth=1, relheight=1)

        # Get overlay dimensions
        overlay_width = overlay.winfo_width()
        overlay_height = overlay.winfo_height()
        center_x = overlay_width // 2
        center_y = overlay_height // 2

        # Animate circles expanding
        circles = []

        def create_circle(radius, color):
            return overlay.create_oval(
                center_x - radius, center_y - radius,
                center_x + radius, center_y + radius,
                fill=color, outline=""
            )

        colors = ["#ef476f", "#06d6a0", "#118ab2", "#ffd166", "#5a3e7d"]

        for i, color in enumerate(colors):
            circles.append(create_circle(0, color))

        # Animate circles expanding
        def expand_circles(step=0):
            for i, circle in enumerate(circles):
                radius = step * (30 + i * 10)
                overlay.coords(circle,
                               center_x - radius, center_y - radius,
                               center_x + radius, center_y + radius
                               )

            if step < 15:
                self.root.after(50, lambda: expand_circles(step + 1))
            else:
                # After animation, transition to main page
                self.root.after(500, lambda: self.transition_to_main_page(overlay))

        expand_circles()

    def transition_to_main_page(self, overlay):
        """Transition to the main page"""
        overlay.destroy()

        # Clear current widgets
        for widget in self.canvas.winfo_children():
            widget.destroy()

        self.canvas.destroy()

        # Create main page
        from cpu_scheduler_gui import MainPage
        self.cpu_scheduler_gui = MainPage(self.root, self)


# For direct testing
if __name__ == "__main__":
    root = tk.Tk()
    app = WelcomePage(root)
    root.mainloop()