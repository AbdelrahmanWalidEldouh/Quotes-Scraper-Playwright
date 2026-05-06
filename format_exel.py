import pandas as pd
from openpyxl.styles import Alignment, Font, PatternFill


def format_csv_to_excel():
    print("جاري قراءة ملف الـ CSV...")
    # قراءة ملف الـ CSV الذي استخرجناه
    df = pd.read_csv("all_quotes.csv")

    print("جاري إنشاء وتنسيق ملف الإكسيل...")
    # إنشاء ملف إكسيل جديد
    with pd.ExcelWriter("all_quotes_formatted.xlsx", engine="openpyxl") as writer:
        df.to_excel(writer, index=False, sheet_name="Quotes")

        # الدخول على ورقة العمل لتعديل التنسيق
        worksheet = writer.sheets["Quotes"]

        # 1. توسيع الأعمدة
        worksheet.column_dimensions["A"].width = 80  # عمود المقولات
        worksheet.column_dimensions["B"].width = 25  # عمود المؤلفين

        # 2. تلوين وتنسيق العناوين (الهيدر)
        header_font = Font(bold=True, color="FFFFFF")
        header_fill = PatternFill(
            start_color="4F81BD", end_color="4F81BD", fill_type="solid"
        )
        for cell in worksheet[1]:
            cell.font = header_font
            cell.fill = header_fill
            cell.alignment = Alignment(horizontal="center", vertical="center")

        # 3. تفعيل التفاف النص (Text Wrap) لكل البيانات عشان الكلام يظهر كامل
        for row in worksheet.iter_rows(
            min_row=2, max_row=worksheet.max_row, min_col=1, max_col=2
        ):
            for cell in row:
                cell.alignment = Alignment(wrap_text=True, vertical="top")

    print("تم بنجاح! تفقد المجلد الخاص بك، ستجد ملف all_quotes_formatted.xlsx جاهزاً.")


if __name__ == "__main__":
    format_csv_to_excel()
