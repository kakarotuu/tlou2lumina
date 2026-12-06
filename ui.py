import os
import shlex
import shutil
import subprocess
import sys
import zipfile
import ctypes
from pathlib import Path

from PySide6.QtCore import Qt, QPropertyAnimation, QEasingCurve, QEvent, Property, QRectF, Signal, QObject, QSize, QTimer, QBuffer, QIODevice
from PySide6.QtGui import QPainter, QColor, QPen, QLinearGradient, QPixmap, QPainterPath, QIcon, QPalette, QImage
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QHBoxLayout, QVBoxLayout, QLabel, QPushButton,
    QCheckBox, QFrame, QLineEdit, QFileDialog, QSizePolicy,
    QDialog, QTextEdit, QWidget, QScrollArea,
)
from ui_lumina import Ui_MainWindow
import backend


GLASS_BUTTON_STYLE = """
QPushButton {
    color: rgba(255,255,255,225);
    background-color: rgba(255,255,255,16);
    border: 1px solid rgba(255,255,255,55);
    border-radius: 8px;
    padding: 3px 8px;
}
QPushButton:hover { background-color: rgba(255,255,255,30); }
QPushButton:pressed { background-color: rgba(255,255,255,42); }
"""
GLASS_FRAME_STYLE = "QFrame {background-color:qlineargradient(x1:0,y1:0,x2:1,y2:1,stop:0 rgba(0,0,0,175),stop:1 rgba(0,0,0,95));border:1px solid rgba(255,255,255,48);border-radius:14px;}"


