# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'lumina.ui'
##
## Created by: Qt User Interface Compiler version 6.12.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QFrame, QHBoxLayout, QLabel,
    QMainWindow, QPushButton, QScrollArea, QSizePolicy,
    QSpacerItem, QStackedWidget, QTextEdit, QVBoxLayout,
    QWidget)
import resources_rc

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(667, 385)
        MainWindow.setMinimumSize(QSize(0, 20))
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout_12 = QVBoxLayout(self.centralwidget)
        self.verticalLayout_12.setObjectName(u"verticalLayout_12")
        self.verticalLayout_12.setContentsMargins(0, 0, 0, 0)
        self.MainFrame = QFrame(self.centralwidget)
        self.MainFrame.setObjectName(u"MainFrame")
        self.MainFrame.setStyleSheet(u"QFrame#MainFrame {\n"
"	border-image: url(:/bg_custom.png);\n"
"	background-color: qlineargradient(\n"
"        spread:pad, x1:0, y1:0, x2:1, y2:1,\n"
"        stop:0   rgba(0,0,0, 170),\n"
"        stop:0.5 rgba(0,0,0, 60),\n"
"        stop:1   rgba(0,0,0, 170)\n"
"    );\n"
"    border-radius: 14px;\n"
"}\n"
"")
        self.MainFrame.setFrameShape(QFrame.Shape.StyledPanel)
        self.MainFrame.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_2 = QVBoxLayout(self.MainFrame)
        self.verticalLayout_2.setSpacing(3)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.topBar = QFrame(self.MainFrame)
        self.topBar.setObjectName(u"topBar")
        self.topBar.setMaximumSize(QSize(16777215, 40))
        self.topBar.setStyleSheet(u"QFrame#topBar {\n"
"    background-color: qlineargradient(\n"
"        spread:pad, x1:0, y1:0, x2:1, y2:1,\n"
"        stop:0   rgba(0,0,0, 170),\n"
"        stop:0.5 rgba(0,0,0, 60),\n"
"        stop:1   rgba(0,0,0, 170)\n"
"    );\n"
"    border: 1px solid rgba(255, 255, 255, 45);\n"
"    border-radius: 14px;\n"
"}")
        self.topBar.setFrameShape(QFrame.Shape.StyledPanel)
        self.topBar.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout = QHBoxLayout(self.topBar)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.label = QLabel(self.topBar)
        self.label.setObjectName(u"label")
        font = QFont()
        font.setFamilies([u"Sitka Small Semibold"])
        font.setBold(True)
        font.setItalic(True)
        self.label.setFont(font)
        self.label.setStyleSheet(u"")

        self.horizontalLayout.addWidget(self.label)

        self.horizontalSpacer = QSpacerItem(539, 15, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer)

        self.btn_min = QPushButton(self.topBar)
        self.btn_min.setObjectName(u"btn_min")
        self.btn_min.setMinimumSize(QSize(28, 0))
        self.btn_min.setMaximumSize(QSize(28, 28))

        self.horizontalLayout.addWidget(self.btn_min)

        self.btn_close = QPushButton(self.topBar)
        self.btn_close.setObjectName(u"btn_close")
        self.btn_close.setMinimumSize(QSize(28, 0))
        self.btn_close.setMaximumSize(QSize(28, 28))

        self.horizontalLayout.addWidget(self.btn_close)


        self.verticalLayout_2.addWidget(self.topBar)

        self.appFrame = QFrame(self.MainFrame)
        self.appFrame.setObjectName(u"appFrame")
        self.appFrame.setStyleSheet(u"QFrame#appFrame {\n"
"    background-color: qlineargradient(\n"
"        spread:pad, x1:0, y1:0, x2:1, y2:1,\n"
"        stop:0   rgba(0,0,0, 170),\n"
"        stop:0.5 rgba(0,0,0, 60),\n"
"        stop:1   rgba(0,0,0, 170)\n"
"    );\n"
"    border: 1px solid rgba(255, 255, 255, 45);\n"
"    border-radius: 14px;\n"
"}")
        self.appFrame.setFrameShape(QFrame.Shape.StyledPanel)
        self.appFrame.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_2 = QHBoxLayout(self.appFrame)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.sideBar = QFrame(self.appFrame)
        self.sideBar.setObjectName(u"sideBar")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.sideBar.sizePolicy().hasHeightForWidth())
        self.sideBar.setSizePolicy(sizePolicy)
        self.sideBar.setMinimumSize(QSize(50, 0))
        self.sideBar.setMaximumSize(QSize(50, 16777215))
        self.sideBar.setStyleSheet(u"QFrame#sideBar {\n"
"    background-color: qlineargradient(\n"
"        spread:pad, x1:0, y1:0, x2:1, y2:1,\n"
"        stop:0   rgba(0,0,0, 170),\n"
"        stop:0.5 rgba(0,0,0, 60),\n"
"        stop:1   rgba(0,0,0, 170)\n"
"    );\n"
"    border: 1px solid rgba(255, 255, 255, 45);\n"
"    border-radius: 14px;\n"
"}\n"
"\n"
"QFrame#sideBar QPushButton:hover {\n"
"    background-color: qlineargradient(\n"
"        spread:pad, x1:0, y1:0, x2:1, y2:1,\n"
"        stop:0    rgba(255, 255, 255, 70),\n"
"        stop:0.45 rgba(255, 255, 255, 22),\n"
"        stop:0.5  rgba(255, 255, 255, 8),\n"
"        stop:1    rgba(255, 255, 255, 42)\n"
"    );\n"
"    border: 1px solid qlineargradient(\n"
"        spread:pad, x1:0, y1:0, x2:1, y2:1,\n"
"        stop:0   rgba(255, 255, 255, 175),\n"
"        stop:0.5 rgba(255, 255, 255, 45),\n"
"        stop:1   rgba(255, 255, 255, 115)\n"
"    );\n"
"}\n"
"\n"
"/* Tactile glass press when clicked */\n"
"QFrame#sideBar QPushButton:pressed {\n"
"    background-color: qlineargrad"
                        "ient(\n"
"        spread:pad, x1:0, y1:0, x2:1, y2:1,\n"
"        stop:0   rgba(255, 255, 255, 14),\n"
"        stop:0.5 rgba(255, 255, 255, 26),\n"
"        stop:1   rgba(255, 255, 255, 75)\n"
"    );\n"
"    border: 1px solid qlineargradient(\n"
"        spread:pad, x1:0, y1:0, x2:1, y2:1,\n"
"        stop:0   rgba(255, 255, 255, 40),\n"
"        stop:0.5 rgba(255, 255, 255, 50),\n"
"        stop:1   rgba(255, 255, 255, 165)\n"
"    );\n"
"    padding-top: 2px;\n"
"    padding-left: 1px;\n"
"}\n"
"\n"
"/* Persistent glow for the currently active tab */\n"
"QFrame#sideBar QPushButton:checked {\n"
"    background-color: qlineargradient(\n"
"        spread:pad, x1:0, y1:0, x2:1, y2:1,\n"
"        stop:0   rgba(255, 255, 255, 55),\n"
"        stop:0.5 rgba(255, 255, 255, 18),\n"
"        stop:1   rgba(255, 255, 255, 40)\n"
"    );\n"
"    border: 1px solid qlineargradient(\n"
"        spread:pad, x1:0, y1:0, x2:1, y2:1,\n"
"        stop:0   rgba(255, 255, 255, 145),\n"
"        stop:0.5 rgba(255, 255, 255, 40),\n"
""
                        "        stop:1   rgba(255, 255, 255, 100)\n"
"    );\n"
"}")
        self.sideBar.setFrameShape(QFrame.Shape.StyledPanel)
        self.sideBar.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_3 = QVBoxLayout(self.sideBar)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.playButton = QPushButton(self.sideBar)
        self.playButton.setObjectName(u"playButton")
        icon = QIcon()
        icon.addFile(u":/play.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.playButton.setIcon(icon)
        self.playButton.setIconSize(QSize(20, 20))
        self.playButton.setCheckable(True)

        self.verticalLayout_3.addWidget(self.playButton)

        self.browserButton = QPushButton(self.sideBar)
        self.browserButton.setObjectName(u"browserButton")
        icon1 = QIcon()
        icon1.addFile(u":/browser.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.browserButton.setIcon(icon1)
        self.browserButton.setIconSize(QSize(20, 20))
        self.browserButton.setCheckable(True)

        self.verticalLayout_3.addWidget(self.browserButton)

        self.presetsButton = QPushButton(self.sideBar)
        self.presetsButton.setObjectName(u"presetsButton")
        icon2 = QIcon()
        icon2.addFile(u":/customize.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.presetsButton.setIcon(icon2)
        self.presetsButton.setIconSize(QSize(20, 20))
        self.presetsButton.setCheckable(True)

        self.verticalLayout_3.addWidget(self.presetsButton)

        self.settingsButton = QPushButton(self.sideBar)
        self.settingsButton.setObjectName(u"settingsButton")
        icon3 = QIcon()
        icon3.addFile(u":/settings.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.settingsButton.setIcon(icon3)
        self.settingsButton.setIconSize(QSize(20, 20))
        self.settingsButton.setCheckable(True)

        self.verticalLayout_3.addWidget(self.settingsButton)


        self.horizontalLayout_2.addWidget(self.sideBar)

        self.pagesWidget = QStackedWidget(self.appFrame)
        self.pagesWidget.setObjectName(u"pagesWidget")
        self.pagesWidget.setStyleSheet(u"QStackedWidget#pagesWidget {\n"
"    background-color: transparent;\n"
"    border: none;\n"
"}")
        self.page = QWidget()
        self.page.setObjectName(u"page")
        self.page.setStyleSheet(u"QSWidget#page_2 {\n"
"    background-color: transparent;\n"
"    border: none;\n"
"}")
        self.horizontalLayout_5 = QHBoxLayout(self.page)
        self.horizontalLayout_5.setSpacing(0)
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.horizontalLayout_5.setContentsMargins(0, 0, 0, 0)
        self.startPanel = QFrame(self.page)
        self.startPanel.setObjectName(u"startPanel")
        self.startPanel.setStyleSheet(u"QFrame#startPanel {\n"
"    background-color: transparent;\n"
"    border: 1px solid rgba(255, 255, 255, 45);\n"
"    border-radius: 14px;\n"
"\n"
"	border-color: transparent;\n"
"}")
        self.startPanel.setFrameShape(QFrame.Shape.StyledPanel)
        self.startPanel.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_4 = QHBoxLayout(self.startPanel)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.main = QFrame(self.startPanel)
        self.main.setObjectName(u"main")
        self.main.setMinimumSize(QSize(350, 0))
        self.main.setMaximumSize(QSize(350, 16777215))
        self.main.setStyleSheet(u"QFrame#main {\n"
"    background-color: transparent;\n"
"    border: none;\n"
"    color: rgba(255, 255, 255, 195);\n"
"}")
        self.main.setFrameShape(QFrame.Shape.StyledPanel)
        self.main.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout = QVBoxLayout(self.main)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.gameLogo = QLabel(self.main)
        self.gameLogo.setObjectName(u"gameLogo")
        self.gameLogo.setMinimumSize(QSize(20, 80))
        self.gameLogo.setMaximumSize(QSize(275, 80))
        self.gameLogo.setStyleSheet(u"QLabel#gameLogo {\n"
"    background-color: transparent;\n"
"    border: 1px solid rgba(255, 255, 255, 30);\n"
"    border-radius: 10px;\n"
"	border-color: transparent;\n"
"}")
        self.gameLogo.setPixmap(QPixmap(u":/gameLogo.png"))
        self.gameLogo.setScaledContents(True)

        self.verticalLayout.addWidget(self.gameLogo)

        self.buttonHolder = QFrame(self.main)
        self.buttonHolder.setObjectName(u"buttonHolder")
        self.buttonHolder.setMinimumSize(QSize(0, 20))
        self.buttonHolder.setMaximumSize(QSize(300, 16777215))
        self.buttonHolder.setStyleSheet(u"QFrame#buttonHolder {\n"
"    background-color: transparent;\n"
"    border: none;\n"
"    color: rgba(255, 255, 255, 195);\n"
"}")
        self.buttonHolder.setFrameShape(QFrame.Shape.StyledPanel)
        self.buttonHolder.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_6 = QHBoxLayout(self.buttonHolder)
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.PlayGame = QPushButton(self.buttonHolder)
        self.PlayGame.setObjectName(u"PlayGame")
        self.PlayGame.setMaximumSize(QSize(250, 16777215))
        self.PlayGame.setIcon(icon)
        self.PlayGame.setIconSize(QSize(20, 20))
        self.PlayGame.setCheckable(False)

        self.horizontalLayout_6.addWidget(self.PlayGame)

        self.chooseDirectory = QPushButton(self.buttonHolder)
        self.chooseDirectory.setObjectName(u"chooseDirectory")
        self.chooseDirectory.setMaximumSize(QSize(50, 16777215))
        icon4 = QIcon()
        icon4.addFile(u":/browseFiles.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.chooseDirectory.setIcon(icon4)
        self.chooseDirectory.setIconSize(QSize(40, 20))
        self.chooseDirectory.setCheckable(False)

        self.horizontalLayout_6.addWidget(self.chooseDirectory)


        self.verticalLayout.addWidget(self.buttonHolder)

        self.warnLabel = QLabel(self.main)
        self.warnLabel.setObjectName(u"warnLabel")
        font1 = QFont()
        font1.setFamilies([u"Sitka"])
        self.warnLabel.setFont(font1)
        self.warnLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout.addWidget(self.warnLabel)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer)

        self.footerHolder = QFrame(self.main)
        self.footerHolder.setObjectName(u"footerHolder")
        self.footerHolder.setStyleSheet(u"QFrame#footerHolder {\n"
"    background-color: transparent;\n"
"    border: none;\n"
"    color: rgba(255, 255, 255, 195);\n"
"}")
        self.footerHolder.setFrameShape(QFrame.Shape.StyledPanel)
        self.footerHolder.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_7 = QHBoxLayout(self.footerHolder)
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.label_2 = QLabel(self.footerHolder)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setMaximumSize(QSize(250, 35))
        self.label_2.setPixmap(QPixmap(u":/footer.png"))
        self.label_2.setScaledContents(True)

        self.horizontalLayout_7.addWidget(self.label_2)


        self.verticalLayout.addWidget(self.footerHolder)


        self.horizontalLayout_4.addWidget(self.main)

        self.profilesList = QFrame(self.startPanel)
        self.profilesList.setObjectName(u"profilesList")
        self.profilesList.setMaximumSize(QSize(1677215, 16777215))
        self.profilesList.setStyleSheet(u"QFrame#profilesList {\n"
"    background-color: qlineargradient(\n"
"        spread:pad, x1:0, y1:0, x2:1, y2:1,\n"
"        stop:0   rgba(0,0,0, 170),\n"
"        stop:0.5 rgba(0,0,0, 60),\n"
"        stop:1   rgba(0,0,0, 170)\n"
"    );\n"
"    border: 1px solid rgba(255, 255, 255, 45);\n"
"    border-radius: 14px;\n"
"}")
        self.profilesList.setFrameShape(QFrame.Shape.StyledPanel)
        self.profilesList.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_7 = QVBoxLayout(self.profilesList)
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.verticalLayout_7.setContentsMargins(8, 8, 8, 8)
        self.scrollArea_2 = QScrollArea(self.profilesList)
        self.scrollArea_2.setObjectName(u"scrollArea_2")
        self.scrollArea_2.setStyleSheet(u"QScrollArea {\n"
"    background-color: transparent;\n"
"    border: none;\n"
"}\n"
"QWidget#profileListContent {\n"
"    background-color: transparent;\n"
"}")
        self.scrollArea_2.setWidgetResizable(True)
        self.profileListContent = QWidget()
        self.profileListContent.setObjectName(u"profileListContent")
        self.profileListContent.setGeometry(QRect(0, 0, 215, 302))
        self.verticalLayout_8 = QVBoxLayout(self.profileListContent)
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.scrollArea_2.setWidget(self.profileListContent)

        self.verticalLayout_7.addWidget(self.scrollArea_2)


        self.horizontalLayout_4.addWidget(self.profilesList)


        self.horizontalLayout_5.addWidget(self.startPanel)

        self.pagesWidget.addWidget(self.page)
        self.page_3 = QWidget()
        self.page_3.setObjectName(u"page_3")
        self.page_3.setStyleSheet(u"QSWidget#page_2 {\n"
"    background-color: transparent;\n"
"    border: none;\n"
"}")
        self.horizontalLayout_51 = QHBoxLayout(self.page_3)
        self.horizontalLayout_51.setSpacing(0)
        self.horizontalLayout_51.setObjectName(u"horizontalLayout_51")
        self.horizontalLayout_51.setContentsMargins(0, 0, 0, 0)
        self.customizePanel = QFrame(self.page_3)
        self.customizePanel.setObjectName(u"customizePanel")
        self.customizePanel.setStyleSheet(u"QFrame#customizePanel {\n"
"    background-color: transparent;\n"
"    border: 1px solid rgba(255, 255, 255, 45);\n"
"    border-radius: 14px;\n"
"\n"
"	border-color: transparent;\n"
"}")
        self.customizePanel.setFrameShape(QFrame.Shape.StyledPanel)
        self.customizePanel.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_9 = QVBoxLayout(self.customizePanel)
        self.verticalLayout_9.setObjectName(u"verticalLayout_9")
        self.bg_image = QFrame(self.customizePanel)
        self.bg_image.setObjectName(u"bg_image")
        self.bg_image.setMinimumSize(QSize(400, 50))
        self.bg_image.setMaximumSize(QSize(16777215, 50))
        self.bg_image.setStyleSheet(u"QFrame#bg_image {\n"
"    background-color: qlineargradient(\n"
"        spread:pad, x1:0, y1:0, x2:1, y2:1,\n"
"        stop:0   rgba(0,0,0, 170),\n"
"        stop:0.5 rgba(0,0,0, 60),\n"
"        stop:1   rgba(0,0,0, 170)\n"
"    );\n"
"    border: 1px solid rgba(255, 255, 255, 45);\n"
"    border-radius: 14px;\n"
"}")
        self.bg_image.setFrameShape(QFrame.Shape.StyledPanel)
        self.bg_image.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_8 = QHBoxLayout(self.bg_image)
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.label_3 = QLabel(self.bg_image)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setFont(font1)

        self.horizontalLayout_8.addWidget(self.label_3)

        self.chooseDirectory_2 = QPushButton(self.bg_image)
        self.chooseDirectory_2.setObjectName(u"chooseDirectory_2")
        self.chooseDirectory_2.setMaximumSize(QSize(50, 16777215))
        self.chooseDirectory_2.setIcon(icon4)
        self.chooseDirectory_2.setIconSize(QSize(40, 20))
        self.chooseDirectory_2.setCheckable(False)

        self.horizontalLayout_8.addWidget(self.chooseDirectory_2)


        self.verticalLayout_9.addWidget(self.bg_image)

        self.game_logo = QFrame(self.customizePanel)
        self.game_logo.setObjectName(u"game_logo")
        self.game_logo.setMinimumSize(QSize(400, 50))
        self.game_logo.setMaximumSize(QSize(16777215, 50))
        self.game_logo.setStyleSheet(u"QFrame#game_logo {\n"
"    background-color: qlineargradient(\n"
"        spread:pad, x1:0, y1:0, x2:1, y2:1,\n"
"        stop:0   rgba(0,0,0, 170),\n"
"        stop:0.5 rgba(0,0,0, 60),\n"
"        stop:1   rgba(0,0,0, 170)\n"
"    );\n"
"    border: 1px solid rgba(255, 255, 255, 45);\n"
"    border-radius: 14px;\n"
"}")
        self.game_logo.setFrameShape(QFrame.Shape.StyledPanel)
        self.game_logo.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_9 = QHBoxLayout(self.game_logo)
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.label_4 = QLabel(self.game_logo)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setFont(font1)

        self.horizontalLayout_9.addWidget(self.label_4)

        self.chooseDirectory_3 = QPushButton(self.game_logo)
        self.chooseDirectory_3.setObjectName(u"chooseDirectory_3")
        self.chooseDirectory_3.setMaximumSize(QSize(50, 16777215))
        self.chooseDirectory_3.setIcon(icon4)
        self.chooseDirectory_3.setIconSize(QSize(40, 20))
        self.chooseDirectory_3.setCheckable(False)

        self.horizontalLayout_9.addWidget(self.chooseDirectory_3)


        self.verticalLayout_9.addWidget(self.game_logo)

        self.footer_design = QFrame(self.customizePanel)
        self.footer_design.setObjectName(u"footer_design")
        self.footer_design.setMinimumSize(QSize(400, 50))
        self.footer_design.setMaximumSize(QSize(16777215, 50))
        self.footer_design.setStyleSheet(u"QFrame#footer_design {\n"
"    background-color: qlineargradient(\n"
"        spread:pad, x1:0, y1:0, x2:1, y2:1,\n"
"        stop:0   rgba(0,0,0, 170),\n"
"        stop:0.5 rgba(0,0,0, 60),\n"
"        stop:1   rgba(0,0,0, 170)\n"
"    );\n"
"    border: 1px solid rgba(255, 255, 255, 45);\n"
"    border-radius: 14px;\n"
"}")
        self.footer_design.setFrameShape(QFrame.Shape.StyledPanel)
        self.footer_design.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_10 = QHBoxLayout(self.footer_design)
        self.horizontalLayout_10.setObjectName(u"horizontalLayout_10")
        self.label_5 = QLabel(self.footer_design)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setFont(font1)

        self.horizontalLayout_10.addWidget(self.label_5)

        self.chooseDirectory_4 = QPushButton(self.footer_design)
        self.chooseDirectory_4.setObjectName(u"chooseDirectory_4")
        self.chooseDirectory_4.setMaximumSize(QSize(50, 16777215))
        self.chooseDirectory_4.setIcon(icon4)
        self.chooseDirectory_4.setIconSize(QSize(40, 20))
        self.chooseDirectory_4.setCheckable(False)

        self.horizontalLayout_10.addWidget(self.chooseDirectory_4)


        self.verticalLayout_9.addWidget(self.footer_design)

        self.verticalSpacer_2 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_9.addItem(self.verticalSpacer_2)


        self.horizontalLayout_51.addWidget(self.customizePanel)

        self.pagesWidget.addWidget(self.page_3)
        self.page_2 = QWidget()
        self.page_2.setObjectName(u"page_2")
        self.page_2.setStyleSheet(u"QSWidget#page_2 {\n"
"    background-color: transparent;\n"
"    border: none;\n"
"}")
        self.horizontalLayout_52 = QHBoxLayout(self.page_2)
        self.horizontalLayout_52.setSpacing(0)
        self.horizontalLayout_52.setObjectName(u"horizontalLayout_52")
        self.horizontalLayout_52.setContentsMargins(0, 0, 0, 0)
        self.browserPanel = QFrame(self.page_2)
        self.browserPanel.setObjectName(u"browserPanel")
        self.browserPanel.setStyleSheet(u"QFrame#browserPanel {\n"
"    background-color: transparent;\n"
"    border: 1px solid rgba(255, 255, 255, 45);\n"
"    border-radius: 14px;\n"
"\n"
"	border-color: transparent;\n"
"}")
        self.browserPanel.setFrameShape(QFrame.Shape.StyledPanel)
        self.browserPanel.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_3 = QHBoxLayout(self.browserPanel)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.modList = QFrame(self.browserPanel)
        self.modList.setObjectName(u"modList")
        self.modList.setMaximumSize(QSize(1677215, 16777215))
        self.modList.setStyleSheet(u"QFrame#modList {\n"
"    background-color: qlineargradient(\n"
"        spread:pad, x1:0, y1:0, x2:1, y2:1,\n"
"        stop:0   rgba(0,0,0, 170),\n"
"        stop:0.5 rgba(0,0,0, 60),\n"
"        stop:1   rgba(0,0,0, 170)\n"
"    );\n"
"    border: 1px solid rgba(255, 255, 255, 45);\n"
"    border-radius: 14px;\n"
"}")
        self.modList.setFrameShape(QFrame.Shape.StyledPanel)
        self.modList.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_4 = QVBoxLayout(self.modList)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.verticalLayout_4.setContentsMargins(8, 8, 8, 8)
        self.scrollArea = QScrollArea(self.modList)
        self.scrollArea.setObjectName(u"scrollArea")
        self.scrollArea.setStyleSheet(u"QScrollArea {\n"
"    background-color: transparent;\n"
"    border: none;\n"
"}\n"
"QWidget#modListContent {\n"
"    background-color: transparent;\n"
"}")
        self.scrollArea.setWidgetResizable(True)
        self.modListContent = QWidget()
        self.modListContent.setObjectName(u"modListContent")
        self.modListContent.setGeometry(QRect(0, 0, 365, 302))
        self.verticalLayout_5 = QVBoxLayout(self.modListContent)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.scrollArea.setWidget(self.modListContent)

        self.verticalLayout_4.addWidget(self.scrollArea)


        self.horizontalLayout_3.addWidget(self.modList)

        self.modPreview = QFrame(self.browserPanel)
        self.modPreview.setObjectName(u"modPreview")
        self.modPreview.setMinimumSize(QSize(200, 0))
        self.modPreview.setMaximumSize(QSize(200, 16777215))
        self.modPreview.setStyleSheet(u"QFrame#modPreview {\n"
"    background-color: qlineargradient(\n"
"        spread:pad, x1:0, y1:0, x2:1, y2:1,\n"
"        stop:0   rgba(0,0,0, 170),\n"
"        stop:0.5 rgba(0,0,0, 60),\n"
"        stop:1   rgba(0,0,0, 170)\n"
"    );\n"
"    border: 1px solid rgba(255, 255, 255, 45);\n"
"    border-radius: 14px;\n"
"}")
        self.modPreview.setFrameShape(QFrame.Shape.StyledPanel)
        self.modPreview.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_6 = QVBoxLayout(self.modPreview)
        self.verticalLayout_6.setSpacing(0)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.verticalLayout_6.setContentsMargins(4, 4, 4, 4)
        self.previewImage = QLabel(self.modPreview)
        self.previewImage.setObjectName(u"previewImage")
        self.previewImage.setMinimumSize(QSize(0, 120))
        self.previewImage.setMaximumSize(QSize(16777215, 120))
        self.previewImage.setStyleSheet(u"QLabel#previewImage {\n"
"    background-color: rgba(0, 0, 0, 90);\n"
"    border: 1px solid rgba(255, 255, 255, 30);\n"
"    border-radius: 10px;\n"
"}")

        self.verticalLayout_6.addWidget(self.previewImage)

        self.previewTitle = QLabel(self.modPreview)
        self.previewTitle.setObjectName(u"previewTitle")
        self.previewTitle.setMinimumSize(QSize(0, 30))
        self.previewTitle.setMaximumSize(QSize(16777215, 30))
        font2 = QFont()
        font2.setFamilies([u"Sitka"])
        font2.setBold(True)
        self.previewTitle.setFont(font2)
        self.previewTitle.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_6.addWidget(self.previewTitle)

        self.previewDescription = QTextEdit(self.modPreview)
        self.previewDescription.setObjectName(u"previewDescription")
        self.previewDescription.setMinimumSize(QSize(190, 160))
        self.previewDescription.setMaximumSize(QSize(190, 160))
        self.previewDescription.setBaseSize(QSize(0, 0))
        self.previewDescription.setStyleSheet(u"QTextEdit#previewDescription {\n"
"    background-color: transparent;\n"
"    border: none;\n"
"    color: rgba(255, 255, 255, 195);\n"
"}")
        self.previewDescription.setLineWrapMode(QTextEdit.LineWrapMode.WidgetWidth)
        self.previewDescription.setReadOnly(True)

        self.verticalLayout_6.addWidget(self.previewDescription)


        self.horizontalLayout_3.addWidget(self.modPreview)


        self.horizontalLayout_52.addWidget(self.browserPanel)

        self.pagesWidget.addWidget(self.page_2)
        self.page_4 = QWidget()
        self.page_4.setObjectName(u"page_4")
        self.page_4.setStyleSheet(u"QSWidget#page_2 {\n"
"    background-color: transparent;\n"
"    border: none;\n"
"}")
        self.horizontalLayout_53 = QHBoxLayout(self.page_4)
        self.horizontalLayout_53.setSpacing(0)
        self.horizontalLayout_53.setObjectName(u"horizontalLayout_53")
        self.horizontalLayout_53.setContentsMargins(0, 0, 0, 0)
        self.settingsPanel = QFrame(self.page_4)
        self.settingsPanel.setObjectName(u"settingsPanel")
        self.settingsPanel.setStyleSheet(u"QFrame#settingsPanel {\n"
"    background-color: transparent;\n"
"    border: 1px solid rgba(255, 255, 255, 45);\n"
"    border-radius: 14px;\n"
"\n"
"	border-color: transparent;\n"
"}")
        self.settingsPanel.setFrameShape(QFrame.Shape.StyledPanel)
        self.settingsPanel.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_31 = QHBoxLayout(self.settingsPanel)
        self.horizontalLayout_31.setObjectName(u"horizontalLayout_31")
        self.Main = QFrame(self.settingsPanel)
        self.Main.setObjectName(u"Main")
        self.Main.setMinimumSize(QSize(200, 0))
        self.Main.setMaximumSize(QSize(16777215, 16777215))
        self.Main.setStyleSheet(u"QFrame#Main {\n"
"    background-color: qlineargradient(\n"
"        spread:pad, x1:0, y1:0, x2:1, y2:1,\n"
"        stop:0   rgba(0,0,0, 170),\n"
"        stop:0.5 rgba(0,0,0, 60),\n"
"        stop:1   rgba(0,0,0, 170)\n"
"    );\n"
"    border: 1px solid rgba(255, 255, 255, 45);\n"
"    border-radius: 14px;\n"
"}")
        self.Main.setFrameShape(QFrame.Shape.StyledPanel)
        self.Main.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_10 = QVBoxLayout(self.Main)
        self.verticalLayout_10.setObjectName(u"verticalLayout_10")
        self.conflictDetection = QFrame(self.Main)
        self.conflictDetection.setObjectName(u"conflictDetection")
        self.conflictDetection.setMinimumSize(QSize(400, 50))
        self.conflictDetection.setMaximumSize(QSize(16777215, 50))
        self.conflictDetection.setStyleSheet(u"QFrame#conflictDetection {\n"
"    background-color: qlineargradient(\n"
"        spread:pad, x1:0, y1:0, x2:1, y2:1,\n"
"        stop:0   rgba(0,0,0, 170),\n"
"        stop:0.5 rgba(0,0,0, 60),\n"
"        stop:1   rgba(0,0,0, 170)\n"
"    );\n"
"    border: 1px solid rgba(255, 255, 255, 45);\n"
"    border-radius: 14px;\n"
"}")
        self.conflictDetection.setFrameShape(QFrame.Shape.StyledPanel)
        self.conflictDetection.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_11 = QHBoxLayout(self.conflictDetection)
        self.horizontalLayout_11.setObjectName(u"horizontalLayout_11")
        self.label_7 = QLabel(self.conflictDetection)
        self.label_7.setObjectName(u"label_7")
        self.label_7.setMinimumSize(QSize(100, 0))

        self.horizontalLayout_11.addWidget(self.label_7)

        self.label_6 = QLabel(self.conflictDetection)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setMinimumSize(QSize(275, 0))
        font3 = QFont()
        font3.setFamilies([u"Sitka"])
        font3.setPointSize(7)
        self.label_6.setFont(font3)
        self.label_6.setStyleSheet(u"color: rgb(153, 153, 153);")

        self.horizontalLayout_11.addWidget(self.label_6)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_11.addItem(self.horizontalSpacer_2)


        self.verticalLayout_10.addWidget(self.conflictDetection)

        self.deleteSourceOnImport = QFrame(self.Main)
        self.deleteSourceOnImport.setObjectName(u"deleteSourceOnImport")
        self.deleteSourceOnImport.setMinimumSize(QSize(400, 50))
        self.deleteSourceOnImport.setMaximumSize(QSize(16777215, 50))
        self.deleteSourceOnImport.setStyleSheet(u"QFrame#deleteSourceOnImport {\n"
"    background-color: qlineargradient(\n"
"        spread:pad, x1:0, y1:0, x2:1, y2:1,\n"
"        stop:0   rgba(0,0,0, 170),\n"
"        stop:0.5 rgba(0,0,0, 60),\n"
"        stop:1   rgba(0,0,0, 170)\n"
"    );\n"
"    border: 1px solid rgba(255, 255, 255, 45);\n"
"    border-radius: 14px;\n"
"}")
        self.deleteSourceOnImport.setFrameShape(QFrame.Shape.StyledPanel)
        self.deleteSourceOnImport.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_12 = QHBoxLayout(self.deleteSourceOnImport)
        self.horizontalLayout_12.setObjectName(u"horizontalLayout_12")
        self.label_8 = QLabel(self.deleteSourceOnImport)
        self.label_8.setObjectName(u"label_8")
        self.label_8.setMinimumSize(QSize(100, 0))

        self.horizontalLayout_12.addWidget(self.label_8)

        self.label_9 = QLabel(self.deleteSourceOnImport)
        self.label_9.setObjectName(u"label_9")
        self.label_9.setMinimumSize(QSize(275, 0))
        self.label_9.setFont(font3)
        self.label_9.setStyleSheet(u"color: rgb(153, 153, 153);")

        self.horizontalLayout_12.addWidget(self.label_9)

        self.horizontalSpacer_3 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_12.addItem(self.horizontalSpacer_3)


        self.verticalLayout_10.addWidget(self.deleteSourceOnImport)

        self.disableModsOnExit = QFrame(self.Main)
        self.disableModsOnExit.setObjectName(u"disableModsOnExit")
        self.disableModsOnExit.setMinimumSize(QSize(400, 50))
        self.disableModsOnExit.setMaximumSize(QSize(16777215, 50))
        self.disableModsOnExit.setStyleSheet(u"QFrame#disableModsOnExit {\n"
"    background-color: qlineargradient(\n"
"        spread:pad, x1:0, y1:0, x2:1, y2:1,\n"
"        stop:0   rgba(0,0,0, 170),\n"
"        stop:0.5 rgba(0,0,0, 60),\n"
"        stop:1   rgba(0,0,0, 170)\n"
"    );\n"
"    border: 1px solid rgba(255, 255, 255, 45);\n"
"    border-radius: 14px;\n"
"}")
        self.disableModsOnExit.setFrameShape(QFrame.Shape.StyledPanel)
        self.disableModsOnExit.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_13 = QHBoxLayout(self.disableModsOnExit)
        self.horizontalLayout_13.setObjectName(u"horizontalLayout_13")
        self.label_10 = QLabel(self.disableModsOnExit)
        self.label_10.setObjectName(u"label_10")
        self.label_10.setMinimumSize(QSize(100, 0))

        self.horizontalLayout_13.addWidget(self.label_10)

        self.label_11 = QLabel(self.disableModsOnExit)
        self.label_11.setObjectName(u"label_11")
        self.label_11.setMinimumSize(QSize(275, 0))
        self.label_11.setFont(font3)
        self.label_11.setStyleSheet(u"color: rgb(153, 153, 153);")

        self.horizontalLayout_13.addWidget(self.label_11)

        self.horizontalSpacer_4 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_13.addItem(self.horizontalSpacer_4)


        self.verticalLayout_10.addWidget(self.disableModsOnExit)

        self.launchArguments = QFrame(self.Main)
        self.launchArguments.setObjectName(u"launchArguments")
        self.launchArguments.setMinimumSize(QSize(400, 50))
        self.launchArguments.setMaximumSize(QSize(16777215, 50))
        self.launchArguments.setStyleSheet(u"QFrame#launchArguments {\n"
"    background-color: qlineargradient(\n"
"        spread:pad, x1:0, y1:0, x2:1, y2:1,\n"
"        stop:0   rgba(0,0,0, 170),\n"
"        stop:0.5 rgba(0,0,0, 60),\n"
"        stop:1   rgba(0,0,0, 170)\n"
"    );\n"
"    border: 1px solid rgba(255, 255, 255, 45);\n"
"    border-radius: 14px;\n"
"}")
        self.launchArguments.setFrameShape(QFrame.Shape.StyledPanel)
        self.launchArguments.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_14 = QHBoxLayout(self.launchArguments)
        self.horizontalLayout_14.setObjectName(u"horizontalLayout_14")
        self.label_12 = QLabel(self.launchArguments)
        self.label_12.setObjectName(u"label_12")
        self.label_12.setMinimumSize(QSize(100, 0))

        self.horizontalLayout_14.addWidget(self.label_12)

        self.horizontalSpacer_5 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_14.addItem(self.horizontalSpacer_5)

        self.argumentsBox = QTextEdit(self.launchArguments)
        self.argumentsBox.setObjectName(u"argumentsBox")
        self.argumentsBox.setMinimumSize(QSize(350, 30))
        self.argumentsBox.setMaximumSize(QSize(190, 160))
        self.argumentsBox.setBaseSize(QSize(0, 0))
        self.argumentsBox.setStyleSheet(u"QTextEdit#argumentsBox {\n"
"    background-color: transparent;\n"
"    border: 1px solid rgba(255, 255, 255, 30);\n"
"    border-radius: 10px;\n"
"    color: rgba(255, 255, 255, 195);\n"
"}")
        self.argumentsBox.setLineWrapMode(QTextEdit.LineWrapMode.WidgetWidth)
        self.argumentsBox.setReadOnly(False)

        self.horizontalLayout_14.addWidget(self.argumentsBox)


        self.verticalLayout_10.addWidget(self.launchArguments)

        self.shortcutsFrame = QFrame(self.Main)
        self.shortcutsFrame.setObjectName(u"shortcutsFrame")
        self.shortcutsFrame.setMinimumSize(QSize(400, 50))
        self.shortcutsFrame.setMaximumSize(QSize(16777215, 50))
        self.shortcutsFrame.setStyleSheet(u"QFrame#shortcutsFrame {\n"
"    background-color: qlineargradient(\n"
"        spread:pad, x1:0, y1:0, x2:1, y2:1,\n"
"        stop:0   rgba(0,0,0, 170),\n"
"        stop:0.5 rgba(0,0,0, 60),\n"
"        stop:1   rgba(0,0,0, 170)\n"
"    );\n"
"    border: 1px solid rgba(255, 255, 255, 45);\n"
"    border-radius: 14px;\n"
"}\n"
"\n"
"QFrame#sideBar QPushButton:hover {\n"
"    background-color: qlineargradient(\n"
"        spread:pad, x1:0, y1:0, x2:1, y2:1,\n"
"        stop:0    rgba(255, 255, 255, 70),\n"
"        stop:0.45 rgba(255, 255, 255, 22),\n"
"        stop:0.5  rgba(255, 255, 255, 8),\n"
"        stop:1    rgba(255, 255, 255, 42)\n"
"    );\n"
"    border: 1px solid qlineargradient(\n"
"        spread:pad, x1:0, y1:0, x2:1, y2:1,\n"
"        stop:0   rgba(255, 255, 255, 175),\n"
"        stop:0.5 rgba(255, 255, 255, 45),\n"
"        stop:1   rgba(255, 255, 255, 115)\n"
"    );\n"
"}\n"
"\n"
"/* Tactile glass press when clicked */\n"
"QFrame#sideBar QPushButton:pressed {\n"
"    background-color: qlin"
                        "eargradient(\n"
"        spread:pad, x1:0, y1:0, x2:1, y2:1,\n"
"        stop:0   rgba(255, 255, 255, 14),\n"
"        stop:0.5 rgba(255, 255, 255, 26),\n"
"        stop:1   rgba(255, 255, 255, 75)\n"
"    );\n"
"    border: 1px solid qlineargradient(\n"
"        spread:pad, x1:0, y1:0, x2:1, y2:1,\n"
"        stop:0   rgba(255, 255, 255, 40),\n"
"        stop:0.5 rgba(255, 255, 255, 50),\n"
"        stop:1   rgba(255, 255, 255, 165)\n"
"    );\n"
"    padding-top: 2px;\n"
"    padding-left: 1px;\n"
"}\n"
"\n"
"/* Persistent glow for the currently active tab */\n"
"QFrame#sideBar QPushButton:checked {\n"
"    background-color: qlineargradient(\n"
"        spread:pad, x1:0, y1:0, x2:1, y2:1,\n"
"        stop:0   rgba(255, 255, 255, 55),\n"
"        stop:0.5 rgba(255, 255, 255, 18),\n"
"        stop:1   rgba(255, 255, 255, 40)\n"
"    );\n"
"    border: 1px solid qlineargradient(\n"
"        spread:pad, x1:0, y1:0, x2:1, y2:1,\n"
"        stop:0   rgba(255, 255, 255, 145),\n"
"        stop:0.5 rgba(255, 255, 255"
                        ", 40),\n"
"        stop:1   rgba(255, 255, 255, 100)\n"
"    );\n"
"}")
        self.shortcutsFrame.setFrameShape(QFrame.Shape.StyledPanel)
        self.shortcutsFrame.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_15 = QHBoxLayout(self.shortcutsFrame)
        self.horizontalLayout_15.setObjectName(u"horizontalLayout_15")
        self.pushButton = QPushButton(self.shortcutsFrame)
        self.pushButton.setObjectName(u"pushButton")
        self.pushButton.setMinimumSize(QSize(200, 0))
        self.pushButton.setMaximumSize(QSize(200, 16777215))
        self.pushButton.setFont(font1)

        self.horizontalLayout_15.addWidget(self.pushButton)

        self.horizontalSpacer_6 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_15.addItem(self.horizontalSpacer_6)

        self.pushButton_2 = QPushButton(self.shortcutsFrame)
        self.pushButton_2.setObjectName(u"pushButton_2")
        self.pushButton_2.setMinimumSize(QSize(200, 0))
        self.pushButton_2.setMaximumSize(QSize(200, 16777215))
        self.pushButton_2.setFont(font1)

        self.horizontalLayout_15.addWidget(self.pushButton_2)


        self.verticalLayout_10.addWidget(self.shortcutsFrame)


        self.horizontalLayout_31.addWidget(self.Main)


        self.horizontalLayout_53.addWidget(self.settingsPanel)

        self.pagesWidget.addWidget(self.page_4)

        self.horizontalLayout_2.addWidget(self.pagesWidget)


        self.verticalLayout_2.addWidget(self.appFrame)


        self.verticalLayout_12.addWidget(self.MainFrame)

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)

        self.pagesWidget.setCurrentIndex(1)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"lumina", None))
        self.btn_min.setText(QCoreApplication.translate("MainWindow", u"-", None))
        self.btn_close.setText(QCoreApplication.translate("MainWindow", u"X", None))
        self.playButton.setText("")
        self.browserButton.setText("")
        self.presetsButton.setText("")
        self.settingsButton.setText("")
        self.gameLogo.setText("")
        self.PlayGame.setText("")
        self.chooseDirectory.setText("")
        self.warnLabel.setText(QCoreApplication.translate("MainWindow", u"Please select your game directory", None))
        self.label_2.setText("")
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"Background Image:", None))
        self.chooseDirectory_2.setText("")
        self.label_4.setText(QCoreApplication.translate("MainWindow", u"Game Logo:", None))
        self.chooseDirectory_3.setText("")
        self.label_5.setText(QCoreApplication.translate("MainWindow", u"Footer Design:", None))
        self.chooseDirectory_4.setText("")
        self.previewImage.setText("")
        self.previewTitle.setText(QCoreApplication.translate("MainWindow", u"Title", None))
        self.previewDescription.setHtml(QCoreApplication.translate("MainWindow", u"<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><meta charset=\"utf-8\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"hr { height: 1px; border-width: 0; }\n"
"li.unchecked::marker { content: \"\\2610\"; }\n"
"li.checked::marker { content: \"\\2612\"; }\n"
"</style></head><body style=\" font-family:'Segoe UI'; font-size:9pt; font-weight:400; font-style:normal;\">\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><br /></p></body></html>", None))
        self.previewDescription.setPlaceholderText("")
        self.label_7.setText(QCoreApplication.translate("MainWindow", u"Conflict Detection", None))
        self.label_6.setText(QCoreApplication.translate("MainWindow", u"Warns you if the mod you enabled conflicts with an already enabled one", None))
        self.label_8.setText(QCoreApplication.translate("MainWindow", u"Delete Source after import", None))
        self.label_9.setText(QCoreApplication.translate("MainWindow", u"Deletes the original .psarc when importing a mod", None))
        self.label_10.setText(QCoreApplication.translate("MainWindow", u"Disable Mods on exit", None))
        self.label_11.setText(QCoreApplication.translate("MainWindow", u"When the launcher closes, all your mods are disabled", None))
        self.label_12.setText(QCoreApplication.translate("MainWindow", u"Launch Arguments", None))
        self.argumentsBox.setHtml(QCoreApplication.translate("MainWindow", u"<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><meta charset=\"utf-8\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"hr { height: 1px; border-width: 0; }\n"
"li.unchecked::marker { content: \"\\2610\"; }\n"
"li.checked::marker { content: \"\\2612\"; }\n"
"</style></head><body style=\" font-family:'Segoe UI'; font-size:9pt; font-weight:400; font-style:normal;\">\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><br /></p></body></html>", None))
        self.argumentsBox.setPlaceholderText("")
        self.pushButton.setText(QCoreApplication.translate("MainWindow", u"Mods Library", None))
        self.pushButton_2.setText(QCoreApplication.translate("MainWindow", u"Mods Folder", None))
    # retranslateUi

