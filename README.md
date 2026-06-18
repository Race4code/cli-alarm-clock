# CLI Clock & Alarm Manager

A terminal-based clock and alarm manager built with Python and Curses.

The application provides a real-time clock, timezone support, multiple alarms, alarm snoozing, persistent storage, and a keyboard-driven terminal user interface.

---

## Features

### Clock

* Real-time clock updated every second
* Displays current date and time
* Timezone-aware using Python's `zoneinfo`
* Configurable timezone

### Alarm Management

* Create multiple alarms
* View configured alarms
* Delete alarms
* Persistent alarm storage using JSON
* Alarm snooze support (10 minutes)
* Stop active alarms

### User Interface

* Terminal UI built using Curses
* Keyboard-driven navigation
* Multiple screens
* Alarm popup notifications
* Non-blocking input handling

### Persistence

* Alarm data stored in JSON
* Timezone settings stored in JSON
* Automatically restored on startup

---

## Screens

### Home Screen

Displays:

* Current date
* Current time
* Current timezone
* Navigation shortcuts

```text
CLI CLOCK

Date : 18-Jun-2026
Time : 10:15:22 AM
Timezone : Asia/Kolkata

[M] Menu
[A] Add Alarm
[V] View Alarms
[T] Timezone
[Q] Quit
```

### Add Alarm Screen

Create alarms using 24-hour format.

```text
ADD ALARM

Format: HH:MM

> 14:30
```

Validation:

* Hours: 00-23
* Minutes: 00-59

### Alarm List Screen

```text
ALARMS

> 1  08:00
  2  13:30
  3  18:00
```

Features:

* Navigate alarms
* Delete alarms
* View stored alarms

### Timezone Screen

Search and select a timezone.

```text
TIMEZONE

> asia

Asia/Kolkata
Asia/Dubai
Asia/Kathmandu
```

### Alarm Popup

```text
ALARM !!!

Time : 13:00

S Snooze
X Stop
```

---

## Project Structure

```text
clock-app/

├── main.py

├── core/
│   ├── event_bus.py
│   └── models.py

├── services/
│   ├── clock_service.py
│   ├── alarm_service.py
│   └── timezone_service.py

├── storage/
│   ├── alarm_store.py
│   └── config_store.py

├── ui/
│   ├── keyboard.py
│   ├── popup.py
│   ├── screen_manager.py
│   │
│   └── screens/
│       ├── base_screen.py
│       ├── home_screen.py
│       ├── menu_screen.py
│       ├── add_alarm_screen.py
│       ├── alarm_list_screen.py
│       └── timezone_screen.py

└── data/
    ├── alarms.json
    └── config.json
```

---

## Architecture

The application follows an event-driven architecture.

```text
Clock Service
      |
      v
 Event Bus
      |
      +-------------------+
      |                   |
      v                   v
Alarm Service      Screen Manager
      |
      v
 Alarm Popup
```

### Components

#### Event Bus

Responsible for communication between services.

Events:

* `clock_tick`
* `alarm_triggered`

#### Clock Service

* Generates clock tick events every second
* Uses configured timezone

#### Alarm Service

* Stores alarms
* Triggers alarms
* Handles snooze logic
* Persists alarm data

#### Screen Manager

Controls active screen and navigation.

#### Storage Layer

Persists:

* Timezone configuration
* Alarm configuration

---

## Installation

### Clone Repository

```bash
git clone https://github.com/<username>/clock-app.git

cd clock-app
```

### Create Virtual Environment

```bash
python -m venv venv
```

Linux/macOS:

```bash
source venv/bin/activate
```

Windows:

```bash
venv\Scripts\activate
```

### Install Dependencies

Windows:

```bash
pip install windows-curses
```

---

## Running

```bash
python main.py
```

---

## Keyboard Shortcuts

### Global

| Key | Action           |
| --- | ---------------- |
| Q   | Quit Application |
| ESC | Go Back          |

### Home Screen

| Key | Action          |
| --- | --------------- |
| M   | Open Menu       |
| A   | Add Alarm       |
| V   | View Alarms     |
| T   | Change Timezone |

### Alarm Popup

| Key | Action       |
| --- | ------------ |
| S   | Snooze Alarm |
| X   | Stop Alarm   |

---

## Data Storage

### config.json

```json
{
    "timezone": "Asia/Kolkata"
}
```

### alarms.json

```json
[
    {
        "id": 1,
        "time": "13:00",
        "enabled": true,
        "snoozed_until": null
    }
]
```
## Requirements

* Python 3.11+
* Curses support
* Windows: `windows-curses`
* Linux/macOS: built-in curses

