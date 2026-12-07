# aimms How-to: Play a sound from aimms

![aimms version](https://img.shields.io/badge/aimms-26.8-BCEC48?style=for-the-badge&labelColor=0B0B0C&color=BCEC48)
![Python version](https://img.shields.io/badge/Python-3.14-BCEC48?style=for-the-badge&labelColor=0B0B0C&color=BCEC48)

This repository contains the **minimal working example (MWE)** discussed in the following aimms How-to article:

**[Read the full article: Play a sound from aimms](https://how-to.aimms.com/articles/719/719-playing-a-sound.html)**

The aimms model passes the name of a `.wav` file to the Python function `play_wav()` through the
Python-Bridge. That function plays the file with `winsound` from the Python standard library, without
waiting for it to finish.

> **Note:** the sound plays on the computer where aimms runs. This works in aimms Developer or a desktop
> application on Windows. When the application runs on aimms Cloud or aimms PRO, the end user hears nothing.

## Prerequisites

- aimms 26.8 or later on Windows, with the `pyaimms` repository library.
- [uv](https://docs.astral.sh/uv/), which aimms uses to set up the Python environment from `pyproject.toml`.

## Getting started

1. **Download:** download the project as a [.zip file](https://github.com/aimms/719-playing-a-sound/archive/refs/heads/main.zip), or clone this repository.
2. **Open:** launch `AIMMS-project/719_playing_a_sound/719_playing_a_sound.aimms`.
3. **Load the Python script:** run the procedure `pr_startup`.
4. **Play:** run the procedure `pr_playsound`. You should hear a short bird song.
5. **Explore:** open the **Model Explorer** (Ctrl+M) and the `PythonScripts` folder to examine the
   implementation described in the article.

If the sound file cannot be found, aimms shows an error message with the full path that Python looked for.

## Project structure

```
AIMMS-project/719_playing_a_sound/
├─ 719_playing_a_sound.aimms
├─ pyproject.toml
├─ MainProject/
├─ PythonScripts/
│  ├─ play_sound.py       play_wav(): plays a WAV file with winsound
│  └─ pyaimms_bridge.py   connection from Python to the aimms model
└─ Sounds/
   └─ birds.wav           short synthesized bird song, free to use
```

## Support and feedback

This example is maintained by the **aimms User Support Team**.

- Questions? Reach out via the [aimms Community](https://community.aimms.com).

---

<sub>Maintained by the aimms User Support Team. We optimize the way you build optimization.</sub>
