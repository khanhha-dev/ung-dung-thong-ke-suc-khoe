import sys
from PyQt6.QtWidgets import QApplication, QWidget, QMessageBox
from PyQt6 import uic

class HealthApp(QWidget):
    def __init__(self):
        super().__init__()
        uic.loadUi("giaodienthongkesuckhoe.ui", self)
        self.setWindowTitle("Thống kê sức khỏe")

        # Gán sự kiện nút
        self.calcBtn.clicked.connect(self.calculate)
        self.clearBtn.clicked.connect(self.clear_all)

    def calculate(self):
        try:
            weight = float(self.weightInput.text())
            height = float(self.heightInput.text()) / 100
            age = int(self.ageInput.text())
            gender = self.genderInput.currentText()
            activity = self.activityInput.currentText()
        except ValueError:
            QMessageBox.warning(self, "Lỗi", "Vui lòng nhập đầy đủ và đúng định dạng số.")
            return

        # --- Tính toán BMI ---
        bmi = weight / (height ** 2)
        if bmi < 18.5:
            bmi_status = "Thiếu cân"
        elif 18.5 <= bmi < 25:
            bmi_status = "Bình thường"
        elif 25 <= bmi < 30:
            bmi_status = "Thừa cân"
        else:
            bmi_status = "Béo phì"

        # --- BMR ---
        if gender == "Nam":
            bmr = 10 * weight + 6.25 * (height * 100) - 5 * age + 5
        else:
            bmr = 10 * weight + 6.25 * (height * 100) - 5 * age - 161

        # --- Hệ số vận động ---
        activity_factor = {
            "Ít vận động": 1.2,
            "Vận động nhẹ (1-2 buổi/tuần)": 1.375,
            "Vận động vừa (3-5 buổi/tuần)": 1.55,
            "Vận động nhiều (6-7 buổi/tuần)": 1.725,
            "Vận động rất nhiều (lao động nặng)": 1.9
        }.get(activity, 1.2)

        tdee = bmr * activity_factor

        advice = f"""
👉 Chỉ số BMI: {bmi:.1f} ({bmi_status})
👉 BMR: {bmr:.0f} kcal/ngày
👉 TDEE: {tdee:.0f} kcal/ngày

🍎 Duy trì cân nặng: ~ {tdee:.0f} kcal/ngày
🥗 Giảm cân nhẹ: {tdee-500:.0f} kcal/ngày
🍞 Tăng cân nhẹ: {tdee+500:.0f} kcal/ngày

⚠️ Lưu ý: Đây chỉ là ước tính, nên hỏi ý kiến bác sĩ khi cần.
        """

        self.resultText.setPlainText(advice.strip())

    def clear_all(self):
        self.weightInput.clear()
        self.heightInput.clear()
        self.ageInput.clear()
        self.resultText.clear()
        self.genderInput.setCurrentIndex(0)
        self.activityInput.setCurrentIndex(0)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = HealthApp()
    window.show()
    sys.exit(app.exec())
