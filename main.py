import subprocess
import os
from datetime import datetime

# تحديد مسار الملف لتخزين الأهداف اليومية
# المسار التلقائي مسار يمسح تلقائيًا في حال لا تحتاج لحفظ الأهداف 
file_path = os.path.expanduser("~/.cache/daily_goals.log")

def ask_goal():
    prompt_text = "ما هو هدفك لساعة القادمة؟"
    title = "مساعد الإنتاجية"

    # استخدام  Zenity لإظهار نافذة إدخال تدعم العربية بوضوح
    command = [
        "zenity",
        "--entry",
        f"--title={title}",
        f"--text={prompt_text}",
        "--width=400",
    ]

    try:
        output = subprocess.check_output(command, stderr=subprocess.STDOUT, text=True)
        goal = output.strip()

        if goal:
            # تسجيل الهدف في الملف المقترح
            log_path = file_path
            with open(log_path, "a", encoding="utf-8") as f:
                f.write(f"{datetime.now().strftime('%Y-%m-%d %H:%M')}: {goal}\n")

            # إرسال إشعار تأكيدي
            subprocess.run(["notify-send", "تم تحديد الهدف", f"هدفك: {goal}"])

    except subprocess.CalledProcessError:
        # في حال ضغط المستخدم على إلغاء أو أغلق النافذة
        pass
    except Exception as e:
        subprocess.run(["notify-send", "Error", str(e)])


if __name__ == "__main__":
    ask_goal()
