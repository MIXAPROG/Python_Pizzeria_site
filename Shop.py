from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.screenmanager import Screen, ScreenManager
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.image import Image
from kivy.uix.textinput import TextInput
from kivy.core.window import Window

purple = (0.3, 0, 0.6, 1)
Window.clearcolor = purple

products = {
    "Піцца з Салямі": {"price": 100, "image": "Салями.jpeg", 'description': 'салямі, помідори, сир'},
    "Піцца Веганська": {"price": 150, "image": "Веганська.jpeg", 'description': 'гриби, помідори, перець'},
    "Піцца Фруктова": {"price": 120, "image": "images.jpeg", "description": 'ананаси, яблука, оливки'}
}
cart = []
class LoginScreen(Screen):
    def __init__(self, **kwargs):
        super(LoginScreen, self).__init__(**kwargs)

        txt = Label(text = "Вітаю в піцерії!", font_size = '38sp')
        image = Image(source="sd_641ae29e893ab.png")
        self.username_input = TextInput(hint_text = 'Логін',
                        multiline = False, font_size = '18sp',
                        padding_y = (10, 10), size_hint = (1, None),
                        height = '40dp')

        self.password_input = TextInput(hint_text = 'Пароль',
                        multiline = False, font_size = '18sp',
                        padding_y = (10, 10), size_hint = (1, None),
                        height = '40dp', password = True)

        btn = Button(text = 'Увійти', size_hint = (1, None),
                        height = '40dp', font_size = '18sp',
                        background_color = (0, 0, 0.5, 1),
                        color = (1, 1, 1, 1),
                        background_normal = '')
        
        layout = BoxLayout(orientation = 'vertical', padding = 10, spacing = 10)
        layout.add_widget(txt)
        layout.add_widget(image)
        layout.add_widget(self.username_input)
        layout.add_widget(self.password_input)
        layout.add_widget(btn)
        btn.bind(on_release = self.login)
        self.add_widget(layout)

    def login(self, instance):
        username = self.username_input.text
        password = self.password_input.text
        if username and password:
            self.manager.current = 'main'
            self.manager.transition.direction = 'left'


class MainScreen(Screen):
    def __init__(self, name = "main"):
        super().__init__(name=name)
        layout = BoxLayout(orientation = "vertical", padding = 10, spacing=10)

        cart_butt = Button(text = "Корзина",
                        size_hint = (None, None),
                        size = ("100dp", "40dp"),
                        font_size = '18sp',
                        background_color = (0, 0, 0.5, 1),
                        color = (1, 1, 1, 1),
                        background_normal = '')
        top_layout = BoxLayout()
        top_layout.add_widget(cart_butt)
        layout.add_widget(top_layout)
        cart_butt.bind(on_release = self.go_to_cart)

        #Додавання списку товарів
        for product in products:
            product_layout = BoxLayout(padding = 10, spacing= 10)

            image = Image(source = products[product]["image"],
                        size_hint = (None, None),
                        size = ("100dp", "100dp"))
            info_layout = BoxLayout(orientation='vertical')
            description = Label(text=f"{product} - {products[product]['price']}$", font_size='18sp')
            info = Label(text=f'{products[product]["description"]}')
            add_butt = Button(
                        text='Додати до корзини',
                        size_hint = (None, None),
                        size = ("200dp", "40dp"),
                        font_size = '18sp',
                        pos_hint = {"centr_x":0.5},
                        background_color = (0, 0, 0.5, 1),
                        color = (1, 1, 1, 1),
                        background_normal = '')

            add_butt.bind(on_release=lambda x, p=product: self.add_to_cart(p))

            info_layout.add_widget(description)
            info_layout.add_widget(add_butt)
            info_layout.add_widget(info)
            product_layout.add_widget(image)
            product_layout.add_widget(info_layout)
            layout.add_widget(product_layout)
        self.add_widget(layout)

    def go_to_cart(self, instance):
        self.manager.current = "cart"

    def add_to_cart(self, product_name):
        cart.append(product_name)
        self.manager.current = 'cart'

class CartScreen(Screen):
    def __init__(self, name = 'cart'):
        super().__init__(name = name)
        layout = BoxLayout(orientation= 'vertical', padding = 10, spacing= 10)
        self.label = Label(text = '', font_size = '24sp')
        self.back_butt = Button(
            text = 'Назад',
            size_hint = (1, None),
            height = '40dp',
            background_normal = '',
            background_color = (0, 0, 0.5, 1),
            color = (1, 1, 1, 1),
            font_size = '18sp')
    
        self.back_butt.bind(on_release = self.go_back)
        layout.add_widget(self.label)
        layout.add_widget(self.back_butt)
        self.add_widget(layout)

    def on_pre_enter(self):
        self.update_cart()

    def update_cart(self):
        if cart:
            cart_text = '\n'.join(cart)
            self.label.text = f"Корзина:\n{cart_text}"
        else:
           self.label.text = "Корзина порожня"

    def go_back(self, instance):
       self.manager.current = 'main'

class MyApp(App):
    def build(self):
        sm = ScreenManager()
        sm.add_widget(LoginScreen())
        sm.add_widget(MainScreen())
        sm.add_widget(CartScreen())
        return sm


app = MyApp()
app.run()