import subprocess
import os
from datetime import datetime


def ask_goal():
    # النص العربي العادي، Zenity سيتكفل بالباقي
    prompt_text = "ما هو هدفك للساعتين القادمة؟"
    title = "مساعد الإنتاجية"

    # استخدام Zenity لإظهار نافذة إدخال تدعم العربية بوضوح
    command = [
        "zenity",
        "--entry",
        f"--title={title}",
        f"--text={prompt_text}",
        "--width=400",
    ]

    try:
        # تشغيل العملية والحصول على المخرجات
        output = subprocess.check_output(command, stderr=subprocess.STDOUT, text=True)
        goal = output.strip()

        if goal:
            # تسجيل الهدف في ملفك المعتاد
            log_path = os.path.expanduser("~/.cache/daily_goals.log")
            with open(log_path, "a", encoding="utf-8") as f:
                f.write(f"{datetime.now().strftime('%Y-%m-%d %H:%M')}: {goal}\n")

            # إرسال إشعار تأكيدي
            subprocess.run(["notify-send", "تم تحديد الهدف", f"هدفك: {goal}"])

    except subprocess.CalledProcessError:
        # في حال ضغط المستخدم على Cancel أو أغلق النافذة
        pass
    except Exception as e:
        subprocess.run(["notify-send", "Error", str(e)])


if __name__ == "__main__":
    ask_goal()
