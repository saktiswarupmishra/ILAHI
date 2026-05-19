import pygame
import time
import sys
import math
import random
import os

# Enable ANSI colors
os.system("")

WIDTH = 80
HEIGHT = 24

def rgb(r, g, b): return f"\033[38;2;{int(r)};{int(g)};{int(b)}m"
RESET = "\033[0m"

lyrics = [
    (0.0, 5.0, "♪  A C O U S T I C  ♪"),
    (5.0, 8.5, "♪  R H Y T H M  ♪"),
    (8.5, 11.5, "Shaamein malang si"),
    (11.5, 14.5, "Raatein surang si"),
    (14.5, 18.0, "Baaghi udaan pe hi na jaane kyun"),
    (18.0, 21.0, "Ilahi mera jee aaye aaye"),
    (21.0, 24.5, "Ilahi mera jee aaye aaye"),
    (24.5, 32.0, "Da da dan dan dung dung dang..."),
    (32.0, 35.0, "♪  F A D I N G  ♪")
]

class Star3D:
    def __init__(self):
        self.reset()
        self.z = random.uniform(1, 100) # Initial random depth

    def reset(self):
        self.x = random.uniform(-50, 50)
        self.y = random.uniform(-50, 50)
        self.z = 100.0

    def update(self, speed):
        self.z -= speed
        if self.z <= 1:
            self.reset()

def draw_centered(buf, col_buf, y, text, c_func):
    if y < 0 or y >= HEIGHT: return
    start_x = (WIDTH - len(text)) // 2
    for i, char in enumerate(text):
        x = start_x + i
        if 0 <= x < WIDTH and char != ' ':
            buf[y][x] = char
            col_buf[y][x] = c_func(i, len(text))

def draw_at(buf, col_buf, x, y, text, color):
    if y < 0 or y >= HEIGHT: return
    for i, char in enumerate(text):
        px = x + i
        if 0 <= px < WIDTH and char != ' ':
            buf[y][px] = char
            col_buf[y][px] = color

