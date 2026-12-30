# Python Mini Clock 🕐

A live analog clock drawn with Python's built-in `turtle` module. It shows the current time with hour, minute and second hands, plus the weekday, date and digital time.

---

## ✨ Overview

`clock.py` renders a real-time analog clock on a `turtle` canvas:

- A white clock face with a dark rim and a thin inner ring
- 60 minute ticks (longer, darker ticks every 5 minutes)
- Numbers **1–12** in a bold monospace font
- Three moving hands: **hour**, **minute** and **second**
- A centre dot with a red core
- Live text on the face: **weekday**, **date** (YYYY-MM-DD) and **digital time** (HH:MM:SS)
- Hands update every **200 ms**, giving a smooth sweeping second hand
- Text is only redrawn when the second changes, so it never flickers

Everything is drawn with pure Python — no images, no fonts to install, no third-party packages.

---

## 🎨 Features

- **Zero dependencies** — only Python's standard `turtle`, `datetime` and `math` modules.
- **Live updates** — driven by `turtle.ontimer()` every 200 ms.
- **Smooth second hand** — uses microseconds for sub-second precision.
- **Flicker-free text** — the weekday/date/digital time block is only cleared and rewritten when the second changes.
- **Custom hand shapes** — hour, minute and second hands are registered as turtle polygon shapes for crisp rendering.
- **Responsive layout** — the window is sized 640×720 with a soft `#eef2f7` background.

---

## ▶️ How to Run

```bash
python clock.py
```

- Requires **Python 3.x** with Tk support (bundled with official Windows/macOS installers).
- On headless Linux, install Tk first: `sudo apt install python3-tk`.

The clock window opens and starts ticking immediately. Close the window to exit.

---

## 🗂️ File Structure

```
clock.py
├── Imports            (datetime, math, turtle)
├── Helpers
│   ├── move()         — move forward without drawing
│   ├── create_hand()  — build and register a hand shape
│   ├── get_weekday()  — e.g. "Thursday"
│   └── get_date()     — e.g. "2026-12-31"
├── create_clock()     — draws the face, ticks and numbers
├── start_tick()       — positions the hands and updates the text
└── start()            — sets up the screen, shapes, hands and loop
```

---

## 🧠 How It Works

1. **Screen setup** — creates a 640×720 window titled *Python Mini Clock*.
2. **Hand shapes** — `create_hand()` builds a polygon for the hour, minute and second hands and registers each with `turtle.register_shape()`.
3. **Face drawing** — `create_clock()` draws the outer circle, inner ring, 60 ticks and the numbers 1–12.
4. **Hand turtles** — three separate turtles use the registered shapes; the second hand is red (`#dc2626`) and the hour/minute hands are dark (`#1f2a37`).
5. **Centre dot** — a dark dot with a smaller red dot on top.
6. **Live loop** — `start_tick()` runs every 200 ms via `turtle.ontimer()`, recalculates hand angles from `datetime.datetime.today()`, and refreshes the text block when the second changes.

### Hand angle math

Turtle headings are measured counter-clockwise from east, but clock angles are measured clockwise from 12 o'clock. The script therefore sets each hand's heading to:

```
heading = 180 - (angle in degrees clockwise from 12)
```

This makes 12 o'clock point straight up and the hands sweep clockwise.

---

## ⏱️ Performance

| Metric | Value |
|---|---|
| Update interval | **200 ms** |
| Second-hand smoothness | sub-second (uses microseconds) |
| Text redraws | once per second |
| Dependencies | none (stdlib only) |

---

## 🛠️ Customisation Tips

- **Colours** — edit the hex values in `create_clock()` and `start()` (e.g. change `#dc2626` to another accent colour).
- **Clock size** — change the `radius` argument passed to `create_clock(215, face)`, and adjust the hand lengths in `create_hand(...)` to match.
- **Update speed** — change the `200` millisecond values in `start_tick()`.
- **Window size** — edit `screen.setup(width=640, height=720)` in `start()`.
- **24-hour vs 12-hour display** — the digital time uses `today.strftime("%H:%M:%S")`; change `%H` to `%I` for 12-hour format.

---

## ⚠️ Troubleshooting

| Problem | Solution |
|---|---|
| `ModuleNotFoundError: No module named 'turtle'` | Install Tk support: `sudo apt install python3-tk` (Linux) |
| Window opens but hands don't move | Make sure `turtle.mainloop()` is reached; check the console for errors |
| Text flickers | Ensure the `_last_second` check in `start_tick()` is intact |
| Window closes immediately | Run from a terminal so you can see any error output |
| Clock hands point the wrong way | Verify the heading formula `180 - angle` is unchanged |

---

## 📄 License

Free to use, modify, and share.

---

## 🙌 Credits

Built with Python's standard `turtle` module as a compact, dependency-free analog clock demo.
