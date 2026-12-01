import os, json, curses

CFG_PATH = os.path.expanduser("~/.config/marifetch/config.json")
THEMES = {
    "marigold": ("Vintage Marigold", (217,160,91), (184,107,88), (237,228,216), (156,145,136), (28,25,24)),
    "twilight": ("Twilight Rose",    (166,99,108), (92,109,148), (220,216,227), (138,132,150), (21,24,36)),
    "midnight": ("Midnight Slate",   (110,133,183),(79,102,148), (207,216,232), (126,139,163), (19,23,34)),
    "gruvbox":  ("Gruvbox Warm",     (215,153,33), (214,93,14),  (235,219,178), (168,153,132), (40,40,40)),
    "matcha":   ("Matcha Sage",      (152,187,138),(196,164,124),(232,230,220), (146,153,142), (26,30,27)),
}
DEFAULT = {
    "theme": "marigold", "image_path": os.path.expanduser("~/.config/marifetch/avatar.png"),
    "image_width": 22, "show_image": True, "show_badge": True,
    "modules": {"os": True, "kernel": True, "cpu": False, "gpu": False, "wm": True, "term": True, "uptime": True, "memory": True, "music": True}
}

def load_cfg():
    c = json.loads(json.dumps(DEFAULT))
    if os.path.isfile(CFG_PATH):
        try:
            u = json.load(open(CFG_PATH))
            c["modules"].update(u.pop("modules", {}))
            c.update(u)
        except Exception: pass
    return c

def open_tui():
    c, keys, idx = load_cfg(), list(THEMES.keys()), 0
    mods = ["os", "kernel", "cpu", "gpu", "wm", "term", "uptime", "memory", "music"]
    def draw(scr):
        nonlocal idx
        curses.curs_set(0)
        while True:
            scr.erase()
            rows = [
                ("theme", f"Theme       : < {THEMES[c['theme']][0]} >"),
                ("img",   f"Show Image  : [{'x' if c['show_image'] else ' '}]"),
                ("path",  f"Image Path  : {c['image_path']}"),
                ("width", f"Image Width : < {c['image_width']} >"),
                ("badge", f"Show Badge  : [{'x' if c['show_badge'] else ' '}]"),
            ] + [(f"m:{m}", f"Module [{m.upper():6}]: [{'x' if c['modules'].get(m) else ' '}]") for m in mods] + [("save", "[ Save & Exit ]")]
            scr.addstr(1, 2, "marifetch settings (Arrows: move/change, Enter: toggle/edit, S: save, Q: quit)", curses.A_BOLD)
            for i, (_, txt) in enumerate(rows):
                scr.addstr(3 + i, 2, ("> " if i == idx else "  ") + txt, curses.A_REVERSE if i == idx else 0)
            ch = scr.getch()
            k = rows[idx][0]
            if ch in (ord('q'), 27): return False
            if ch in (ord('s'), ord('S')): break
            if ch in (curses.KEY_UP, ord('k')): idx = (idx - 1) % len(rows)
            if ch in (curses.KEY_DOWN, ord('j')): idx = (idx + 1) % len(rows)
            if ch in (curses.KEY_LEFT, curses.KEY_RIGHT, 10, 13, ord(' ')):
                d = -1 if ch == curses.KEY_LEFT else 1
                if k == "theme": c["theme"] = keys[(keys.index(c["theme"]) + d) % len(keys)]
                elif k == "img": c["show_image"] = not c["show_image"]
                elif k == "width": c["image_width"] = max(12, min(40, c["image_width"] + d * 2))
                elif k == "badge": c["show_badge"] = not c["show_badge"]
                elif k.startswith("m:"): c["modules"][k[2:]] = not c["modules"].get(k[2:], False)
                elif k == "save": break
                elif k == "path" and ch in (10, 13, ord(' ')):
                    curses.echo(); curses.curs_set(1)
                    scr.addstr(len(rows) + 4, 2, "New path: "); p = scr.getstr().decode().strip()
                    curses.noecho(); curses.curs_set(0)
                    if p: c["image_path"] = os.path.expanduser(p[1:] if p.startswith("~/home/") else p)
        os.makedirs(os.path.dirname(CFG_PATH), exist_ok=True)
        json.dump(c, open(CFG_PATH, "w"), indent=2)
        return True
    return curses.wrapper(draw)
