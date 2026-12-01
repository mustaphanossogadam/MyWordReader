
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.popup import Popup
from kivy.uix.widget import Widget
from kivy.core.window import Window


class WordReaderApp(App):

    def build(self):
        # Main application layout
        self.layout = BoxLayout(
            orientation="vertical",
            padding=20,
            spacing=15
        )

        # App background
        Window.clearcolor = (0.95, 0.96, 0.98, 1)

        # Application title
        title = Label(
            text="[b]MY WORD READER[/b]",
            markup=True,
            font_size="26sp",
            color=(0.10, 0.20, 0.35, 1),
            size_hint=(1, 0.18)
        )

        subtitle = Label(
            text="Your documents, your reading space.",
            font_size="15sp",
            color=(0.35, 0.40, 0.48, 1),
            size_hint=(1, 0.10)
        )

        # Open document button
        open_button = Button(
            text="OPEN WORD DOCUMENT",
            font_size="17sp",
            bold=True,
            size_hint=(1, 0.16),
            background_normal="",
            background_color=(0.12, 0.40, 0.75, 1)
        )

        open_button.bind(on_release=self.open_document)

        # Recent documents heading
        recent_title = Label(
            text="[b]Recent Documents[/b]",
            markup=True,
            font_size="19sp",
            color=(0.10, 0.20, 0.35, 1),
            size_hint=(1, 0.12),
            halign="left"
        )

        recent_message = Label(
            text="No documents opened yet.",
            font_size="15sp",
            color=(0.45, 0.48, 0.53, 1),
            size_hint=(1, 0.20)
        )

        # Add elements to the screen
        self.layout.add_widget(title)
        self.layout.add_widget(subtitle)
        self.layout.add_widget(open_button)
        self.layout.add_widget(Widget(size_hint=(1, 0.05)))
        self.layout.add_widget(recent_title)
        self.layout.add_widget(recent_message)

        return self.layout

    def open_document(self, instance):
        # Temporary message until we connect
        # the Android document picker.
        popup = Popup(
            title="Open Word Document",
            content=Label(
                text="Document selection will be\n"
                     "connected in the next step."
            ),
            size_hint=(0.85, 0.30)
        )

        popup.open()


if __name__ == "__main__":
    WordReaderApp().run()



