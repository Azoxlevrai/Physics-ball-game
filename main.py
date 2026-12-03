import pygame
import math
import os
import random
import pretty_midi
import pygame.midi

# Directory containing this script, so asset paths work from any working directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# ==== INITIAL CONFIGURABLE VARIABLES ====

# --- Window Settings ---
WIDTH, HEIGHT = 720, 1280  # 9:16

# --- Ball Settings ---
ball_radius = 8
gravity = 0.3
bounce_speed_multiplier = 1.03
max_speed = 15
spawn_ball_when_exit = True
amount_of_new_ball = 2
ball_collision = False

# --- Color Settings ---
random_color_balls = True
use_color_list = True
color_list = {
    "Red": (255, 0, 0),
    "Blue": (0, 0, 255),
    "Green": (0, 255, 0)
}
balls_per_color = {name: 0 for name in color_list}
spawn_ball_base_on_parent_color = True
initial_ball_based_on_color_list = True
gradiant_on = False
gradiant_intensity = 0.4

# --- Circle Gradient Settings ---
circle_gradient_on = True  # New variable to control circle gradient
circle_gradient_intensity = 1  # New variable to control the intensity of the circle gradient

# --- Circle Outline Settings ---
circle_outline_on = False  # New variable to control circle outline

# --- Circle Color Settings ---
circle_color = (200, 200, 200)  # Default circle color (light gray)  R G B

# --- Initial Ball Count ---
initial_ball_ammount = 1

# --- Ball Display Settings ---
show_ball_amount = False
ball_count_text_pos = (340, 300)
ball_count_font_name = "Gothique style"
ball_outline_on = False  # New variable to control ball outline

show_balls_color_list_amount = True
color_list_count_text_pos = (340, 300)
color_list_font_name = "Gothique style"

# --- Escaped Ball Display Settings ---
show_ball_escaped_amount = False
ball_escaped_text_pos = (150, 70)
ball_escaped_amount_font_name = "Gothique style"

# --- Circle Behavior Settings ---
initial_circle_radius = 250
initial_gap_size_deg = 40
initial_rotation_speed = 0.8
initial_circle_speed_multiplier = 1.0
initial_circle_closing_multiplier = 1.00
Line_size = 4

max_radius = 250
max_gap_size_deg = 90
max_rotation_speed = 5
max_circle_speed_multiplier = 1.2
max_circle_closing_multiplier = 1.2

delete_circle = False

# --- Spawning Circle Settings ---
spawning_circles = False
spawn_delay_frames = 100
circle_spawn_timer = 0

circle_spawn_multiplier_radius = 2
circle_spawn_multiplier_gap_size = 1.0
circle_spawn_multiplier_rotation_speed = 1.0
circle_spawn_multiplier_speed_multiplier = 1.0001
circle_spawn_multiplier_closing_multiplier = 1.0

# --- Initial Circle Generation Settings ---
initial_circle_amount = 1
radius_gap = 20

# --- Circle Display Settings ---
show_number_of_circles = False
circle_count_text_pos = (10, 10)
circle_count_font_name = "calibri"

# --- Deleted Circle Count Display ---
show_deleted_count_circle = False
deleted_count_circle_font = "calibri"
deleted_count_circle_position = (150, 90)

# --- Drag Effect ---
drag_effect_on = False  # Set this to False to turn off the drag effect

# --- Sound Effect ---
sound_on = True  # Set this to False to turn off the sound
disable_boom_sound = True  # Set this to True to disable the boom sound
use_bounce_wav = True  # Set this to True to use bounce.wav, False to use bounce.mid

