import sys
import random
from dataclasses import dataclass
from typing import List

from PyQt6.QtCore import Qt, QTimer, QSize
from PyQt6.QtGui import QPainter, QColor, QPen, QBrush, QIcon
from PyQt6.QtWidgets import (
	QApplication,
	QWidget,
	QMainWindow,
	QPushButton,
	QVBoxLayout,
	QHBoxLayout,
	QLabel,
	QComboBox,
	QMessageBox,
	QFrame,
	QToolButton,
	QButtonGroup,
)


@dataclass
class Ball:
	x: float
	y: float
	radius: int
	color: QColor
	vx: float = 0.0
	vy: float = 0.0

	def assign_random_velocity(self, base_speed: float = 3.0):
		# Rastgele yön; sıfır olmayan hız sağla
		angle = random.uniform(0, 360)
		self.vx = base_speed * random.uniform(0.6, 1.4) * random.choice([-1, 1]) * random.random()
		self.vy = base_speed * random.uniform(0.6, 1.4) * random.choice([-1, 1]) * random.random()
		# Son derece düşük hızlardan kaçın
		if abs(self.vx) < 0.3:
			self.vx = 0.5 * (1 if self.vx >= 0 else -1)
		if abs(self.vy) < 0.3:
			self.vy = 0.5 * (1 if self.vy >= 0 else -1)


class DrawingArea(QWidget):
	def __init__(self):
		super().__init__()
		self.setMinimumSize(600, 400)
		self.setStyleSheet("background:#111; border:1px solid #444; border-radius:6px;")
		self.balls: List[Ball] = []
		self.running: bool = False
		self.speed_factor: float = 1.0
		self.timer = QTimer(self)
		self.timer.setInterval(16)  # ~60 FPS
		self.timer.timeout.connect(self.update_positions)

		# Boyut ve renk seçiciler MainWindow'dan enjekte edilecek
		self.size_selector: QComboBox | None = None
		self.color_selector: QComboBox | None = None
		# Doğrudan seçimler (özel kontroller tarafından kullanılır)
		self.current_radius: int | None = None
		self.current_color: QColor | None = None

	def inject_selectors(self, size_cb: QComboBox | None, color_cb: QComboBox | None):
		self.size_selector = size_cb
		self.color_selector = color_cb

	def set_radius(self, radius: int):
		self.current_radius = radius

	def set_color(self, color: QColor):
		self.current_color = color

	def spawn_random_ball(self, radius: int | None = None, color: QColor | None = None):
		if radius is None:
			radius = self.current_radius if self.current_radius is not None else 30
		if color is None:
			if self.current_color is not None:
				color = self.current_color
			elif self.color_selector is not None:
				color = self._color_from_label(self.color_selector.currentText())
			else:
				color = QColor("#3498db")
		w = max(self.width(), radius * 2 + 2)
		h = max(self.height(), radius * 2 + 2)
		x = random.uniform(radius, max(radius, w - radius))
		y = random.uniform(radius, max(radius, h - radius))
		ball = Ball(x=x, y=y, radius=radius, color=color)
		if self.running:
			ball.assign_random_velocity()
		self.balls.append(ball)
		self.update()

	def paintEvent(self, event):
		painter = QPainter(self)
		painter.setRenderHint(QPainter.RenderHint.Antialiasing, True)
		for ball in self.balls:
			# Topun etrafında net bir katman oluşturmak için siyah bir ana hat çiz
			painter.setPen(QPen(QColor("#000"), 3))
			painter.setBrush(QBrush(ball.color))
			painter.drawEllipse(int(ball.x - ball.radius), int(ball.y - ball.radius), ball.radius * 2, ball.radius * 2)

	def mousePressEvent(self, event):
		# Devre dışı: Top oluşturma artık boyut ikonu basışıyla gerçekleşir
		return

	def start(self):
		if not self.running:
			# Durağan toplara rastgele hızlar ata
			for b in self.balls:
				if b.vx == 0 and b.vy == 0:
					b.assign_random_velocity()
			self.running = True
			self.timer.start()

	def stop(self):
		if self.running:
			self.running = False
			self.timer.stop()

	def reset(self):
		self.stop()
		self.balls.clear()
		self.speed_factor = 1.0
		self.update()

	def speed_up(self):
		if not self.balls:
			return
		self.speed_factor *= 1.2
		for b in self.balls:
			b.vx *= 1.2
			b.vy *= 1.2

	def update_positions(self):
		if not self.running:
			return
		w = self.width()
		h = self.height()
		for b in self.balls:
			b.x += b.vx
			b.y += b.vy
			# Kenarlardan sekme
			if b.x - b.radius <= 0:
				b.x = b.radius
				b.vx = abs(b.vx)
			elif b.x + b.radius >= w:
				b.x = w - b.radius
				b.vx = -abs(b.vx)
			if b.y - b.radius <= 0:
				b.y = b.radius
				b.vy = abs(b.vy)
			elif b.y + b.radius >= h:
				b.y = h - b.radius
				b.vy = -abs(b.vy)
		self.update()

	@staticmethod
	def _radius_from_size_label(label: str) -> int:
		mapping = {"Küçük": 15, "Orta": 30, "Büyük": 45}
		return mapping.get(label, 30)

	@staticmethod
	def _color_from_label(label: str) -> QColor:
		mapping = {
			"Kırmızı": QColor("#e74c3c"),
			"Mavi": QColor("#3498db"),
			"Sarı": QColor("#f1c40f"),
		}
		return mapping.get(label, QColor("#3498db"))