class LiquidGlassDialog(QDialog):
    def __init__(self, title, parent=None, font=None):
        super().__init__(parent)
        self.setWindowTitle(title)
        self.setWindowFlags(Qt.WindowType.Dialog | Qt.WindowType.FramelessWindowHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setStyleSheet("QDialog {background:transparent;} QLabel {color:rgba(255,255,255,230);background:transparent;} " + GLASS_BUTTON_STYLE)
        if font:
            self.setFont(font)
        root = QVBoxLayout(self); root.setContentsMargins(0, 0, 0, 0); root.setSpacing(0)
        self.shell = QFrame(self); self.shell.setObjectName("GlassDialogShell")
        self.shell.setStyleSheet("QFrame#GlassDialogShell {background-color:qlineargradient(x1:0,y1:0,x2:1,y2:1,stop:0 rgba(0,0,0,252),stop:1 rgba(0,0,0,245));border:1px solid rgba(255,255,255,60);border-radius:14px;}")
        shell_layout = QVBoxLayout(self.shell); shell_layout.setContentsMargins(5, 5, 5, 5); shell_layout.setSpacing(5)
        self.top_bar = QFrame(self.shell); self.top_bar.setObjectName("DialogTopBar"); self.top_bar.setFixedHeight(36)
        self.top_bar.setStyleSheet("QFrame#DialogTopBar {background-color:qlineargradient(x1:0,y1:0,x2:1,y2:1,stop:0 rgba(0,0,0,170),stop:0.5 rgba(0,0,0,60),stop:1 rgba(0,0,0,170));border:1px solid rgba(255,255,255,45);border-radius:12px;}")
        bar_layout = QHBoxLayout(self.top_bar); bar_layout.setContentsMargins(12, 2, 6, 2)
        self.title_label = QLabel(title, self.top_bar); self.title_label.setFont(self.font()); self.title_label.setStyleSheet("color:rgba(255,255,255,230);background:transparent;font-weight:600;")
        close_button = QPushButton("×", self.top_bar); close_button.setFixedSize(26, 26); close_button.setFont(self.font()); close_button.setCursor(Qt.CursorShape.PointingHandCursor)
        close_button.setStyleSheet("QPushButton {color:rgba(255,255,255,220);background:rgba(255,255,255,12);border:1px solid rgba(255,255,255,40);border-radius:7px;padding:0px;} QPushButton:hover {background:rgba(255,255,255,32);}")
        close_button.clicked.connect(self.reject)
        bar_layout.addWidget(self.title_label); bar_layout.addStretch(); bar_layout.addWidget(close_button)
        self.content = QWidget(self.shell); self.content.setStyleSheet("background:transparent;")
        self.content_layout = QVBoxLayout(self.content); self.content_layout.setContentsMargins(14, 12, 14, 14); self.content_layout.setSpacing(10)
        shell_layout.addWidget(self.top_bar); shell_layout.addWidget(self.content, 1); root.addWidget(self.shell)
        self.top_bar.mousePressEvent = self._start_drag
        self.title_label.mousePressEvent = self._start_drag

    def _start_drag(self, event):
        if event.button() == Qt.MouseButton.LeftButton and self.windowHandle():
            self.windowHandle().startSystemMove()


class LiquidMessageDialog(LiquidGlassDialog):
    def __init__(self, title, message, hint="", parent=None, font=None, confirm=False):
        super().__init__(title, parent, font)
        self.setModal(True)
        self.setMinimumWidth(380)
        body = QLabel(message); body.setWordWrap(True); body.setFont(self.font())
        layout = self.content_layout
        layout.addWidget(body)
        if hint:
            note = QLabel(hint); note.setWordWrap(True); note.setFont(self.font())
            hint_font = self.font(); hint_font.setPointSizeF(max(7.5, hint_font.pointSizeF() - 1.5)); note.setFont(hint_font)
            note.setStyleSheet("color:rgba(220,225,232,145);background:transparent;")
            layout.addWidget(note)
        buttons = QHBoxLayout(); buttons.addStretch()
        if confirm:
            cancel = QPushButton("Cancel"); cancel.setFont(self.font()); cancel.setMinimumWidth(76)
            cancel.clicked.connect(self.reject); buttons.addWidget(cancel)
        self.accept_button = QPushButton("Confirm" if confirm else "OK")
        self.accept_button.setFont(self.font()); self.accept_button.setMinimumWidth(76)
        self.accept_button.clicked.connect(self.accept); buttons.addWidget(self.accept_button)
        layout.addLayout(buttons)


class ModMetadataDialog(LiquidGlassDialog):
    def __init__(self, source_path, parent=None, font=None):
        super().__init__("Add mod to library", parent, font)
        self.source_path = Path(source_path)
        self.image_bytes = None
        self.image_suffix = None
        self.setModal(True)
        self.resize(540, 610)
        self.setMinimumSize(420, 500)
        self.setStyleSheet(self.styleSheet() + " QLineEdit, QTextEdit {color:rgba(255,255,255,230);background-color:rgba(255,255,255,12);border:1px solid rgba(255,255,255,45);border-radius:8px;padding:7px;}")
        QApplication.instance().installEventFilter(self)
        values = backend.readModPackage(self.source_path)
        self.image_bytes = values["image_bytes"]
        self.image_suffix = values["image_suffix"]
        outer = self.content_layout
        card = QFrame(self.content); card.setStyleSheet(GLASS_FRAME_STYLE)
        card_layout = QVBoxLayout(card); card_layout.setContentsMargins(16, 14, 16, 16); card_layout.setSpacing(9)
        heading = QLabel("Mod details"); heading.setFont(self.font()); heading.setStyleSheet("font-weight:600;color:white;background:transparent;border:none;outline:none;padding:0px;")
        card_layout.addWidget(heading)
        placeholder_palette = self.palette()
        placeholder_palette.setColor(QPalette.ColorRole.PlaceholderText, QColor(190, 195, 205, 145))
        self.title_edit = QLineEdit(values["Title"]); self.title_edit.setFont(self.font()); self.title_edit.setPlaceholderText("Title"); self.title_edit.setPalette(placeholder_palette); card_layout.addWidget(self.title_edit)
        self.description_edit = QTextEdit(); self.description_edit.setFont(self.font()); self.description_edit.setPlainText(values["Description"]); self.description_edit.setPlaceholderText("Description"); self.description_edit.setPalette(placeholder_palette); self.description_edit.setMinimumHeight(90); card_layout.addWidget(self.description_edit)
        self.image_button = QPushButton("+")
        self.image_button.setFont(self.font()); self.image_button.setMinimumSize(240, 190); self.image_button.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        self.image_button.setStyleSheet("QPushButton {color:rgba(255,255,255,215);font-size:36px;font-weight:700;background:rgba(0,0,0,60);border:1px solid rgba(255,255,255,55);border-radius:12px;} QPushButton:hover {background:rgba(255,255,255,12);}")
        self.image_button.clicked.connect(self.choose_image)
        card_layout.addWidget(self.image_button, 1)
        outer.addWidget(card, 1)
        buttons = QHBoxLayout(); buttons.addStretch()
        cancel = QPushButton("Cancel"); cancel.setFont(self.font()); cancel.clicked.connect(self.reject)
        save = QPushButton("Save"); save.setFont(self.font()); save.clicked.connect(self.accept)
        buttons.addWidget(cancel); buttons.addWidget(save); outer.addLayout(buttons)
        self._refresh_image_button()

    def choose_image(self):
        selected, _ = QFileDialog.getOpenFileName(self, "Choose mod image", "", "Images (*.png *.jpg *.jpeg *.webp)")
        if not selected:
            return
        path = Path(selected); data = path.read_bytes()
        pixmap = QPixmap()
        if not pixmap.loadFromData(data):
            LiquidMessageDialog("Invalid image", "The selected file could not be opened as an image.", parent=self, font=self.font()).exec()
            return
        self.image_bytes = data; self.image_suffix = path.suffix.lower()
        self._refresh_image_button()

    def done(self, result):
        app = QApplication.instance()
        if app:
            app.removeEventFilter(self)
        super().done(result)

    def eventFilter(self, watched, event):
        if (event.type() == QEvent.Type.KeyPress
                and event.key() == Qt.Key.Key_V
                and event.modifiers() & Qt.KeyboardModifier.ControlModifier
                and self.isActiveWindow()):
            focus = QApplication.focusWidget()
            if focus is not self.title_edit and focus is not self.description_edit:
                clipboard = QApplication.clipboard()
                image = clipboard.image()
                if image.isNull() and clipboard.mimeData().hasImage():
                    image_data = clipboard.mimeData().imageData()
                    if isinstance(image_data, QPixmap):
                        image = image_data.toImage()
                    elif isinstance(image_data, QImage):
                        image = image_data
                if not image.isNull():
                    buffer = QBuffer()
                    buffer.open(QIODevice.OpenModeFlag.WriteOnly)
                    if image.save(buffer, "PNG"):
                        self.image_bytes = bytes(buffer.data())
                        self.image_suffix = ".png"
                        self._refresh_image_button()
                        event.accept()
                        return True
        return super().eventFilter(watched, event)

    def _refresh_image_button(self):
        self.image_button.setIcon(QIcon())
        if not self.image_bytes:
            self.image_button.setText("+")
            return
        pixmap = QPixmap()
        if pixmap.loadFromData(self.image_bytes):
            self.image_button.setText("")
            self.image_button.setIcon(QIcon(pixmap))
            self.image_button.setIconSize(QSize(max(32, self.image_button.width() - 16), max(32, self.image_button.height() - 16)))


class GameModsImportDialog(LiquidGlassDialog):
    def __init__(self, mod_paths, parent=None, font=None):
        super().__init__("Import game-folder mods", parent, font)
        self.setModal(True)
        self.resize(460, 500)
        self.setMinimumSize(380, 320)
        intro = QLabel(f"Found {len(mod_paths)} PSARC file(s) in this game's mods folder. Choose which ones to add to your library.")
        intro.setWordWrap(True); intro.setFont(self.font()); self.content_layout.addWidget(intro)
        self.select_all = QCheckBox("Select all")
        self.select_all.setFont(self.font()); self.select_all.setChecked(True)
        self.content_layout.addWidget(self.select_all)
        scroll = QScrollArea(self); scroll.setWidgetResizable(True)
        scroll.setStyleSheet("QScrollArea {background:rgba(255,255,255,8);border:1px solid rgba(255,255,255,38);border-radius:9px;} QWidget#GameModsList {background:transparent;}")
        container = QWidget(); container.setObjectName("GameModsList")
        rows = QVBoxLayout(container); rows.setContentsMargins(10, 8, 10, 8); rows.setSpacing(6)
        self.checkboxes = []
        for path in mod_paths:
            check = QCheckBox(Path(path).name, container); check.setFont(self.font()); check.setChecked(True)
            check.setStyleSheet("QCheckBox {color:rgba(255,255,255,225);background:transparent;spacing:8px;} QCheckBox::indicator {width:15px;height:15px;}")
            rows.addWidget(check); self.checkboxes.append((Path(path), check))
        rows.addStretch(); scroll.setWidget(container); self.content_layout.addWidget(scroll, 1)
        self.select_all.toggled.connect(self._set_all)
        buttons = QHBoxLayout(); buttons.addStretch()
        cancel = QPushButton("Cancel"); cancel.setFont(self.font()); cancel.clicked.connect(self.reject)
        self.import_button = QPushButton("Import selected"); self.import_button.setFont(self.font()); self.import_button.clicked.connect(self.accept)
        buttons.addWidget(cancel); buttons.addWidget(self.import_button); self.content_layout.addLayout(buttons)

    def _set_all(self, checked):
        for _, checkbox in self.checkboxes:
            checkbox.setChecked(checked)

    def selected_paths(self):
        return [path for path, checkbox in self.checkboxes if checkbox.isChecked()]


class TextFocusFilter(QObject):
    def eventFilter(self, watched, event):
        if event.type() == QEvent.Type.MouseButtonPress:
            target = watched if isinstance(watched, QWidget) else None
            while target is not None:
                if isinstance(target, (QLineEdit, QTextEdit)):
                    return False
                target = target.parentWidget()
            focused = QApplication.focusWidget()
            if isinstance(focused, (QLineEdit, QTextEdit)):
                focused.clearFocus()
        return False


class LiquidToggle(QCheckBox):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedSize(44, 24)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self._thumb_pos = 3.0
        self._anim = QPropertyAnimation(self, b"thumb_pos", self)
        self._anim.setDuration(160)
        self._anim.setEasingCurve(QEasingCurve.Type.OutCubic)
        self.toggled.connect(self._slide_thumb)

    @Property(float)
    def thumb_pos(self):
        return self._thumb_pos

    @thumb_pos.setter
    def thumb_pos(self, pos):
        self._thumb_pos = pos
        self.update()

    def hitButton(self, pos):
        return self.contentsRect().contains(pos)

    def _slide_thumb(self, checked):
        target = float(self.width() - self.height() + 3) if checked else 3.0
        if self.isVisible():
            self._anim.stop()
            self._anim.setStartValue(self._thumb_pos)
            self._anim.setEndValue(target)
            self._anim.start()
        else:
            self._thumb_pos = target
            self.update()

    def paintEvent(self, event):
        if self._anim.state() != QPropertyAnimation.State.Running:
            self._thumb_pos = float(self.width() - self.height() + 3) if self.isChecked() else 3.0
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        rect = QRectF(.5, .5, self.width() - 1, self.height() - 1)
        grad = QLinearGradient(0, 0, self.width(), self.height())
        if self.isChecked():
            grad.setColorAt(0, QColor(255, 255, 255, 95)); grad.setColorAt(1, QColor(255, 255, 255, 45))
            border = QColor(255, 255, 255, 160)
        else:
            grad.setColorAt(0, QColor(255, 255, 255, 28)); grad.setColorAt(1, QColor(255, 255, 255, 12))
            border = QColor(255, 255, 255, 55)
        painter.setBrush(grad); painter.setPen(QPen(border, 1))
        painter.drawRoundedRect(rect, rect.height() / 2, rect.height() / 2)
        size = self.height() - 6
        painter.setBrush(QColor(255, 255, 255, 235 if self.isChecked() else 160))
        painter.setPen(Qt.PenStyle.NoPen)
        painter.drawEllipse(QRectF(self._thumb_pos, 3, size, size))


class ModRow(QFrame):
    hovered = Signal(str)
    unhovered = Signal()

    def __init__(self, mod_name, display_title, is_enabled, callback, edit_callback, delete_callback, parent=None, font=None):
        super().__init__(parent)
        self.mod_name = mod_name
        self.setObjectName("ModRow")
        self.setFixedHeight(42)
        self.setStyleSheet("QFrame#ModRow {background-color:rgba(255,255,255,8);border-radius:8px;} QFrame#ModRow:hover {background-color:rgba(255,255,255,22);}")
        layout = QHBoxLayout(self); layout.setContentsMargins(12, 0, 12, 0)
        label = QLabel(display_title); label.setStyleSheet("color:white;background:transparent;")
        toggle = LiquidToggle(); toggle.setChecked(is_enabled)
        edit = QPushButton("Edit"); edit.setFixedSize(44, 24); edit.setCursor(Qt.CursorShape.PointingHandCursor)
        edit.setStyleSheet(GLASS_BUTTON_STYLE + " QPushButton {font-size:9pt;padding:1px 3px;}")
        edit.clicked.connect(lambda: edit_callback(mod_name))
        delete = QPushButton("×"); delete.setFixedSize(26, 26); delete.setCursor(Qt.CursorShape.PointingHandCursor)
        delete.setStyleSheet(GLASS_BUTTON_STYLE + " QPushButton {color:rgba(235,135,145,225);padding:0px;font-weight:600;}")
        delete.setToolTip("Delete mod")
        delete.clicked.connect(lambda: delete_callback(mod_name))
        if font:
            label.setFont(font); toggle.setFont(font); edit.setFont(font); delete.setFont(font)
        toggle.toggled.connect(lambda checked, name=mod_name, box=toggle: callback(name, checked, box))
        layout.addWidget(label, 1); layout.addWidget(toggle); layout.addWidget(edit); layout.addWidget(delete)

    def enterEvent(self, event):
        self.hovered.emit(self.mod_name); super().enterEvent(event)

    def leaveEvent(self, event):
        self.unhovered.emit(); super().leaveEvent(event)


class ProfileRow(QFrame):
    def __init__(self, name, save_callback, load_callback, delete_callback, parent=None, font=None):
        super().__init__(parent)
        self.setObjectName("ProfileRow"); self.setFixedHeight(42)
        self.setStyleSheet("QFrame#ProfileRow {background-color:rgba(255,255,255,8);border-radius:8px;} QFrame#ProfileRow:hover {background-color:rgba(255,255,255,22);}")
        row = QHBoxLayout(self); row.setContentsMargins(10, 0, 8, 0); row.setSpacing(6)
        label = QLabel(name); label.setStyleSheet("color:white;background:transparent;")
        save = QPushButton("Save"); load = QPushButton("Load")
        delete = QPushButton("×")
        for button in (save, load):
            button.setFixedSize(46, 24); button.setCursor(Qt.CursorShape.PointingHandCursor)
            button.setStyleSheet(GLASS_BUTTON_STYLE + " QPushButton {font-size:9pt;padding:1px 3px;}")
        delete.setFixedSize(24, 24); delete.setCursor(Qt.CursorShape.PointingHandCursor); delete.setToolTip("Delete profile")
        delete.setStyleSheet(GLASS_BUTTON_STYLE + " QPushButton {color:rgba(235,135,145,225);padding:0px;font-weight:600;}")
        save.clicked.connect(lambda: save_callback(name)); load.clicked.connect(lambda: load_callback(name))
        delete.clicked.connect(lambda: delete_callback(name))
        if font:
            for widget in (label, save, load, delete): widget.setFont(font)
        row.addWidget(label, 1); row.addWidget(save); row.addWidget(load); row.addWidget(delete)


class ModTipRow(QFrame):
    def __init__(self, font=None, parent=None):
        super().__init__(parent)
        self.setFixedHeight(34)
        self.setStyleSheet("QFrame {background:transparent;border:none;}")
        layout = QHBoxLayout(self); layout.setContentsMargins(8, 0, 8, 0)
        label = QLabel("Drag and drop .psarc files into this window")
        label.setStyleSheet("color:rgba(225,230,238,145);background:transparent;")
        if font: label.setFont(font)
        layout.addWidget(label)


class MainWindow(QMainWindow):
    DESIGN_WIDTH = 667
    DESIGN_HEIGHT = 385

    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow(); self.ui.setupUi(self)
        self.app_icon = QIcon(":/LuminaIcon.png")
        QApplication.instance().setWindowIcon(self.app_icon)
        self.ui.previewTitle.clear()
        self.base_font = self.ui.previewDescription.font()
        # Both source labels share the same objectName; page.main scopes the game logo.
        self.game_logo_label = self.ui.main.findChild(QLabel, "gameLogo")
        self.mod_preview_image = self.ui.page_2.findChild(QLabel, "previewImage")
        self.setAcceptDrops(True)
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        self.setWindowIcon(self.app_icon)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.ui.topBar.mousePressEvent = self.drag_window
        self._enforcing_aspect_ratio = False
        screen = QApplication.primaryScreen()
        if screen:
            available = screen.availableGeometry().size()
            min_scale = min(765 / self.DESIGN_WIDTH, 527 / self.DESIGN_HEIGHT,
                            available.width() / self.DESIGN_WIDTH,
                            available.height() / self.DESIGN_HEIGHT)
            target_scale = min((available.width() * .51) / self.DESIGN_WIDTH,
                               (available.height() * .578) / self.DESIGN_HEIGHT,
                               1360 / self.DESIGN_WIDTH, 1020 / self.DESIGN_HEIGHT)
            scale = max(min_scale, target_scale)
            minimum_width = round(self.DESIGN_WIDTH * min_scale)
            minimum_height = round(self.DESIGN_HEIGHT * min_scale)
            self.setMinimumSize(minimum_width, minimum_height)
            self.resize(round(self.DESIGN_WIDTH * scale), round(self.DESIGN_HEIGHT * scale))
        self.ui.modPreview.setMinimumWidth(234)
        self.ui.modPreview.setMaximumWidth(234)
        self.ui.profilesList.setMinimumWidth(0)
        self.ui.horizontalLayout_4.setAlignment(self.ui.profilesList, Qt.AlignmentFlag.AlignRight)
        self._update_home_profile_width()
        self._text_focus_filter = TextFocusFilter(self)
        QApplication.instance().installEventFilter(self._text_focus_filter)

        self.tab_buttons = [self.ui.playButton, self.ui.browserButton, self.ui.presetsButton, self.ui.settingsButton]
        self.tab_pages = [self.ui.page, self.ui.page_2, self.ui.page_3, self.ui.page_4]
        for btn, page in zip(self.tab_buttons, self.tab_pages):
            btn.setCheckable(True)
            btn.clicked.connect(lambda checked=False, target=page: self.switch_tab(target))
        self.switch_tab(self.ui.page)
        self.ui.btn_min.clicked.connect(self.animate_minimize)
        self.ui.btn_close.clicked.connect(self.close)
        self.ui.PlayGame.clicked.connect(self.launch_game)
        self.ui.chooseDirectory.clicked.connect(self.choose_game_directory)
        self.ui.chooseDirectory_2.clicked.connect(lambda: self.choose_theme_asset("background"))
        self.ui.chooseDirectory_3.clicked.connect(lambda: self.choose_theme_asset("logo"))
        self.ui.chooseDirectory_4.clicked.connect(lambda: self.choose_theme_asset("footer"))
        self.ui.pushButton.clicked.connect(lambda: self.open_folder(backend.mods_dir))
        self.ui.pushButton_2.clicked.connect(self.open_game_mod_folder)
        self.ui.argumentsBox.setPlainText(str(backend.handleData().get("settings", {}).get("launchArguments", "")))
        self.ui.argumentsBox.textChanged.connect(self.save_launch_arguments)

        self.setting_toggles = {}
        self.ui.conflictDetection.hide()
        self._add_setting_toggle("deleteSourceOnImport", self.ui.deleteSourceOnImport)
        self._add_setting_toggle("disableModsOnExit", self.ui.disableModsOnExit)
        self._load_theme()
        self.refresh_game_status()
        self.reload_mods()
        self.reload_profiles()

    def switch_tab(self, page):
        self.ui.pagesWidget.setCurrentWidget(page)
        for button, target in zip(self.tab_buttons, self.tab_pages):
            button.setChecked(target is page)

    def _add_setting_toggle(self, key, frame):
        layout = frame.layout()
        toggle = LiquidToggle(frame)
        toggle.setFont(self.base_font)
        toggle.setChecked(bool(backend.getSetting(key, False)))
        toggle.toggled.connect(lambda value, setting=key: backend.setSetting(setting, value))
        layout.addWidget(toggle)
        self.setting_toggles[key] = toggle

    def save_launch_arguments(self):
        backend.setSetting("launchArguments", self.ui.argumentsBox.toPlainText())

    def refresh_game_status(self):
        valid = backend.isValidGameDir()
        self.ui.warnLabel.setVisible(not valid)

    def choose_game_directory(self):
        current = str(backend.game_dir) if backend.game_dir else ""
        selected = QFileDialog.getExistingDirectory(self, "Select The Last of Us Part II folder", current)
        if selected:
            previous = backend.game_dir.resolve() if backend.game_dir else None
            requested = Path(selected).expanduser().resolve()
            if not backend.setGameDir(selected):
                LiquidMessageDialog("Invalid game folder", "Choose the folder containing tlou-ii.exe.", parent=self, font=self.base_font).exec()
                return
            if previous != requested:
                self.import_game_folder_mods(requested)
            self.refresh_game_status(); self.reload_mods()

    def import_game_folder_mods(self, game_path):
        mods_folder = Path(game_path) / "mods"
        if not mods_folder.is_dir():
            return
        mod_paths = sorted((path for path in mods_folder.iterdir() if path.is_file() and path.suffix.lower() == ".psarc"), key=lambda path: path.name.casefold())
        if not mod_paths:
            return
        dialog = GameModsImportDialog(mod_paths, self, self.base_font)
        if dialog.exec() != QDialog.DialogCode.Accepted:
            return
        imported, failed = [], []
        for path in dialog.selected_paths():
            if backend.importGameMod(path):
                imported.append(path.name)
            else:
                failed.append(f"{path.name}: {backend.getLastError()}")
        message = f"Imported {len(imported)} mod(s) into the library."
        if failed:
            message += "\n\nCould not import:\n" + "\n".join(failed)
        if imported or failed:
            LiquidMessageDialog("Game mods import", message, parent=self, font=self.base_font).exec()

    def launch_game(self):
        if not backend.game_dir or not backend.isValidGameDir():
            LiquidMessageDialog("Game folder required", "Select your game directory before launching.", parent=self, font=self.base_font).exec()
            self.choose_game_directory()
            return
        args_text = backend.getSetting("launchArguments", "")
        try:
            args = shlex.split(args_text)
        except ValueError as exc:
            LiquidMessageDialog("Launch arguments", f"Could not parse launch arguments: {exc}", parent=self, font=self.base_font).exec()
            return
        try:
            subprocess.Popen([str(backend.game_dir / "tlou-ii.exe"), *args], cwd=str(backend.game_dir))
        except OSError as exc:
            LiquidMessageDialog("Launch failed", str(exc), parent=self, font=self.base_font).exec()

    def _load_theme(self):
        table = backend.handleData(); theme = table.get("theme", {})
        bg = theme.get("background")
        bg_path = backend.data_dir / bg if bg else None
        if bg_path and bg_path.is_file():
            self.ui.MainFrame.setStyleSheet("QFrame#MainFrame {border-image:url(\"" + bg_path.as_posix() + "\");background-color:qlineargradient(spread:pad,x1:0,y1:0,x2:1,y2:1,stop:0 rgba(0,0,0,170),stop:0.5 rgba(0,0,0,60),stop:1 rgba(0,0,0,170));border-radius:14px;}")
        else:
            self.ui.MainFrame.setStyleSheet("QFrame#MainFrame {background-color:qlineargradient(spread:pad,x1:0,y1:0,x2:1,y2:1,stop:0 rgba(0,0,0,170),stop:0.5 rgba(0,0,0,60),stop:1 rgba(0,0,0,170));border:1px solid rgba(255,255,255,45);border-radius:14px;}")
        self._set_custom_label_image(self.game_logo_label, theme.get("logo"))
        self._set_custom_label_image(self.ui.label_2, theme.get("footer"))

    def _set_custom_label_image(self, label, relative_path):
        if not label:
            return
        path = backend.data_dir / relative_path if relative_path else None
        if path and path.is_file():
            pixmap = QPixmap(str(path))
            if not pixmap.isNull():
                label.setPixmap(pixmap); label.setScaledContents(True); return
        label.clear()

    def choose_theme_asset(self, slot):
        selected, _ = QFileDialog.getOpenFileName(self, "Choose image", "", "Images (*.png *.jpg *.jpeg *.webp)")
        if not selected:
            return
        source = Path(selected); extension = source.suffix.lower()
        if extension not in {".png", ".jpg", ".jpeg", ".webp"}:
            return
        theme_dir = backend.data_dir / "theme"; theme_dir.mkdir(parents=True, exist_ok=True)
        for old in theme_dir.glob(f"{slot}.*"):
            if old.is_file(): old.unlink()
        target = theme_dir / f"{slot}{extension}"
        try:
            shutil.copy2(source, target)
        except OSError as exc:
            LiquidMessageDialog("Image copy failed", str(exc), parent=self, font=self.base_font).exec(); return
        table = backend.handleData(); table.setdefault("theme", {})[slot] = target.relative_to(backend.data_dir).as_posix(); backend.saveData(table)
        self._load_theme()

    def _profile_layout(self):
        layout = self.ui.profileListContent.layout()
        while layout.count():
            item = layout.takeAt(0)
            if item.widget(): item.widget().deleteLater()
        create_row = QFrame(self.ui.profileListContent)
        create_row.setStyleSheet("QFrame {background:transparent;}")
        row = QHBoxLayout(create_row); row.setContentsMargins(0, 0, 0, 4)
        self.profile_name_input = QLineEdit(create_row); self.profile_name_input.setPlaceholderText("New profile name"); self.profile_name_input.setFont(self.base_font)
        add = QPushButton("Create", create_row); add.setFont(self.base_font); add.setStyleSheet(GLASS_BUTTON_STYLE); add.clicked.connect(self.create_profile)
        self.profile_name_input.returnPressed.connect(self.create_profile)
        row.addWidget(self.profile_name_input, 1); row.addWidget(add); layout.addWidget(create_row)

    def reload_profiles(self):
        self._profile_layout()
        layout = self.ui.profileListContent.layout()
        for name in backend.listPresets():
            layout.addWidget(ProfileRow(name, self.save_profile, self.load_profile, self.delete_profile, self.ui.profileListContent, self.base_font))
        layout.addStretch()

    def create_profile(self):
        name = self.profile_name_input.text().strip()
        if not name: return
        if backend.createPreset(name, overwrite=False):
            self.profile_name_input.clear(); self.reload_profiles()
        else:
            LiquidMessageDialog("Profile", "Could not create that profile. Check the name and try again.", parent=self, font=self.base_font).exec()

    def save_profile(self, name):
        if backend.createPreset(name, overwrite=True): self.reload_profiles()

    def edit_mod(self, mod_name):
        source = backend.mods_dir / mod_name
        try:
            editor = ModMetadataDialog(source, self, self.base_font)
        except (OSError, ValueError, zipfile.BadZipFile) as exc:
            LiquidMessageDialog("Could not edit mod", str(exc), parent=self, font=self.base_font).exec()
            return
        if editor.exec() != QDialog.DialogCode.Accepted:
            return
        was_enabled = backend._read_json(backend.data_dir / "activeMods.json", {}).get(mod_name, False)
        saved = backend.saveModPackage(
            source,
            editor.title_edit.text(),
            editor.description_edit.toPlainText(),
            editor.image_bytes,
            editor.image_suffix,
        )
        if not saved:
            LiquidMessageDialog("Could not edit mod", backend.getLastError() or "The updated mod could not be saved.", parent=self, font=self.base_font).exec()
            self.reload_mods()
            return
        if was_enabled:
            if not backend.toggleMod(mod_name, True):
                LiquidMessageDialog("Could not enable edited mod", backend.getLastError() or "The edited mod was saved but could not be enabled.", parent=self, font=self.base_font).exec()
        self.reload_mods()

    def delete_profile(self, name):
        dialog = LiquidMessageDialog("Delete profile?", f"Delete the saved profile ‘{name}’? This cannot be undone.", parent=self, font=self.base_font, confirm=True)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            if not backend.deletePreset(name):
                LiquidMessageDialog("Could not delete profile", backend.getLastError() or "The profile folder could not be removed.", parent=self, font=self.base_font).exec()
            self.reload_profiles()

    def load_profile(self, name):
        if not backend.loadPreset(name):
            LiquidMessageDialog("Profile", "Could not load this profile. Check that the game folder is valid.", parent=self, font=self.base_font).exec()
            return
        self.reload_mods()

    def drag_window(self, event):
        if event.button() == Qt.MouseButton.LeftButton and self.windowHandle(): self.windowHandle().startSystemMove()

    def animate_minimize(self):
        self.min_anim = QPropertyAnimation(self, b"windowOpacity")
        self.min_anim.setDuration(140); self.min_anim.setStartValue(1.0); self.min_anim.setEndValue(0.0)
        self.min_anim.setEasingCurve(QEasingCurve.Type.OutQuad); self.min_anim.finished.connect(self.showMinimized); self.min_anim.start()

    def changeEvent(self, event):
        if event.type() == QEvent.Type.WindowStateChange and not self.isMinimized() and self.windowOpacity() < 1:
            self.restore_anim = QPropertyAnimation(self, b"windowOpacity")
            self.restore_anim.setDuration(160); self.restore_anim.setStartValue(0.0); self.restore_anim.setEndValue(1.0)
            self.restore_anim.setEasingCurve(QEasingCurve.Type.OutQuad); self.restore_anim.start()
        super().changeEvent(event)

    def resizeEvent(self, event):
        super().resizeEvent(event)
        if self._enforcing_aspect_ratio or self.isMinimized() or self.height() <= 0:
            return
        expected_height = round(self.width() * self.DESIGN_HEIGHT / self.DESIGN_WIDTH)
        if self.height() != expected_height:
            self._enforcing_aspect_ratio = True
            self.resize(self.width(), expected_height)
            self._enforcing_aspect_ratio = False
        self._update_home_profile_width()

    def showEvent(self, event):
        super().showEvent(event)
        QTimer.singleShot(0, self._update_home_profile_width)

    def _update_home_profile_width(self):
        if not hasattr(self.ui, "startPanel"):
            return
        layout = self.ui.horizontalLayout_4
        margins = layout.contentsMargins()
        remaining = (self.ui.startPanel.width() - margins.left() - margins.right()
                     - self.ui.main.width() - layout.spacing())
        if remaining > 0:
            self.ui.profilesList.setFixedWidth(max(1, round(remaining * .8)))

    def load_mods(self):
        layout = self.ui.modListContent.layout()
        active = backend.handleActiveMods()
        for name, enabled in active.items():
            row = ModRow(name, backend.getModTitle(name), enabled, self.on_toggle, self.edit_mod, self.delete_mod, font=self.base_font)
            row.hovered.connect(self.update_preview); row.unhovered.connect(self.clear_preview); layout.addWidget(row)
        layout.addWidget(ModTipRow(self.base_font, self.ui.modListContent))
        layout.addStretch()

    def reload_mods(self):
        layout = self.ui.modListContent.layout()
        while layout.count():
            item = layout.takeAt(0)
            if item.widget(): item.widget().deleteLater()
        self.load_mods()

    def on_toggle(self, mod_name, checked, toggle):
        if not backend.toggleMod(mod_name, checked):
            toggle.blockSignals(True); toggle.setChecked(not checked); toggle.blockSignals(False)
            message = backend.getLastError()
            if message:
                LiquidMessageDialog("Could not change mod state", message, parent=self, font=self.base_font).exec()

    def delete_mod(self, mod_name):
        dialog = LiquidMessageDialog(
            "Delete mod?",
            f"Delete ‘{Path(mod_name).stem}’ from the library and remove its installed PSARC and saved profile entries? This cannot be undone.",
            parent=self, font=self.base_font, confirm=True,
        )
        if dialog.exec() == QDialog.DialogCode.Accepted:
            if not backend.deleteMod(mod_name):
                LiquidMessageDialog("Could not delete mod", backend.getLastError() or "The mod could not be removed completely.", parent=self, font=self.base_font).exec()
            self.reload_mods(); self.reload_profiles()

    def update_preview(self, mod_name):
        meta, image_path = backend.getModMetadata(mod_name)
        self.ui.previewTitle.setText((meta or {}).get("Title") or mod_name[:-4])
        self.ui.previewDescription.setPlainText((meta or {}).get("Description") or "")
        if image_path:
            pixmap = self.get_rounded_pixmap(image_path, self.mod_preview_image.contentsRect().size(), 10)
            self.mod_preview_image.setPixmap(pixmap) if not pixmap.isNull() else self.mod_preview_image.clear()
        else: self.mod_preview_image.clear()

    def get_rounded_pixmap(self, image_path, target_size, radius=10):
        pixmap = QPixmap(str(image_path))
        if pixmap.isNull() or target_size.isEmpty(): return QPixmap()
        scaled = pixmap.scaled(target_size, Qt.AspectRatioMode.KeepAspectRatioByExpanding, Qt.TransformationMode.SmoothTransformation)
        x = (scaled.width() - target_size.width()) // 2; y = (scaled.height() - target_size.height()) // 2
        cropped = scaled.copy(x, y, target_size.width(), target_size.height())
        rounded = QPixmap(target_size); rounded.fill(Qt.GlobalColor.transparent)
        painter = QPainter(rounded); painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        path = QPainterPath(); path.addRoundedRect(QRectF(0, 0, target_size.width(), target_size.height()), radius, radius)
        painter.setClipPath(path); painter.drawPixmap(0, 0, cropped); painter.end()
        return rounded

    def clear_preview(self):
        self.ui.previewTitle.clear(); self.ui.previewDescription.clear(); self.mod_preview_image.clear()

    def open_folder(self, path):
        Path(path).mkdir(parents=True, exist_ok=True)
        try: os.startfile(str(path))
        except OSError as exc: LiquidMessageDialog("Folder", str(exc), parent=self, font=self.base_font).exec()

    def open_game_mod_folder(self):
        if backend.isValidGameDir(): self.open_folder(backend.game_dir / "mods")
        else: LiquidMessageDialog("Game folder", "Select a valid game folder first.", parent=self, font=self.base_font).exec()

    def dragEnterEvent(self, event):
        if event.mimeData().hasUrls() and any(Path(url.toLocalFile()).suffix.lower() in {".psarc", ".zip"} for url in event.mimeData().urls()):
            event.acceptProposedAction()
        else: event.ignore()

    def dropEvent(self, event):
        for url in event.mimeData().urls():
            source = Path(url.toLocalFile()); ext = source.suffix.lower()
            if ext not in (".psarc", ".zip"):
                continue
            try:
                editor = ModMetadataDialog(source, self, self.base_font)
            except (OSError, ValueError, zipfile.BadZipFile) as exc:
                LiquidMessageDialog("Could not open mod", str(exc), parent=self, font=self.base_font).exec()
                continue
            if editor.exec() == QDialog.DialogCode.Accepted:
                saved = backend.saveModPackage(
                    source,
                    editor.title_edit.text(),
                    editor.description_edit.toPlainText(),
                    editor.image_bytes,
                    editor.image_suffix,
                )
                if not saved:
                    LiquidMessageDialog("Import failed", backend.getLastError() or "The mod could not be saved.", parent=self, font=self.base_font).exec()
        self.reload_mods(); event.acceptProposedAction()


if __name__ == "__main__":
    if sys.platform == "win32":
        try:
            ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID("Lumina.ModManager")
        except (AttributeError, OSError):
            pass
    app = QApplication(sys.argv)
    app.setWindowIcon(QIcon(":/LuminaIcon.png"))
    backend.initialize()
    window = MainWindow()
    app.aboutToQuit.connect(backend.cleanup)
    window.show()
    sys.exit(app.exec())