# --- Random Text Settings ---
show_random_text = False
random_text_font = "calibri"
random_text_position = (WIDTH // 2, HEIGHT // 2)
random_text_content = "Hello, Pygame!"

# --- Circle Spawning Limits ---
max_circle_on_screen = 10  # Maximum number of circles allowed on screen at once
max_spawn_number = 100     # Maximum number of circles that can be spawned in total
total_circles_spawned = 0  # Counter to keep track of the total number of circles spawned

# ==== PYGAME INITIALIZATION ====

pygame.init()
pygame.mixer.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Ball with Gravity - Shrinking and Rotating Circles")
clock = pygame.time.Clock()

# Load Sound
try:
    boom_sound = pygame.mixer.Sound(os.path.join(BASE_DIR, "BOOM.wav"))
except pygame.error:
    print("Error loading BOOM.wav! Sound will be disabled.")
    boom_sound = None

if use_bounce_wav:
    try:
        bounce_sound = pygame.mixer.Sound(os.path.join(BASE_DIR, "bop.wav"))
    except pygame.error:
        print("Error loading bop.wav! Sound will be disabled.")
        bounce_sound = None
else:
    try:
        midi_data = pretty_midi.PrettyMIDI(os.path.join(BASE_DIR, "bounce.mid"))
        all_notes = []
        for instrument in midi_data.instruments:
            for note in instrument.notes:
                all_notes.append(note)
        all_notes.sort(key=lambda n: n.start)
    except Exception as e:
        print(f"Error loading MIDI file: {e}")
        all_notes = []

# Initialize MIDI playback
note_index = 0

# Initialize pygame.midi
pygame.midi.init()
try:
    midi_out = pygame.midi.Output(pygame.midi.get_default_output_id())
except pygame.error:
    print("Error initializing MIDI output! MIDI playback will be disabled.")
    midi_out = None

# Fonts
circle_count_font = pygame.font.SysFont(circle_count_font_name, 24)
ball_count_font = pygame.font.SysFont(ball_count_font_name, 24)
color_list_font = pygame.font.SysFont(color_list_font_name, 20)
ball_escaped_font = pygame.font.SysFont(ball_escaped_amount_font_name, 20)
deleted_circle_font = pygame.font.SysFont(deleted_count_circle_font, 20)
random_text_font_render = pygame.font.SysFont(random_text_font, 36)

# ==== BALL SETUP ====

def create_ball(parent_color=None):
    dx = random.uniform(-3, 3)
    dy = -5
    color = (255, 0, 0)

    if spawn_ball_base_on_parent_color and parent_color is not None:
        color = parent_color
        if use_color_list:
            for name, col in color_list.items():
                if col == parent_color:
                    balls_per_color[name] += 1
                    break
    elif use_color_list:
        color_name = random.choice(list(color_list))
        color = color_list[color_name]
        balls_per_color[color_name] += 1
    elif random_color_balls:
        base = 200
        r = base + random.randint(-55, 55)
        g = base + random.randint(-55, 55)
        b = base + random.randint(-55, 55)
        color = (max(0, min(255, r)), max(0, min(255, g)), max(0, min(255, b)))

    return {
        "x": WIDTH // 2,
        "y": HEIGHT // 2,
        "dx": dx,
        "dy": dy,
        "alive": True,
        "color": color,
        "history": []  # Add a history to store previous positions
    }

balls = []
ball_escaped_count = 0

if initial_ball_based_on_color_list:
    for name, color in color_list.items():
        balls.append({
            "x": WIDTH // 2,
            "y": HEIGHT // 2,
            "dx": random.uniform(-3, 3),
            "dy": -5,
            "alive": True,
            "color": color,
            "history": []  # Add a history to store previous positions
        })
        balls_per_color[name] += 1
else:
    for _ in range(initial_ball_ammount):
        balls.append(create_ball())

# ==== HELPER FUNCTIONS ====

def angle_between(a, b, x):
    a %= 2 * math.pi
    b %= 2 * math.pi
    x %= 2 * math.pi
    if a < b:
        return a <= x <= b
    else:
        return x >= a or x <= b

def handle_ball_collisions(balls, radius):
    for i in range(len(balls)):
        for j in range(i + 1, len(balls)):
            b1 = balls[i]
            b2 = balls[j]
            if not b1["alive"] or not b2["alive"]:
                continue

            dx = b1["x"] - b2["x"]
            dy = b1["y"] - b2["y"]
            dist = math.hypot(dx, dy)

            if dist < 2 * radius:
                nx, ny = dx / dist, dy / dist
                p1 = b1["dx"] * nx + b1["dy"] * ny
                p2 = b2["dx"] * nx + b2["dy"] * ny

                b1["dx"] += (p2 - p1) * nx
                b1["dy"] += (p2 - p1) * ny
                b2["dx"] += (p1 - p2) * nx
                b2["dy"] += (p1 - p2) * ny

                overlap = 2 * radius - dist
                b1["x"] += nx * (overlap / 2)
                b1["y"] += ny * (overlap / 2)
                b2["x"] -= nx * (overlap / 2)
                b2["y"] -= ny * (overlap / 2)

# ==== PARTICLE SYSTEM FOR EXPLOSION ====

particles = []

def create_particles(x, y, count=20):
    for _ in range(count):
        angle = random.uniform(0, 2 * math.pi)
        speed = random.uniform(1, 5)
        dx = speed * math.cos(angle)
        dy = speed * math.sin(angle)
        lifetime = random.randint(30, 60)
        color = (random.randint(200, 255), random.randint(200, 255), random.randint(200, 255))
        particles.append({
            "x": x,
            "y": y,
            "dx": dx,
            "dy": dy,
            "lifetime": lifetime,
            "color": color
        })

def update_particles():
    for particle in particles[:]:
        particle["x"] += particle["dx"]
        particle["y"] += particle["dy"]
        particle["lifetime"] -= 1
        if particle["lifetime"] <= 0:
            particles.remove(particle)

def draw_particles(surface):
    for particle in particles:
        pygame.draw.circle(surface, particle["color"], (int(particle["x"]), int(particle["y"])), 3)

# ==== CIRCLE CLASS ====

class RotatingCircle:
    def __init__(self, center, radius, gap_size_deg, rotation_speed, circle_speed, circle_closing):
        self.center = center
        self.radius = min(radius, max_radius)
        self.gap_size_deg = min(gap_size_deg, max_gap_size_deg)
        self.rotation_speed = min(rotation_speed, max_rotation_speed)
        self.circle_speed = min(circle_speed, max_circle_speed_multiplier)
        self.circle_closing = min(circle_closing, max_circle_closing_multiplier)
        self.rotation_angle_deg = 0
        self.active = True

    def update(self):
        self.rotation_speed = min(self.rotation_speed * self.circle_speed, max_rotation_speed)
        self.radius = max(ball_radius + 5, self.radius / self.circle_closing)
        self.rotation_angle_deg = (self.rotation_angle_deg + self.rotation_speed) % 360

    def draw(self, surface):
        if self.radius < ball_radius + 5:
            self.active = False
            if delete_circle:
                # Calculate the position of the gap
                gap_angle = math.radians(self.rotation_angle_deg + self.gap_size_deg / 2)
                gap_x = self.center[0] + self.radius * math.cos(gap_angle)
                gap_y = self.center[1] + self.radius * math.sin(gap_angle)
                create_particles(gap_x, gap_y)
                if sound_on and not disable_boom_sound and boom_sound:
                    boom_sound.play()
            return

        gap_start_angle = math.radians(self.rotation_angle_deg)
        gap_end_angle = (gap_start_angle + math.radians(self.gap_size_deg)) % (2 * math.pi)
        num_segments = 200

        # Draw the outline if circle_outline_on is True
        if circle_outline_on:
            outline_radius = self.radius + 4  # Slightly larger radius for the outline
            outline_color = (0, 0, 0)  # Black outline
            for i in range(num_segments):
                angle1 = (2 * math.pi / num_segments) * i
                angle2 = (2 * math.pi / num_segments) * (i + 1)
                if self.gap_size_deg > 0 and angle_between(gap_start_angle, gap_end_angle, angle1):
                    continue

                x1 = self.center[0] + outline_radius * math.cos(angle1)
                y1 = self.center[1] + outline_radius * math.sin(angle1)
                x2 = self.center[0] + outline_radius * math.cos(angle2)
                y2 = self.center[1] + outline_radius * math.sin(angle2)
                pygame.draw.line(surface, outline_color, (x1, y1), (x2, y2), Line_size + 2)  # Slightly thicker line for the outline

        # Draw the actual circle
        for i in range(num_segments):
            angle1 = (2 * math.pi / num_segments) * i
            angle2 = (2 * math.pi / num_segments) * (i + 1)
            if self.gap_size_deg > 0 and angle_between(gap_start_angle, gap_end_angle, angle1):
                continue

            # Use the circle_color variable for the circle segments
            if circle_gradient_on:
                t = i / num_segments
                # Apply gradient effect based on circle_color and intensity
                r = int(circle_color[0] * (0.5 + 0.5 * math.sin(2 * math.pi * t * circle_gradient_intensity)))
                g = int(circle_color[1] * (0.5 + 0.5 * math.sin(2 * math.pi * t * circle_gradient_intensity)))
                b = int(circle_color[2] * (0.5 + 0.5 * math.sin(2 * math.pi * t * circle_gradient_intensity)))
                color = (r, g, b)
            else:
                color = circle_color

            x1 = self.center[0] + self.radius * math.cos(angle1)
            y1 = self.center[1] + self.radius * math.sin(angle1)
            x2 = self.center[0] + self.radius * math.cos(angle2)
            y2 = self.center[1] + self.radius * math.sin(angle2)
            pygame.draw.line(surface, color, (x1, y1), (x2, y2), Line_size)

    def check_collision(self, ball):
        global note_index
        if not ball["alive"]:
            return
        dx = ball["x"] - self.center[0]
        dy = ball["y"] - self.center[1]
        dist = math.hypot(dx, dy)

        if dist >= self.radius - ball_radius:
            ball_angle = math.atan2(dy, dx) % (2 * math.pi)
            gap_start = math.radians(self.rotation_angle_deg)
            gap_end = (gap_start + math.radians(self.gap_size_deg)) % (2 * math.pi)
            if self.gap_size_deg > 0 and angle_between(gap_start, gap_end, ball_angle):
                if delete_circle:
                    self.active = False
                    # Calculate the position of the gap
                    gap_angle = math.radians(self.rotation_angle_deg + self.gap_size_deg / 2)
                    gap_x = self.center[0] + self.radius * math.cos(gap_angle)
                    gap_y = self.center[1] + self.radius * math.sin(gap_angle)
                    create_particles(gap_x, gap_y)
                    if sound_on and not disable_boom_sound and boom_sound:
                        boom_sound.play()
                return

            norm_dx = dx / dist
            norm_dy = dy / dist
            dot = ball["dx"] * norm_dx + ball["dy"] * norm_dy
            ball["dx"] -= 2 * dot * norm_dx
            ball["dy"] -= 2 * dot * norm_dy

            ball["dx"] *= bounce_speed_multiplier
            ball["dy"] *= bounce_speed_multiplier

            speed = math.hypot(ball["dx"], ball["dy"])
            if speed > max_speed:
                scale = max_speed / speed
                ball["dx"] *= scale
                ball["dy"] *= scale

            overlap = dist - (self.radius - ball_radius)
            ball["x"] -= norm_dx * overlap
            ball["y"] -= norm_dy * overlap

            # Play the sound based on the value of use_bounce_wav
            if sound_on:
                if use_bounce_wav and bounce_sound:
                    bounce_sound.play()
                elif all_notes and midi_out:
                    note = all_notes[note_index]
                    midi_out.set_instrument(0)  # Set instrument (optional)
                    midi_out.note_on(note.pitch, velocity=64)  # Play the note
                    note_index = (note_index + 1) % len(all_notes)  # Increment and wrap around

# ==== INITIAL CIRCLES ====

circle_center = (WIDTH // 2, HEIGHT // 2)
deleted_circle_count = 0
circles = []
for i in range(initial_circle_amount):
    radius = initial_circle_radius - i * radius_gap
    if radius > ball_radius + 5:
        circles.append(RotatingCircle(
            circle_center,
            radius,
            initial_gap_size_deg,
            initial_rotation_speed,
            initial_circle_speed_multiplier,
            initial_circle_closing_multiplier
        ))

# ==== GAME LOOP ====

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((30, 30, 30))

    for ball in balls:
        if not ball["alive"]:
            continue
        ball["dy"] += gravity
        ball["x"] += ball["dx"]
        ball["y"] += ball["dy"]

        # Store the previous position
        if drag_effect_on:
            ball["history"].append((ball["x"], ball["y"]))
            # Limit the history size to prevent it from growing indefinitely
            if len(ball["history"]) > 10:  # Adjust the size as needed
                ball["history"].pop(0)

        if (ball["x"] < 0 or ball["x"] > WIDTH or ball["y"] < 0 or ball["y"] > HEIGHT):
            ball["alive"] = False
            ball_escaped_count += 1
            if use_color_list:
                for name, color in color_list.items():
                    if ball["color"] == color:
                        balls_per_color[name] -= 1
                        break
            if spawn_ball_when_exit:
                for _ in range(amount_of_new_ball):
                    balls.append(create_ball(parent_color=ball["color"]))

    if ball_collision:
        handle_ball_collisions(balls, ball_radius)

    for circle in circles:
        if circle.active:
            circle.update()
            for ball in balls:
                if ball["alive"]:
                    circle.check_collision(ball)
            circle.draw(screen)

    active_circles = []
    for c in circles:
        if c.active:
            active_circles.append(c)
        else:
            deleted_circle_count += 1
    circles = active_circles

    # Update and draw particles
    update_particles()
    draw_particles(screen)

    # text
    if show_number_of_circles:
        text = circle_count_font.render(f"Circles: {len(circles)}", True, (255, 255, 255))
        screen.blit(text, circle_count_text_pos)

    if show_ball_amount:
        alive_balls = sum(1 for b in balls if b["alive"])
        text = ball_count_font.render(f"Balls: {alive_balls}", True, (255, 255, 255))
        screen.blit(text, ball_count_text_pos)

    if show_balls_color_list_amount and use_color_list and initial_ball_based_on_color_list:
        y_offset = 0
        for name, count in balls_per_color.items():
            text = color_list_font.render(f"{name}: {count}", True, (255, 255, 255))
            screen.blit(text, (color_list_count_text_pos[0], color_list_count_text_pos[1] + y_offset))
            y_offset += 20

    if show_ball_escaped_amount:
        text = ball_escaped_font.render(f"Escaped: {ball_escaped_count}", True, (255, 255, 255))
        screen.blit(text, ball_escaped_text_pos)

    if show_deleted_count_circle:
        text = deleted_circle_font.render(f"Deleted Circles: {deleted_circle_count}", True, (255, 255, 255))
        screen.blit(text, deleted_count_circle_position)

    if spawning_circles and circles and total_circles_spawned < max_spawn_number and len(circles) < max_circle_on_screen:
        circle_spawn_timer += 1
        if circle_spawn_timer >= spawn_delay_frames:
            circle_spawn_timer = 0
            last = circles[-1]
            new_radius = last.radius * circle_spawn_multiplier_radius
            if new_radius > ball_radius + 5:
                new_circle = RotatingCircle(
                    circle_center,
                    new_radius,
                    last.gap_size_deg * circle_spawn_multiplier_gap_size,
                    last.rotation_speed * circle_spawn_multiplier_rotation_speed,
                    last.circle_speed * circle_spawn_multiplier_speed_multiplier,
                    last.circle_closing * circle_spawn_multiplier_closing_multiplier
                )
                circles.append(new_circle)
                total_circles_spawned += 1  # Increment the counter for total circles spawned

    for ball in balls:
        if ball["alive"] and drag_effect_on:
            for i, (x, y) in enumerate(ball["history"]):
                # Calculate alpha based on position in history to create fade effect
                alpha = int(255 * (i / len(ball["history"])))
                # Create a color with gradient effect
                gradient_factor = i / len(ball["history"])
                r = int(ball["color"][0] * gradient_factor)
                g = int(ball["color"][1] * gradient_factor)
                b = int(ball["color"][2] * gradient_factor)
                color = (r, g, b, alpha)
                # Create a surface with per-pixel alpha
                trail_surface = pygame.Surface((ball_radius * 2, ball_radius * 2), pygame.SRCALPHA)
                # Adjust the radius to be larger closer to the ball
                trail_radius = ball_radius - (len(ball["history"]) - i)
                pygame.draw.circle(trail_surface, color, (ball_radius, ball_radius), trail_radius)
                # Blit the trail surface onto the screen
                screen.blit(trail_surface, (int(x) - ball_radius, int(y) - ball_radius))
        if ball["alive"]:
            # Draw the outline if ball_outline_on is True
            if ball_outline_on:
                outline_color = (0, 0, 0)  # Black outline
                outline_radius = ball_radius + 2  # Slightly larger radius for the outline
                pygame.draw.circle(screen, outline_color, (int(ball["x"]), int(ball["y"])), outline_radius)

            # Draw the ball with gradient or solid color
            if gradiant_on:
                for i in range(ball_radius, 0, -1):
                    color = tuple(min(255, max(0, int(c * ((i / ball_radius) ** gradiant_intensity)))) for c in ball["color"])
                    pygame.draw.circle(screen, color, (int(ball["x"]), int(ball["y"])), i)
            else:
                pygame.draw.circle(screen, ball["color"], (int(ball["x"]), int(ball["y"])), ball_radius)

    # Display random text if enabled
    if show_random_text:
        text = random_text_font_render.render(random_text_content, True, (255, 255, 255))
        text_rect = text.get_rect(center=random_text_position)
        screen.blit(text, text_rect)

    pygame.display.flip()
    clock.tick(60)

# Clean up MIDI resources
if midi_out:
    midi_out.close()
pygame.midi.quit()

pygame.quit()
