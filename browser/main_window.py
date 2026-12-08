from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QTabWidget,
    QPushButton
)

from browser.browser_tab import BrowserTab
from browser.navigation_bar import NavigationBar
from PySide6.QtGui import QShortcut, QKeySequence


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Personal Browser")
        self.resize(1200, 800)

        # Tabs manager
        self.tabs = QTabWidget()

        self.tabs.setTabsClosable(True)
        self.tabs.tabCloseRequested.connect(self.close_tab)

        # Navigation bar
        self.navigation_bar = NavigationBar(None)

        # New tab button
        self.new_tab_button = QPushButton("+")

        self.new_tab_button.clicked.connect(self.add_new_tab)

        self.tabs.setCornerWidget(self.new_tab_button)

        # Main layout
        container = QWidget()
        layout = QVBoxLayout()

        layout.addWidget(self.navigation_bar)
        layout.addWidget(self.tabs)

        container.setLayout(layout)
        self.setCentralWidget(container)

        # Update navigation bar when changing tab
        self.tabs.currentChanged.connect(self.update_navigation)

        # First tab
        self.add_new_tab()
        # Keyboard shortcuts

        QShortcut(
            QKeySequence("Ctrl+T"),
            self,
            activated=self.add_new_tab
        )

        QShortcut(
            QKeySequence("Ctrl+W"),
            self,
            activated=self.close_current_tab
        )

        QShortcut(
            QKeySequence("Ctrl+L"),
            self,
            activated=self.navigation_bar.url_bar.setFocus
        )

    def add_new_tab(self):

        browser = BrowserTab()

        index = self.tabs.addTab(browser, "New Tab")

        self.tabs.setCurrentIndex(index)

        browser.titleChanged.connect(
            lambda title, b=browser:
            self.update_tab_title(b, title)
        )

        # Update URL when navigating
        browser.urlChanged.connect(
            lambda url, b=browser:
            self.update_url_if_current(b, url)
        )

        self.update_navigation()

    def close_tab(self, index):

        if self.tabs.count() == 1:
            return

        widget = self.tabs.widget(index)

        self.tabs.removeTab(index)

        widget.deleteLater()

        self.update_navigation()

    def update_tab_title(self, browser, title):

        index = self.tabs.indexOf(browser)

        if index != -1:
            self.tabs.setTabText(index, title[:20])

    def update_navigation(self):

        browser = self.tabs.currentWidget()

        if browser:
            self.navigation_bar.set_browser(browser)

    def update_url_if_current(self, browser, url):

        if browser == self.tabs.currentWidget():
            self.navigation_bar.update_url(url)
    def close_current_tab(self):
        index = self.tabs.currentIndex()
        if index != -1:
            self.close_tab(index)