![[Pasted image ٢٠٢٦٠٢٢٨١٧٠٠٥٦.png]]
# منبه المهام الدوري

هو برنامَج خفيف يسألك كل ساعة عما تنوي فعله في الساعة التالية، مصمم ليعمل في بيئة (`Wayland`) باستخدام (`Fuzzel`) لعرض الواجهة، ويستخدم (`Python`) مباشرة للتشغيل.

-  البرنامَج يستخدم `zenity`  لعرض الواجهة و ` libnotify` لعرض الإشعارات ، لذا يمكنك تحميلهُما في `Arch` بواسطة : 
  
``` bash
sudo pacman -S zenity libnotify
```
- لنسخ البرنامَج  و اختباره استخدم :
``` python
git clone git@github.com:BaselCS/goal_tracker.git
cd goal_tracker/
python main.py
```



# مِلَفُ تتبع المهام :
مِلَفّ المهام التلقائي هو `~/.cache/goal_trackers.log` لأنه يُمحى تلقائيًا ، لو تريد يمكنك تعديل ذلك من `main.py` لتعجله في أي مكان تُفضله .

# لتشغيله تلقائيًا كل ساعة و عند تشغيل النظام :
ملاحظة مهمة :
الطريقة تفترض أنك تستخدم `Hyprland` و `systemd` و أن مِلَفّ البرنامَج موجود في `~/Work/python/goal_tracker/main.py` 

- في `~/.config/systemd/user/goal-asker.service` ضع :

``` bash
[Unit]
Description=Run goal tracker every x hours

[Service]
Type=oneshot
# ملاحظة: %h تمثل مجلد الـ (Home) الخاص بك تلقائياً
ExecStart=%h/Work/python/goal_tracker/.venv/bin/python %h/Work/python/goal_tracker/main.py
Environment=WAYLAND_DISPLAY=wayland-1
Environment=DISPLAY=:0
Environment=PATH=/usr/local/bin:/usr/bin:/bin

[Install]
WantedBy=timers.target
```

  

- و في `~/.config/systemd/user/goal-asker.timer` ضع :

``` Bash
[Unit]
Description=Run goal tracker every x hours

[Timer]
# التشغيل كل ساعة بعد آخر تفعيل
OnUnitActiveSec=1h
# التشغيل بعد دقيقة من تشغيل النظام
OnBootSec=1min

[Install]
WantedBy=timers.target
```

  
- لتفعيل المؤقت :

``` bash
systemctl --user daemon-reload
systemctl --user enable --now goal-asker.timer
