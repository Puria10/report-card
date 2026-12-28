#make by Puria Baharlou
# برنامه ثبت نمرات دانشجویان

def grade(average):
    # تعیین نمره حرفی بر اساس میانگین
    if average >= 17:
        return "A"
    elif average >= 14:
        return "B"
    elif average >= 10:
        return "C"
    else:
        return "F"


def is_valid_name(text):
    # بررسی معتبر بودن نام دانشجو
    text = text.strip()
    if text == "":
        return False
    if text.replace(" ", "").isalpha():
        return True

    return False


def read_score(prompt):
    # دریافت نمره معتبر بین صفر تا بیست
    while True:
        text = input(prompt).strip()
        if text.isdecimal():
            score = int(text)
            if score >= 0 and score <= 20:
                return score
        print("Please enter a whole number between 0 and 20.")


def print_report(report):
    # چاپ گزارش دانشجویان
    print("Name | Average | Grade")
    print(report)


def main():
    # مقداردهی اولیه متغیرها
    student_count = 0
    total_score = 0
    passed_count = 0
    a_count = 0
    b_count = 0
    c_count = 0
    f_count = 0
    best_avg = -1
    best_name = ""
    report = ""

    # دریافت اطلاعات دانشجویان
    while True:
        name = input("Student name or End:").strip()
        if name.lower() == "end":
            break
        if not is_valid_name(name):
            print("Use letters and spaces only.")
            continue

        name = name.title()

        # دریافت سه نمره دانشجو
        s1 = read_score("Score 1 (0-20):")
        s2 = read_score("Score 2 (0-20):")
        s3 = read_score("Score 3 (0-20):")

        # محاسبه میانگین دانشجو
        average = round((s1 + s2 + s3) / 3, 2)

        # بررسی بهترین دانشجو
        if average > best_avg:
            best_avg = average
            best_name = name

        # تعیین نمره حرفی
        letter = grade(average)

        # شمارش تعداد هر نمره حرفی
        if letter == "A":
            a_count += 1
        elif letter == "B":
            b_count += 1
        elif letter == "C":
            c_count += 1
        elif letter == "F":
            f_count += 1

        # به‌روزرسانی آمار کلاس
        student_count += 1
        total_score += s1 + s2 + s3

        if average >= 10:
            passed_count += 1

        # اضافه کردن اطلاعات دانشجو به گزارش
        report += f"{name[:16]:<16} | {average:>6.2f} | {letter}\n"

    # بررسی خالی بودن لیست دانشجویان
    if student_count == 0:
        print("No students were recorded.")
    else:
        # محاسبه میانگین کل کلاس
        class_average = round(total_score / (3 * student_count), 2)

        # نمایش گزارش و آمار نهایی
        print_report(report)
        print(f"Class average: {class_average:.2f}")
        print(f"Best student: {best_name} ({best_avg:.2f})")
        print(f"Total students: {student_count}")
        print(f"Passed students: {passed_count}")
        print(f"A/B/C/F: {a_count} / {b_count} / {c_count} / {f_count}")


# اجرای برنامه
main()
```