class MainWindow(QMainWindow):
	def __init__(self):
		super().__init__()
		self.setWindowTitle("Animasyonlu Çizim Ekranı - Toplar")
		self.setStyleSheet("""
			QMainWindow { background: #202225; }
			QLabel { color: #ddd; font-size: 13px; }
			QPushButton { background: #2d3436; color: #ecf0f1; border:1px solid #444; padding:6px 14px; border-radius:4px; }
			QPushButton:hover { background:#3b4042; }
			QPushButton:pressed { background:#4b5254; }
			QComboBox { background:#2d3436; color:#ecf0f1; border:1px solid #444; padding:4px; }

			/* Boyut daire butonları - seçim halkası yok */
			QFrame#sizeFrame QToolButton { background: transparent; border: none; padding: 0; }
			QFrame#sizeFrame QToolButton:hover { border: none; }
			QFrame#sizeFrame QToolButton:checked { border: none; background: transparent; }
			QFrame#sizeFrame QToolButton:focus { border: none; }

			/* Renk butonları */
			QFrame#colorFrame QToolButton { border:1px solid #777; border-radius:4px; }
			QFrame#colorFrame QToolButton:hover { border-color: #aaa; }
			QFrame#colorFrame QToolButton:checked { border:2px solid #ffffff; }
		""")

		central = QWidget()
		self.setCentralWidget(central)

		self.drawing_area = DrawingArea()

		# Kontroller düzeni (alt çubuk)
		controls_layout = QHBoxLayout()
		controls_layout.setContentsMargins(6, 6, 6, 6)
		controls_layout.setSpacing(18)

		# Boyut ve renk kontrolleri özel butonlar olacak (metin yok)
		self.drawing_area.inject_selectors(None, None)

		# Top resmi butonları oluştur
		def make_ball_icon(diameter: int, color_hex: str = "#bbbbbb"):
			from PyQt6.QtGui import QPixmap
			pm = QPixmap(diameter, diameter)
			pm.fill(Qt.GlobalColor.transparent)
			p = QPainter(pm)
			p.setRenderHint(QPainter.RenderHint.Antialiasing, True)
			p.setPen(QPen(Qt.PenStyle.NoPen))
			p.setBrush(QBrush(QColor(color_hex)))
			p.drawEllipse(0, 0, diameter, diameter)
			p.end()
			return QIcon(pm)

		def make_ball_button(diameter: int) -> QToolButton:
			btn = QToolButton()
			btn.setCheckable(True)
			# Görsel olarak farklı boyutları oluşturmak için verilen çapı kullan
			btn.setIconSize(QSize(diameter, diameter))
			btn.setIcon(make_ball_icon(diameter))
			btn.setFixedSize(40, 40)
			return btn

		# Küçük/Orta/Büyük önceki yarıçaplara eşlendi 15/30/45 (sadece ikonlar)
		small_btn = make_ball_button(10)
		medium_btn = make_ball_button(20)
		large_btn = make_ball_button(30)

		# Boyut seçimini tekil yap ve yarıçaplara eşle
		size_group = QButtonGroup(self)
		size_group.setExclusive(True)
		size_group.addButton(small_btn, 15)
		size_group.addButton(medium_btn, 30)
		size_group.addButton(large_btn, 45)
		def on_size_selected(radius: int):
			self.drawing_area.set_radius(radius)
			self.drawing_area.spawn_random_ball(radius=radius)
		size_group.idClicked.connect(on_size_selected)

		# Speed Up butonu gibi standart metin butonları
		start_btn = QPushButton("Start")
		stop_btn = QPushButton("Stop")
		reset_btn = QPushButton("Reset")
		speed_btn = QPushButton("Speed Up")
		start_btn.clicked.connect(self.drawing_area.start)
		stop_btn.clicked.connect(self.drawing_area.stop)
		reset_btn.clicked.connect(self.drawing_area.reset)
		speed_btn.clicked.connect(self.drawing_area.speed_up)

		info_label = QLabel("Boyut ikonuna basınca rastgele top eklenir.")

		# Seçicileri görsel olarak grupla (sağda tut)
		selector_frame = QFrame()
		selector_layout = QHBoxLayout(selector_frame)
		selector_layout.setContentsMargins(0, 0, 0, 0)

		# Boyut bölümü: sadece ortalanmış daireler
		size_frame = QFrame()
		size_frame.setObjectName("sizeFrame")
		size_layout = QHBoxLayout(size_frame)
		size_layout.setContentsMargins(0, 0, 0, 0)
		size_layout.setSpacing(8)
		size_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
		size_layout.addWidget(small_btn)
		size_layout.addWidget(medium_btn)
		size_layout.addWidget(large_btn)
		selector_layout.addWidget(size_frame)
		selector_layout.addSpacing(12)
		selector_layout.addWidget(QLabel("Color:"))

		# Renk kare butonları (Kırmızı, Mavi, Sarı)
		def make_color_button(color_hex: str, tooltip: str) -> QToolButton:
			btn = QToolButton()
			btn.setCheckable(True)
			btn.setFixedSize(24, 24)
			btn.setToolTip(tooltip)
			btn.setStyleSheet(f"QToolButton {{ background:{color_hex}; }}")
			return btn

		red_btn = make_color_button("#e74c3c", "Red")
		blue_btn = make_color_button("#3498db", "Blue")
		yellow_btn = make_color_button("#f1c40f", "Yellow")

		# Stil için renk bölümü konteyneri
		color_frame = QFrame()
		color_frame.setObjectName("colorFrame")
		color_layout = QHBoxLayout(color_frame)
		color_layout.setContentsMargins(0, 0, 0, 0)
		color_layout.setSpacing(6)
		color_layout.addWidget(red_btn)
		color_layout.addWidget(blue_btn)
		color_layout.addWidget(yellow_btn)
		selector_layout.addWidget(color_frame)

		# Tekil renk seçimi ve eşleme
		color_group = QButtonGroup(self)
		color_group.setExclusive(True)
		color_group.addButton(red_btn, 1)
		color_group.addButton(blue_btn, 2)
		color_group.addButton(yellow_btn, 3)
		color_map = {1: QColor("#e74c3c"), 2: QColor("#3498db"), 3: QColor("#f1c40f")}
		color_group.idClicked.connect(lambda i: self.drawing_area.set_color(color_map[i]))

		# Standart butonlarla alt kontrol çubuğunu birleştir
		controls_layout.addWidget(start_btn)
		controls_layout.addWidget(stop_btn)
		controls_layout.addWidget(reset_btn)
		controls_layout.addSpacing(12)
		controls_layout.addWidget(speed_btn)
		controls_layout.addStretch(1)
		controls_layout.addWidget(selector_frame)
		controls_layout.addSpacing(8)
		controls_layout.addWidget(info_label)

		root_layout = QVBoxLayout(central)
		root_layout.setContentsMargins(10, 10, 10, 10)
		root_layout.setSpacing(10)
		# Önce çizim alanı, sonra altta kontroller
		root_layout.addWidget(self.drawing_area, 1)
		root_layout.addLayout(controls_layout)

		# Netlik için varsayılan seçimleri ayarla
		medium_btn.setChecked(True)
		self.drawing_area.set_radius(30)
		blue_btn.setChecked(True)
		self.drawing_area.set_color(QColor("#3498db"))

	def _show_initial_hint(self):
		QMessageBox.information(self, "Bilgi", "Top eklemek için çizim alanına sol tıklayın. Start ile hareket başlar, Stop ile durur, Reset ile temizlenir, Speed Up hızlandırır.")


def main():
	app = QApplication(sys.argv)
	win = MainWindow()
	win.resize(900, 600)
	win.show()
	sys.exit(app.exec())


if __name__ == "__main__":
	main()

