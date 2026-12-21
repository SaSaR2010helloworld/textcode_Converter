from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.core.clipboard import Clipboard

CHARS = (
    "abcdefghijklmnopqrstuvwxyz"
    "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    "0123456789"
    " .,!?;:'\"-_()[]{}<>/@#$%^&*+=|~`\\"
)
assert len(CHARS) <= 100
assert len(set(CHARS)) == len(CHARS)

char_to_code = {ch: f"{i:02d}" for i, ch in enumerate(CHARS)}
code_to_char = {code: ch for ch, code in char_to_code.items()}


def encode(text):
    return "".join(char_to_code[ch] for ch in text if ch in char_to_code)


def decode(code):
    code = "".join(code.split())
    if len(code) % 2 != 0:
        raise ValueError("Code length must be even")
    out = []
    for i in range(0, len(code), 2):
        pair = code[i:i + 2]
        if pair not in code_to_char:
            raise ValueError(f"Invalid code: {pair}")
        out.append(code_to_char[pair])
    return "".join(out)


class ConverterApp(App):
    def build(self):
        self.title = "TextCode Converter"
        layout = BoxLayout(orientation="vertical", padding=20, spacing=15)

        self.input_field = TextInput(
            hint_text="Enter text or code...",
            multiline=False,
            size_hint_y=None,
            height=120,
        )
        layout.add_widget(self.input_field)

        btn_encode = Button(text="Encode (Text -> Code)", size_hint_y=None, height=80)
        btn_encode.bind(on_press=self.do_encode)
        layout.add_widget(btn_encode)

        btn_decode = Button(text="Decode (Code -> Text)", size_hint_y=None, height=80)
        btn_decode.bind(on_press=self.do_decode)
        layout.add_widget(btn_decode)

        self.result_label = Label(text="Result will appear here", size_hint_y=None, height=150)
        layout.add_widget(self.result_label)

        btn_copy = Button(text="Copy Result", size_hint_y=None, height=60)
        btn_copy.bind(on_press=self.do_copy)
        layout.add_widget(btn_copy)

        return layout

    def do_encode(self, instance):
        try:
            self.result_label.text = encode(self.input_field.text)
        except Exception as e:
            self.result_label.text = f"Error: {e}"

    def do_decode(self, instance):
        try:
            self.result_label.text = decode(self.input_field.text)
        except Exception as e:
            self.result_label.text = f"Error: {e}"

    def do_copy(self, instance):
        Clipboard.copy(self.result_label.text)


if __name__ == "__main__":
    ConverterApp().run()
