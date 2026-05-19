# 🌌 Ilahi Terminal Music Player

Welcome to the **Ilahi Terminal Music Player**! This is a visually stunning, retro-futuristic, terminal-based music player built in Python. It plays the iconic Bollywood song "Ilahi" (from *Yeh Jawaani Hai Deewani*) while displaying synchronized lyrics and high-end visual aesthetics directly in your command line.

## ✨ Features & Visual Aesthetics

- **Hyperdrive Audio Engine:** A custom-built rendering engine using double-buffering for a flawless, flicker-free terminal UI.
- **3D Starfield & Warp Speed:** Experience a dynamic, mathematically calculated 3D starfield that accelerates to the rhythm of the music. Stars fade and trail dynamically based on their speed and proximity.
- **Audio-Reactive Pulsing Orb:** A glowing, color-shifting orb in the center that expands, pulsates, and transitions colors (magenta to purple) perfectly to the beat.
- **Synchronized Lyrics Engine:** Lyrics of the song appear perfectly timed to the audio clip with glowing, flashing cyan text effects and deep purple shadow reflections.
- **Dynamic Cyberpunk UI:** 
  - A color-shifting "Like, Share, Subscribe" banner utilizing smooth sinusoidal color transitions.
  - An animated cyberpunk-style progress bar tracking playback time.
- **24-bit True RGB Color:** Fully utilizes ANSI escape codes to paint the terminal with smooth, high-fidelity RGB gradients.

## 🛠️ Prerequisites

To run this project, you will need:
- **Python 3.6+** installed on your system.
- The **pygame** library for audio playback.

You can install the required library using pip:
```bash
pip install pygame
```

## 🚀 How to Run

### On Windows
Simply double-click the `run.bat` file if it is available in your directory. It will automatically set the terminal title, clear the screen, and launch the player.

### Manually via Command Line
Alternatively, you can run the Python script directly from your terminal:
```bash
python ilahi_player.py
```

## 📂 Project Structure

- `ilahi_player.py`: The main Python script containing the application logic, 3D math, UI rendering, and animation loops.
- `ilahi.mp3`: The audio track played by the application. (Ensure this is in the same directory as the script).
- `run.bat` (Optional): A convenient batch script for Windows users to launch the player effortlessly.
- `README.md`: This file, providing project documentation.

## ⚙️ How it Works (Under the Hood)

The script uses a **double-buffering approach** to eliminate terminal flickering. 
1. **Buffer Setup:** Every frame, an 80x24 grid is initialized (one for characters, one for RGB colors).
2. **Logic Updates:** 3D positions of stars are updated. The current audio timestamp dictates the expansion of the orb and which lyrics are shown.
3. **Rendering to Buffer:** The stars, orb, lyrics, progress bar, and banners are projected and written into the 2D arrays.
4. **Drawing to Terminal:** The buffer is converted to a single string containing the necessary ANSI escape sequences for 24-bit color and printed to `sys.stdout` in one go.

## 🎨 Customization

You can easily modify `ilahi_player.py` to create your own player:
- **Change the Song:** Replace `"ilahi.mp3"` on line 64 with your own MP3 file.
- **Update Lyrics:** Modify the `lyrics` list (around line 17) with the start time, end time, and text for your song.
- **Change Colors:** Modify the RGB values within the `draw_centered`, `draw_at`, and orb logic to match your preferred theme.
- **Adjust Duration:** Change the `duration` variable (around line 73) to match the length of your audio snippet.

## 🐛 Troubleshooting

- **No Audio:** Ensure `ilahi.mp3` is in the exact same directory as the Python script and that your system volume is up.
- **Terminal Displays Weird Characters:** Make sure you are using a modern terminal emulator that supports 24-bit True Color (ANSI escape codes), such as Windows Terminal, iTerm2, or GNOME Terminal. Legacy Windows Command Prompt might not render colors perfectly.
- **Screen Shaking/Flickering:** Ensure your terminal window is sized to at least 80 columns by 24 rows, which is the hardcoded resolution of the player.

## 🎬 Credits

- **Developer:** Syntax Symphony
- **Song:** Ilahi (Yeh Jawaani Hai Deewani)

---
*Keep Smiling... Keep Creating....*
