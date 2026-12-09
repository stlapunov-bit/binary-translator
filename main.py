from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.core.clipboard import Clipboard

def text_to_binary(text: str) -> str:
    return ' '.join(format(b, '08b') for b in text.encode('utf-8'))

def binary_to_text(binary_str: str) -> str:
    clean = ''.join(binary_str.split())
    if not clean:
        raise ValueError("Пустой ввод")
    if not set(clean).issubset({'0', '1'}):
        raise ValueError("Только 0 и 1")
    if len(clean) % 8 != 0:
        raise ValueError(f"Длина ({len(clean)} бит) не кратна 8")
    try:
        bytes_list = [int(clean[i:i + 8], 2) for i in range(0, len(clean), 8)]
        return bytes(bytes_list).decode('utf-8')
    except UnicodeDecodeError:
        raise ValueError("Повреждённый символ UTF-8")

class BinaryApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical', padding=20, spacing=15)
        layout.add_widget(Label(text="Двоичный переводчик (UTF-8)", size_hint_y=None, height=40, bold=True))

        self.input_box = TextInput(hint_text="Введите текст или 0 и 1...", multiline=True, font_size='18sp')
        layout.add_widget(self.input_box)

        btn_row1 = BoxLayout(size_hint_y=None, height=60, spacing=10)
        btn_encode = Button(text="Текст -> Код", font_size='16sp')
        btn_encode.bind(on_press=self.encode)
        btn_decode = Button(text="Код -> Текст", font_size='16sp')
        btn_decode.bind(on_press=self.decode)
        btn_row1.add_widget(btn_encode)
        btn_row1.add_widget(btn_decode)
        layout.add_widget(btn_row1)

        self.output_box = TextInput(hint_text="Результат...", readonly=True, multiline=True, font_size='18sp')
        layout.add_widget(self.output_box)

        btn_row2 = BoxLayout(size_hint_y=None, height=60, spacing=10)
        btn_copy = Button(text="Копировать", font_size='16sp')
        btn_copy.bind(on_press=self.copy_text)
        btn_clear = Button(text="Очистить", font_size='16sp')
        btn_clear.bind(on_press=self.clear_all)
        btn_row2.add_widget(btn_copy)
        btn_row2.add_widget(btn_clear)
        layout.add_widget(btn_row2)

        return layout

    def encode(self, instance):
        if self.input_box.text:
            self.output_box.text = text_to_binary(self.input_box.text)

    def decode(self, instance):
        try:
            self.output_box.text = binary_to_text(self.input_box.text)
        except ValueError as e:
            self.output_box.text = f"Ошибка: {e}"

    def copy_text(self, instance):
        if self.output_box.text:
            Clipboard.copy(self.output_box.text)

    def clear_all(self, instance):
        self.input_box.text = ""
        self.output_box.text = ""

if __name__ == '__main__':
    BinaryApp().run()
