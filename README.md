- in `~/.config/hypr/hyprland.conf` put :
`exec-once = uv run ~/Work/python/daily_goal/main.py`

- in `~/.config/systemd/user/goal-asker.service` put :

```
[Unit]
Description=Ask for daily goal using uv

[Service]
Type=oneshot
# ملاحظة: %h تمثل مجلد الـ (Home) الخاص بك تلقائياً في نظام systemd
ExecStart=%h/.local/bin/uv run %h/Work/python/daily_goal/main.py
# إعدادات البيئة لضمان ظهور واجهة (Fuzzel) على (Wayland)
Environment=WAYLAND_DISPLAY=wayland-1
Environment=DISPLAY=:0
Environment=PATH=/usr/local/bin:/usr/bin:/bin:%h/.local/bin

[Install]
WantedBy=timers.target

```

- and in `~/.config/systemd/user/goal-asker.timer` put :

```
[Unit]
Description=Timer to ask for daily goal at 9:00 AM[Unit]
Description=Run goal tracker every 2 hours

[Timer]
# التشغيل كل ساعتين بعد آخر تفعيل
OnUnitActiveSec=2h
# التشغيل لأول مرة بعد 1 دقيقة من الإقلاع
OnBootSec=1min

[Install]
WantedBy=timers.target
```

- then run :

```
systemctl --user daemon-reload
systemctl --user enable --now goal-asker.timer
```

- Last :

```
sudo pacman -S zenity libnotify
```
