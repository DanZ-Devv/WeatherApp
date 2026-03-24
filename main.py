import sys
import requests
from PyQt5.QtWidgets import (QApplication, QWidget, QLabel, QLineEdit,
                             QPushButton, QVBoxLayout, QMessageBox)
from PyQt5.QtCore import Qt

class WeatherApp(QWidget):
    def __init__(self):
        super().__init__()
        self.weather_data = None
        self.city_label = QLabel("Enter City name: ", self)
        self.city_input = QLineEdit(self)
        self.weather_button = QPushButton("Get Weather", self)
        self.more_info_button = QPushButton("More Information", self)
        self.emoji = QLabel(self)
        self.temperature = QLabel(self)
        self.description = QLabel(self)
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Weather App")
        self.setMinimumSize(500, 600)

        # Vertical widget layout
        layout = QVBoxLayout()
        layout.addWidget(self.city_label)
        layout.addWidget(self.city_input)
        layout.addWidget(self.weather_button)
        layout.addWidget(self.temperature)
        layout.addWidget(self.emoji)
        layout.addWidget(self.description)
        layout.addWidget(self.more_info_button)
        layout.setSpacing(10)
        layout.setContentsMargins(20, 20, 20, 20)
        self.setLayout(layout)

        # Alignments
        for widget in [self.city_label, self.city_input, self.temperature, self.emoji, self.description]:
            widget.setAlignment(Qt.AlignCenter)

        self.apply_styles()
        self.weather_button.clicked.connect(self.get_weather)
        self.more_info_button.clicked.connect(self.display_more_info)
        self.city_input.returnPressed.connect(self.get_weather) # pressing enter/return will get weather

    @staticmethod
    def label_style(font_size = 40, italic = False, bold = False, font_family = "Calibri", color = None):
        style = f"font-family: {font_family}; font-size: {font_size}px; color: {color}; background: transparent;"
        if italic:
            style += "font-style: italic;"
        if bold:
            style += "font-weight: bold;"
        return style

    @staticmethod
    def button_style(font_size=30, bold=True, font_family="Calibri", bg_color=None):
        style = f"font-family: {font_family}; font-size: {font_size}px; background: transparent;"
        if bold:
            style += " font-weight: bold;"
        if bg_color:
            style += f" background-color: {bg_color};"
        return style

    def apply_styles(self):
        self.city_label.setStyleSheet(self.label_style(italic=True))
        self.city_input.setStyleSheet(self.label_style())
        self.weather_button.setStyleSheet(self.button_style(30, True, bg_color="#D6EAF8"))
        self.more_info_button.setStyleSheet(self.button_style(30, True, bg_color="#FDEDEC"))
        self.temperature.setStyleSheet(self.label_style(75))
        self.emoji.setStyleSheet(self.label_style(100, font_family="Segoe UI Emoji"))
        self.description.setStyleSheet(self.label_style(50))

    def get_weather(self):
        api_key = "YOUR KEY HERE"   # Insert your API key here
        city = self.city_input.text()   # gets text of city input
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"

        try:
            response = requests.get(url)
            response.raise_for_status()
            data = response.json()

            if data["cod"] == 200: # successful request
                self.weather_data = data
                self.display_weather(data)

        except requests.exceptions.HTTPError as http_error:
            HTTP_ERROR_MESSAGES = { # dictionary of possible http errors
                400: "Bad request\nPlease check your input",
                401: "Unauthorized\nInvalid API key",
                403: "Access denied",
                404: "City not found\nPlease check your input",
                500: "Internal server error\nPlease try again later",
                502: "Bad Gateway\nInvalid response from server",
                503: "Service unavailable\nServer is down",
                504: "Gateway timeout\nNo response from server"
            }
            status = response.status_code
            msg = HTTP_ERROR_MESSAGES.get(status, f"HTTP error occurred\n{http_error}") # get the error msg
            self.display_error(msg)

    def display_error(self, message):
        self.temperature.setStyleSheet(self.label_style(30))
        self.temperature.setText(message)
        self.emoji.clear()
        self.description.clear()

    def display_weather(self, data):
        self.temperature.setStyleSheet(self.label_style(75))
        t_celsius = data["main"]["temp"] - 273.15
        weather_id = data["weather"][0]["id"]
        is_day = data["weather"][0]["icon"].endswith("d")
        weather_desc = data["weather"][0]["description"]

        self.temperature.setText(f"{t_celsius:.0f}°C")  # no decimals
        self.emoji.setText(self.get_weather_emoji(weather_id, is_day))
        self.description.setText(weather_desc)

        # Apply gradient background and temperature styling
        gradient = self.get_weather_gradient(weather_id, is_day)
        self.setStyleSheet(f"background: {gradient};")

    def display_more_info(self):
        if self.weather_data is None: return    # does nothing if no city is entered

        data = self.weather_data
        humidity = data["main"]["humidity"]
        pressure = data["main"]["pressure"]
        visibility = data["visibility"]
        wind_speed = data["wind"]["speed"]
        time = data["dt"]

        popup = QMessageBox(self)
        popup.setWindowTitle("Weather Details")
        popup.setText(f"Time: {time}\n"
                      f"Humidity: {humidity}%\n"
                      f"Pressure: {pressure} hPa\n"
                      f"Visibility: {visibility:.0f} m\n"
                      f"Wind Speed: {wind_speed} m/s")
        popup.setStyleSheet("font-size: 22px;")
        popup.exec_()

    @staticmethod
    def get_weather_emoji(weather_id, is_day):
        if 200 <= weather_id <= 232: return "⛈️"
        elif 300 <= weather_id <= 321:
            if is_day: return "🌦️"
            return "🌧️🌙"
        elif 500 <= weather_id <= 531: return "🌧️"
        elif 600 <= weather_id <= 622:
            if is_day: return "❄️"
            return "❄️🌙"
        elif 701 <= weather_id <= 741: return "🌫️"
        elif weather_id == 762: return "🌋"
        elif weather_id == 771: return "💨"
        elif weather_id == 781: return "🌪️"
        elif weather_id == 800:
            if is_day: return "☀️"
            return "🌙"
        elif 801 <= weather_id <= 804:
            if is_day: return "☁️"
            return "☁️🌙"
        else: return ""

    @staticmethod
    def get_weather_gradient(weather_id, is_day):
        WEATHER_GRADIENTS = {
            "clear_day": "qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 hsla(50,80%,75%,1), stop:1 hsla(30,80%,60%,1))",
            "clear_night": "qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 hsla(230,70%,40%,0.8), stop:1 hsla(275,80%,20%,0.9))",
            "clouds": "qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 hsla(180,20%,50%,0.7), stop:1 hsla(200,25%,50%,0.7))",
            "rain": "qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 hsla(170,35%,60%,0.85), stop:1 hsla(210,40%,60%,0.85))",
            "thunderstorm": "qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 hsla(60,90%,90%,0.9), stop:0.4 hsla(230, 50%, 50%, 0.8), stop:1 hsla(280,55%,20%,0.9))",
            "snow": "qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 hsla(190,60%,95%,0.9), stop:1 hsla(205,70%,90%,0.9))",
            "mist": "qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 hsla(200,15%,75%,230), stop:0.5 hsla(195,20%,65%,220), stop:1 hsla(190,25%,55%,210))"
        }
        if 200 <= weather_id <= 232:
            return WEATHER_GRADIENTS["thunderstorm"]
        elif 300 <= weather_id <= 531:
            return WEATHER_GRADIENTS["rain"]
        elif 600 <= weather_id <= 622:
            return WEATHER_GRADIENTS["snow"]
        elif 701 <= weather_id <= 741:
            return WEATHER_GRADIENTS["mist"]
        elif weather_id == 800:
            return WEATHER_GRADIENTS["clear_day"] if is_day else WEATHER_GRADIENTS["clear_night"]
        elif 801 <= weather_id <= 804:
            return WEATHER_GRADIENTS["clouds"]
        else: return None

def main():
    app = QApplication(sys.argv)
    weather_app = WeatherApp()
    weather_app.show()
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()