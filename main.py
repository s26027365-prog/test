import flet as ft
from datetime import datetime

def app(page: ft.Page):
    plain_text = ft.Text(value="Hello World")

    history = []  
    fav = []      
    history_dates = []  

    history_text = ft.Text()
    fav_text = ft.Text(value="избранное:\n")

    last_n = {"value": ""}  

    

    def clear_history(e):
        history.clear()
        history_dates.clear()
        history_text.value = ""
        page.update()

    delete_button = ft.IconButton(icon=ft.Icons.DELETE, on_click=clear_history)

    def change_theme(e):
        if page.theme_mode == ft.ThemeMode.DARK:
            page.theme_mode = ft.ThemeMode.LIGHT
        else:
            page.theme_mode = ft.ThemeMode.DARK
        page.update()

    icon_button = ft.IconButton(
        icon=ft.Icons.SMART_BUTTON,
        on_click=change_theme
    )

    
    def change(e):
        txt = user_input.value.strip()
        user_input.value = ""

        if not txt:
            plain_text.value = "Введите правильное имя"
            plain_text.color = ft.Colors.RED_200
            page.update()
            return

        last_n["value"] = txt
        history.append(txt)

        
        now = datetime.now()
        history_dates.append(now)

        history_text.value = "История имен:\n" + ", \n".join(history)

        date_str = now.strftime("%Y.%m.%d - %H:%M:%S")
        plain_text.value = f"{date_str} — hello {txt}"
        plain_text.color = None
        page.update()

    
    def add_fav(e):
        name = last_n["value"]

        if not name:
            plain_text.value = "Введите имя перед добавлением в избранное"
            plain_text.color = ft.Colors.RED_200
            page.update()
            return

        if name not in fav:
            fav.append(name)
            fav_text.value = "избранное:\n" + "\n".join(f" {n}" for n in fav)

        date_str = datetime.now().strftime("%Y.%m.%d - %H:%M:%S")
        plain_text.value = f"{date_str} — hello {name}"
        plain_text.color = None
        page.update()

    

    def show_morning(e):
        morning_names = [
            f"{history[i]} ({history_dates[i].strftime('%H:%M:%S')})"
            for i in range(len(history))
            if history_dates[i].hour < 12
        ]
        history_text.value = "Утренние приветствия:\n" + "\n".join(morning_names)
        page.update()

    def show_evening(e):
        evening_names = [
            f"{history[i]} ({history_dates[i].strftime('%H:%M:%S')})"
            for i in range(len(history))
            if history_dates[i].hour >= 12
        ]
        history_text.value = "Вечерние приветствия:\n" + "\n".join(evening_names)
        page.update()

    

    btn = ft.TextButton("Отправить", on_click=change)
    fav_button = ft.ElevatedButton("В избранное", on_click=add_fav)
    morning_btn = ft.ElevatedButton("Показать утренние", on_click=show_morning)
    evening_btn = ft.ElevatedButton("Показать вечерние", on_click=show_evening)
    user_input = ft.TextField(label="Enter name", on_submit=change)

    row1 = ft.Row([icon_button, user_input, btn, fav_button], alignment=ft.MainAxisAlignment.CENTER)
    row2 = ft.Row([morning_btn, evening_btn], alignment=ft.MainAxisAlignment.CENTER)

    page.add(
        plain_text,
        row1,
        row2,
        history_text,
        fav_text,
        delete_button
    )

ft.app(app)
