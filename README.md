#  Marigold-Fetch (`marifetch`)

A lightweight, custom system info fetcher for **Kitty + Hyprland** written in Python, featuring a warm vintage marigold & terracotta palette and the ability to run any directory alongside "marifetch" to display it next to your system info.

## Screenshots
<img width="1920" height="1080" alt="2026-12-01_18-43-37" src="https://github.com/user-attachments/assets/e59f9b51-d084-42bd-99e8-c0f51c32a937" />

<img width="1920" height="1080" alt="2026-12-01_18-43-33" src="https://github.com/user-attachments/assets/14042f83-7f33-4e31-a957-77954521a96e" />



## Usage
```bash
marifetch path/to/image.png
```
Or place a default image at `~/.config/marifetch/avatar.png` and simply run `marifetch`.

Open the interactive settings menu (themes, modules, default image):
```bash
marifetch --config
```

## Install
```bash
git clone https://github.com/odd-violinist79/Marigold-Fetch.git
cd Marigold-Fetch
install -Dm755 marifetch marifetch_ui.py ~/.local/bin/
```
