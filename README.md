# Project README

## System Requirements

* **Operating Systems:** Windows 10 or 11, Linux, macOS
* **Python Version:** Python 3.14 
* **Hardware:**

  * Webcam is required for gesture detection
  * Standard CPU and RAM sufficient for real-time video processing

## Application Usage

### Main Program

1. Run `main`.
2. Press the **`d`** key (make sure the GUI window is focused), then enter the **gesture name** and the **number of frames** in the command prompt.
3. Hold your hand still until the gesture name appears on the screen.
   The lower the displayed number, the better the gesture match.
4. Press the **`s`** key to exit.

**Notes:**

* Multiple gestures are supported.

---

### dsp_video/Color_based_detection (Legacy)

1. Run `main`.
2. Fill the **center square** with your skin color (palm, face, etc.).
3. A graph will appear. If the **Hue** value is close to **0**, good performance is expected.
4. The program displays filtered frames in real time, which should contain only the user’s skin color.

---

## Repository Overview

The repository contains the main application code along with auxiliary and legacy components.

* `main.py` – entry point of the application
* `Color_based_detection/` – legacy color-based skin detection implementation
* `requirements.txt` – list of Python dependencies

## Development Environment Setup

The development environment is based on Python and its ecosystem.
A virtual Python environment is used to isolate dependencies. All external libraries required by the application are listed in the `requirements.txt` file. The Python version used in the environment is consistent with the version specified in the *System Requirements* section.

### Pip and python version check

```bash
python --version
pip --version
```



### Creating venv environment

In project folder do:

```bash
python -m venv venv
```

---

### Activation of virtual environment

**Windows (PowerShell / CMD):**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```



### 4 requirements.txt libraries instalation

```bash
pip install -r requirements.txt
```

### 5 Turning off virtual environment

After finishing work

```bash
deactivate
```

