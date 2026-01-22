# Project README

## System Requirements

* **Operating Systems:** Windows 10 or 11, Linux, macOS
* **Python Version:** Python 3.10 – 3.12
* **Hardware:**

  * Webcam is required for gesture detection
  * Standard CPU and RAM sufficient for real-time video processing

## Application Usage

### Main Program

1. run: $python main.py





---

## Repository Overview

The repository contains the main application code along with auxiliary and legacy components.

* `main.py` – entry point of the application
* `dsp_video/` - dsp part of image processing
* `dsp_audio/` - dsp part of voice processing
* `game_engine/` - folder with game engine
* `dsp_video/Color_based_detection/` – legacy color-based skin detection implementation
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

###  requirements.txt libraries instalation

```bash
python -m pip install -r requirements.txt
```

###  Turning off virtual environment

After finishing work

```bash
deactivate
```

