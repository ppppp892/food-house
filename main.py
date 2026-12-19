
import os
import arabic_reshaper
from bidi.algorithm import get_display

from kivy.app import App
from kivy.metrics import dp, sp
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.graphics import Color, RoundedRectangle

# Arabic support
def ar(text):
    return get_display(arabic_reshaper.reshape(text))

# Font
FONT = "/system/fonts/NotoNaskhArabic-Regular.ttf"

if not os.path.exists(FONT):
    FONT = "/system/fonts/NotoSansArabic-Regular.ttf"

# Colors
BG = (0.055, 0.075, 0.11, 1)
CARD = (0.11, 0.14, 0.19, 1)
ORANGE = (1, 0.48, 0.16, 1)
WHITE = (0.96, 0.96, 0.96, 1)
GRAY = (0.65, 0.68, 0.73, 1)


class FoodHouse(App):

    def build(self):

        Window.clearcolor = BG

        self.cart = {}
        self.category = "الكل"

        self.foods = [
            {
                "name": "برجر كلاسيك",
                "desc": "برجر لحم وجبن وخضروات",
                "price": 120,
                "category": "برجر"
            },
            {
                "name": "بيتزا مارجريتا",
                "desc": "جبن موزاريلا وصلصة طماطم",
                "price": 150,
                "category": "بيتزا"
            },
            {
                "name": "بيتزا بيبروني",
                "desc": "جبن وقطع بيبروني",
                "price": 180,
                "category": "بيتزا"
            },
            {
                "name": "برجر دبل",
                "desc": "قطعتان لحم وجبن شيدر",
                "price": 170,
                "category": "برجر"
            },
            {
                "name": "بطاطس مقلية",
                "desc": "بطاطس مقرمشة",
                "price": 45,
                "category": "إضافات"
            },
            {
                "name": "عصير برتقال",
                "desc": "عصير برتقال طازج",
                "price": 35,
                "category": "مشروبات"
            }
        ]

        root = BoxLayout(
            orientation="vertical",
            padding=dp(14),
            spacing=dp(10)
        )

        # Header
        header = BoxLayout(
            orientation="vertical",
            size_hint_y=None,
            height=dp(85),
            spacing=dp(4)
        )

        header.add_widget(self.label(
            "FOOD HOUSE",
            27,
            ORANGE,
            "left"
        ))

        header.add_widget(self.label(
            "أهلاً بك في مطعمنا",
            17,
            WHITE
        ))

        root.add_widget(header)

        # Search
        self.search = TextInput(
            hint_text=ar("ابحث عن وجبتك..."),
            size_hint_y=None,
            height=dp(48),
            multiline=False,
            font_size=sp(15),
            background_color=CARD,
            foreground_color=WHITE,
            hint_text_color=GRAY,
            cursor_color=ORANGE,
            padding=[dp(12), dp(12)],
            font_name=FONT
        )

        self.search.bind(text=self.show_foods)
        root.add_widget(self.search)

        # Categories
        categories = BoxLayout(
            size_hint_y=None,
            height=dp(45),
            spacing=dp(6)
        )

        for name in ["الكل", "برجر", "بيتزا", "مشروبات", "إضافات"]:

            btn = Button(
                text=ar(name),
                font_name=FONT,
                font_size=sp(12),
                background_normal="",
                background_color=ORANGE if name == "الكل" else CARD,
                color=WHITE
            )

            btn.bind(
                on_release=lambda instance, n=name:
                self.change_category(n)
            )

            categories.add_widget(btn)

        root.add_widget(categories)

        # Food list
        self.food_list = GridLayout(
            cols=1,
            spacing=dp(10),
            size_hint_y=None,
            padding=[0, dp(4)]
        )

        self.food_list.bind(
            minimum_height=self.food_list.setter("height")
        )

        scroll = ScrollView(
            do_scroll_x=False
        )

        scroll.add_widget(self.food_list)
        root.add_widget(scroll)

        # Cart
        cart_panel = BoxLayout(
            orientation="vertical",
            size_hint_y=None,
            height=dp(145),
            padding=dp(10),
            spacing=dp(6)
        )

        with cart_panel.canvas.before:
            Color(*CARD)
            cart_panel.bg = RoundedRectangle(
                pos=cart_panel.pos,
                size=cart_panel.size,
                radius=[dp(14)]
            )

        cart_panel.bind(
            pos=self.update_panel,
            size=self.update_panel
        )

        cart_panel.add_widget(self.label(
            "سلة المشتريات",
            17,
            ORANGE
        ))

        self.cart_info = self.label(
            "السلة فارغة",
            14,
            WHITE
        )

        cart_panel.add_widget(self.cart_info)

        self.total_label = self.label(
            "الإجمالي: 0 جنيه",
            18,
            WHITE
        )

        cart_panel.add_widget(self.total_label)

        checkout = Button(
            text=ar("تأكيد الطلب التجريبي"),
            size_hint_y=None,
            height=dp(40),
            background_normal="",
            background_color=ORANGE,
            color=WHITE,
            font_name=FONT
        )

        checkout.bind(on_release=self.checkout)

        cart_panel.add_widget(checkout)

        root.add_widget(cart_panel)

        self.show_foods()

        return root

    def label(self, text, size, color, align="right"):

        lbl = Label(
            text=ar(text) if any(
                "\u0600" <= c <= "\u06ff" for c in text
            ) else text,
            font_name=FONT,
            font_size=sp(size),
            color=color,
            halign=align,
            valign="middle"
        )

        lbl.bind(
            size=lambda instance, value:
            setattr(instance, "text_size", value)
        )

        return lbl

    def update_panel(self, widget, value):

        widget.bg.pos = widget.pos
        widget.bg.size = widget.size

    def change_category(self, name):

        self.category = name
        self.show_foods()

    def show_foods(self, *args):

        self.food_list.clear_widgets()

        query = self.search.text.strip().lower()

        for food in self.foods:

            if self.category != "الكل":
                if food["category"] != self.category:
                    continue

            if query and query not in food["name"].lower():
                continue

            card = BoxLayout(
                orientation="vertical",
                size_hint_y=None,
                height=dp(130),
                padding=dp(12),
                spacing=dp(5)
            )

            with card.canvas.before:
                Color(*CARD)
                card.bg = RoundedRectangle(
                    pos=card.pos,
                    size=card.size,
                    radius=[dp(12)]
                )

            card.bind(
                pos=self.update_panel,
                size=self.update_panel
            )

            card.add_widget(self.label(
                food["name"],
                18,
                WHITE
            ))

            card.add_widget(self.label(
                food["desc"],
                13,
                GRAY
            ))

            bottom = BoxLayout(
                spacing=dp(10)
            )

            bottom.add_widget(self.label(
                str(food["price"]) + " جنيه",
                16,
                ORANGE
            ))

            add_btn = Button(
                text=ar("إضافة +"),
                size_hint_x=0.45,
                background_normal="",
                background_color=ORANGE,
                color=WHITE,
                font_name=FONT,
                font_size=sp(13)
            )

            add_btn.bind(
                on_release=lambda instance, f=food:
                self.add_to_cart(f)
            )

            bottom.add_widget(add_btn)

            card.add_widget(bottom)

            self.food_list.add_widget(card)

    def add_to_cart(self, food):

        name = food["name"]

        if name in self.cart:
            self.cart[name]["quantity"] += 1
        else:
            self.cart[name] = {
                "price": food["price"],
                "quantity": 1
            }

        self.update_cart()

    def remove_from_cart(self, name):

        if name not in self.cart:
            return

        self.cart[name]["quantity"] -= 1

        if self.cart[name]["quantity"] <= 0:
            del self.cart[name]

        self.update_cart()

    def update_cart(self):

        total = 0
        items = []

        for name, item in self.cart.items():

            quantity = item["quantity"]
            price = item["price"]

            total += quantity * price

            items.append(
                f"{name} × {quantity}"
            )

        if items:
            self.cart_info.text = ar(
                " | ".join(items)
            )
        else:
            self.cart_info.text = ar("السلة فارغة")

        self.total_label.text = ar(
            f"الإجمالي: {total} جنيه"
        )

    def checkout(self, instance):

        if not self.cart:
            self.show_message("السلة فارغة!")
            return

        total = sum(
            item["price"] * item["quantity"]
            for item in self.cart.values()
        )

        self.show_message(
            f"تم تسجيل طلبك التجريبي\nالإجمالي: {total} جنيه"
        )

        self.cart.clear()
        self.update_cart()

    def show_message(self, message):

        from kivy.uix.popup import Popup

        content = BoxLayout(
            orientation="vertical",
            padding=dp(15),
            spacing=dp(10)
        )

        content.add_widget(self.label(
            message,
            18,
            WHITE
        ))

        close = Button(
            text=ar("إغلاق"),
            size_hint_y=None,
            height=dp(45),
            background_normal="",
            background_color=ORANGE,
            font_name=FONT
        )

        content.add_widget(close)

        popup = Popup(
            title="FOOD HOUSE",
            content=content,
            size_hint=(0.85, 0.35),
            separator_color=ORANGE
        )

        close.bind(on_release=popup.dismiss)
        popup.open()


FoodHouse().run()