def main():
    try:
        pygame.mixer.init()
        pygame.mixer.music.load("ilahi.mp3")
        pygame.mixer.music.play()
    except Exception:
        pass

    sys.stdout.write("\033[H\033[2J\033[?25l")
    sys.stdout.flush()

    start_time = time.time()
    duration = 35.0
    
    stars = [Star3D() for _ in range(80)]
    beat_pulse = 0.0

    while True:
        elapsed = time.time() - start_time
        if elapsed > duration + 1.0: break
        
        # Audio Intensity Simulation
        intensity = 1.0 if (8.5 < elapsed < 32.0) else 0.4
        beat = (math.sin(elapsed * 10) * 0.5 + 0.5) * intensity
        
        # Smooth pulse smoothing for the orb
        beat_pulse += (beat - beat_pulse) * 0.4

        # Clear buffer
        buf = [[' ' for _ in range(WIDTH)] for _ in range(HEIGHT)]
        col = [['' for _ in range(WIDTH)] for _ in range(HEIGHT)]

        # --- 1. Draw 3D Starfield / Warp Speed Effect ---
        star_speed = 1.0 + beat_pulse * 4.0 # Stars move faster on the beat
        cx, cy = WIDTH / 2, HEIGHT / 2
        for s in stars:
            s.update(star_speed)
            
            # Project 3D to 2D
            px = int(cx + (s.x / s.z) * 50)
            py = int(cy + (s.y / s.z) * 25)
            
            if 0 <= px < WIDTH and 0 <= py < HEIGHT:
                # Star gets brighter as it gets closer
                brightness = min(255, int(255 * (1 - s.z / 100.0)))
                # Trail effect for fast stars
                char = '.' if s.z > 50 else ('-' if abs(s.x) > abs(s.y) else '|')
                buf[py][px] = char
                # Cyan/Blue hue for stars
                col[py][px] = rgb(brightness//2, brightness, brightness)

        # --- 2. Draw Audio-Reactive Pulsing Orb (Center) ---
        orb_radius = 5.0 + beat_pulse * 4.0 # Expands with the beat
        
        for y in range(HEIGHT):
            for x in range(WIDTH):
                # Adjust X scale because terminal characters are taller than they are wide
                dx = (x - cx) / 2.0 
                dy = (y - cy)
                dist = math.sqrt(dx*dx + dy*dy)
                
                if dist < orb_radius:
                    # Inside the orb
                    glow = dist / orb_radius
                    # Creates a hollow glowing ring effect
                    if glow > 0.6: 
                        char = random.choice(['#', '▓', '▒', '░']) if glow > 0.8 else '·'
                        if buf[y][x] == ' ': buf[y][x] = char
                        
                        # Orb color: Pink/Magenta center fading to dark purple edge
                        r = int(255 * glow)
                        g = int(50 * beat_pulse)
                        b = 255
                        col[y][x] = rgb(r, g, b)

        # --- 3. Draw Lyrics (Floating over the Orb) ---
        curr_text = ""
        for s_t, e_t, txt in lyrics:
            if s_t <= elapsed <= e_t:
                curr_text = txt
                break
                
        if curr_text:
            ly = int(cy)
            def text_color(i, t):
                # Flashing glowing text
                pulse_text = math.sin(elapsed * 5) * 0.5 + 0.5
                r = int(150 + 105 * pulse_text)
                return rgb(r, 255, 255) # Bright glowing Cyan
                
            draw_centered(buf, col, ly - 1, curr_text, text_color)
            # Reflection/Shadow under lyrics
            draw_centered(buf, col, ly, curr_text, lambda i, t: rgb(50, 0, 100))

        # --- 4. LIKE, SHARE, SUBSCRIBE Banner (Bottom) ---
        lss_y = HEIGHT - 3
        
        # Color shifting
        p_like = (math.sin(elapsed * 6) + 1) / 2
        p_share = (math.sin(elapsed * 6 + 2) + 1) / 2
        p_sub = (math.sin(elapsed * 6 + 4) + 1) / 2
        
        c_like = rgb(int(100 + 155 * p_like), int(150 + 105 * p_like), 255)
        c_share = rgb(50, int(200 + 55 * p_share), int(100 + 155 * p_share))
        c_sub = rgb(255, int(50 * p_sub), int(50 * p_sub))
        
        t_like = "👍 L I K E"
        t_share = "🔄 S H A R E"
        t_sub = "🔔 S U B S C R I B E"
        
        total_w = len(t_like) + len(t_share) + len(t_sub) + 16
        start_x = (WIDTH - total_w) // 2
        
        draw_at(buf, col, start_x, lss_y, t_like, c_like)
        draw_at(buf, col, start_x + len(t_like) + 8, lss_y, t_share, c_share)
        draw_at(buf, col, start_x + len(t_like) + len(t_share) + 16, lss_y, t_sub, c_sub)

        # Pulsing brackets
        border_c = rgb(255, 50, 150) if beat_pulse > 0.6 else rgb(100, 50, 150)
        draw_at(buf, col, start_x - 3, lss_y, ">>", border_c)
        draw_at(buf, col, start_x + total_w + 2, lss_y, "<<", border_c)

        # Progress bar (Cyberpunk dots)
        bar_w = WIDTH - 4
        fill = int((elapsed / duration) * bar_w)
        fill = min(fill, bar_w)
        p_y = HEIGHT - 1
        for x in range(bar_w):
            px = 2 + x
            if x < fill:
                buf[p_y][px] = '■'
                col[p_y][px] = rgb(0, 255, 255) # Cyan filled
            else:
                buf[p_y][px] = '□'
                col[p_y][px] = rgb(30, 30, 60) # Dark empty

        # Header
        title = " ✦  H Y P E R D R I V E   A U D I O  ✦ "
        draw_centered(buf, col, 1, title, lambda i, t: rgb(255, 100, 255))

        # Render string
        out = ["\033[H"]
        last_c = ""
        for y in range(HEIGHT):
            line = ""
            for x in range(WIDTH):
                c = col[y][x]
                if c != last_c:
                    line += (RESET if not c else c)
                    last_c = c
                line += buf[y][x]
            out.append(line + "\n")
        
        sys.stdout.write("".join(out))
        sys.stdout.flush()
        time.sleep(0.04)

    pygame.mixer.music.stop()
    sys.stdout.write(f"\033[{HEIGHT};1H\033[?25h{RESET}")
    print("Keep Smiling... Keep Creating.... Playback finished.\n")

if __name__ == "__main__":
    main()
