import requests
from tkinter import *
from tkinter import messagebox as mb
from tkinter import ttk


def update_b_label(event):
    """Обновляет отображение названия базовой валюты при выборе из выпадающего списка"""
    code = b_combobox.get()
    name = cur[code]
    b_label.config(text=name)


def update_t_label(event):
    """Обновляет отображение названия целевой валюты при выборе из выпадающего списка"""
    code = t_combobox.get()
    name = cur[code]
    t_label.config(text=name)

# ========================
# ФУНКЦИИ РАБОТЫ С API
# ========================

def exchange():
    """Выполняет конвертацию между выбранными валютами"""
    t_code = t_combobox.get()
    b_code = b_combobox.get()

    if t_code and b_code:
        try:
            coin_gecko_map = {
                'BTC': 'bitcoin',
                'ETH': 'ethereum',
                'SOL': 'solana',
                'USD': 'usd',
                'EUR': 'eur',
                'RUB': 'rub'
            }

            if b_code in ['BTC', 'ETH', 'SOL'] and t_code in ['USD', 'EUR', 'RUB']:
                response = requests.get(
                    f'https://api.coingecko.com/api/v3/simple/price?ids={coin_gecko_map[b_code]}&vs_currencies={coin_gecko_map[t_code]}'
                )
                data = response.json()
                rate = data[coin_gecko_map[b_code]][coin_gecko_map[t_code]]
                message = f"1 {cur[b_code]} = {rate:.2f} {cur[t_code]}"

            elif t_code in ['BTC', 'ETH', 'SOL'] and b_code in ['USD', 'EUR', 'RUB']:
                response = requests.get(
                    f'https://api.coingecko.com/api/v3/simple/price?ids={coin_gecko_map[t_code]}&vs_currencies={coin_gecko_map[b_code]}'
                )
                data = response.json()
                rate = 1 / data[coin_gecko_map[t_code]][coin_gecko_map[b_code]]
                message = f"1 {cur[b_code]} = {rate:.8f} {cur[t_code]}"

            else:
                mb.showerror('Ошибка!', 'Поддерживается только конвертация между крипто и фиатом')
                return

            mb.showinfo('Курс обмена', message)

        except Exception as e:
            mb.showerror('Ошибка', f'Произошла ошибка: {e}')
    else:
        mb.showwarning('Внимание!', 'Выберите обе валюты!')


def update_crypto_prices():
    """Обновляет текущие курсы криптовалют через CoinGecko API"""
    try:
        response = requests.get(
            'https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum,solana&vs_currencies=usd'
        )
        data = response.json()

        btc_price = f"${data['bitcoin']['usd']:,.2f}"
        eth_price = f"${data['ethereum']['usd']:,.2f}"
        sol_price = f"${data['solana']['usd']:,.2f}"

        btc_label.config(text=btc_price)
        eth_label.config(text=eth_price)
        sol_label.config(text=sol_price)

    except Exception as e:
        mb.showerror('Ошибка', f'Не удалось обновить курсы: {e}')


# Словарь валют
cur = {
    'RUB': 'Российский рубль',
    'EUR': 'Евро',
    'USD': 'Американский доллар',
    'BTC': 'Биткоин',
    'ETH': 'Эфириум',
    'SOL': 'Солана'
}


# ========================
# НАСТРОЙКА ИНТЕРФЕЙСА
# ========================


window = Tk()
window.title("Курсы обмена криптовалют")
window.geometry("400x420")


# ========================
# ОСНОВНОЙ ИНТЕРФЕЙС (КОНВЕРТЕР)
# ========================


Label(text="Базовая валюта").pack(padx=10, pady=10)
b_combobox = ttk.Combobox(values=list(cur.keys()))
b_combobox.pack(padx=10, pady=10)
b_combobox.bind("<<ComboboxSelected>>", update_b_label)
b_label = ttk.Label()
b_label.pack(padx=10, pady=10)

Label(text="Целевая валюта").pack(padx=10, pady=10)
t_combobox = ttk.Combobox(values=list(cur.keys()))
t_combobox.pack(padx=10, pady=10)
t_combobox.bind('<<ComboboxSelected>>', update_t_label)
t_label = ttk.Label()
t_label.pack(padx=10, pady=10)

Button(text='Получить курс обмена', command=exchange).pack(padx=10, pady=10)


# ========================
# ПАНЕЛЬ ТЕКУЩИХ КУРСОВ КРИПТОВАЛЮТ
# ========================


prices_frame = LabelFrame(window, text="Текущие курсы", padx=10, pady=10)
prices_frame.pack(padx=10, pady=10, fill=X)

Label(prices_frame, text="BTC:").grid(row=0, column=0, sticky=W, padx=5)
btc_label = Label(prices_frame, text="—", font=('Arial', 10, 'bold'))
btc_label.grid(row=0, column=1, sticky=W, padx=5)

Label(prices_frame, text="ETH:").grid(row=1, column=0, sticky=W, padx=5)
eth_label = Label(prices_frame, text="—", font=('Arial', 10, 'bold'))
eth_label.grid(row=1, column=1, sticky=W, padx=5)

Label(prices_frame, text="SOL:").grid(row=2, column=0, sticky=W, padx=5)
sol_label = Label(prices_frame, text="—", font=('Arial', 10, 'bold'))
sol_label.grid(row=2, column=1, sticky=W, padx=5)



# ========================
# ЗАПУСК ПРОГРАММЫ
# ========================


update_crypto_prices()

window.mainloop()