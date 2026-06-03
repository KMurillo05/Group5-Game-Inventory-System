import tkinter as tk
from tkinter import messagebox
import json
import os

FILE_NAME = "games_data.json"
games = []


# LOAD DATA
def load_data():
    global games

    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                games = json.load(file)
        except json.JSONDecodeError:
            games = []
    else:
        games = []


# SAVE DATA
def save_data():
    with open(FILE_NAME, "w") as file:
        json.dump(games, file, indent=4)


# CLEAR ENTRIES
def clear_entries():
    entry_id.delete(0, tk.END)
    entry_title.delete(0, tk.END)
    entry_genre.delete(0, tk.END)
    entry_stock.delete(0, tk.END)


# ADD GAME
def add_game():
    game_id = entry_id.get().strip()
    title = entry_title.get().strip()
    genre = entry_genre.get().strip()
    stock_text = entry_stock.get().strip()


    # Prevent duplicate Game ID
    for game in games:
        if game["ID"].lower() == game_id.lower():
            messagebox.showerror("Error", "Game ID already exists!")
            return

    try:
        stock = int(stock_text)
    except ValueError:
        messagebox.showerror("Error", "Stock must be a number!")
        return

    game = {
        "ID": game_id,
        "Title": title,
        "Genre": genre,
        "Stock": stock
    }

    games.append(game)
    save_data()
    view_games()
    clear_entries()



# VIEW GAMES
def view_games():
    listbox.delete(0, tk.END)

    for game in games:
        listbox.insert(
            tk.END,
            f"{game['ID']} | {game['Title']} | {game['Genre']} | Stock: {game['Stock']}"
        )


# UPDATE GAME
def update_game():
    game_id = entry_id.get().strip()

    for game in games:
        if game["ID"] == game_id:

            title = entry_title.get().strip()
            genre = entry_genre.get().strip()

            if not title or not genre:
                messagebox.showerror("Error", "Title and Genre cannot be empty!")
                return

            try:
                stock = int(entry_stock.get())
            except ValueError:
                messagebox.showerror("Error", "Stock must be a number!")
                return

            game["Title"] = title
            game["Genre"] = genre
            game["Stock"] = stock

            save_data()
            view_games()


            return

    messagebox.showerror("Error", "Game ID not found!")


# DELETE GAME
def delete_game():
    game_id = entry_id.get().strip()

    for game in games:
        if game["ID"] == game_id:
            games.remove(game)

            save_data()
            view_games()
            clear_entries()

            messagebox.showinfo("Success", "Game Deleted!")
            return

    messagebox.showerror("Error", "Game ID not found!")


 # GUI

load_data()

root = tk.Tk()
root.title("Game Inventory System")
root.geometry("1000x500")
root.configure(bg="PINK")

# Title
title_label = tk.Label(
    root,
    text="GAME INVENTORY SYSTEM",
    font=("Arial", 18, "bold"),
    bg="PINK",
    fg="BLACK"
)
title_label.pack(pady=10)

# Form Frame
form_frame = tk.Frame(root)
form_frame.pack(pady=10)

tk.Label(form_frame, text="Game ID").grid(row=0, column=0, padx=5, pady=5)
entry_id = tk.Entry(form_frame, width=30)
entry_id.grid(row=0, column=1)

tk.Label(form_frame, text="Title").grid(row=1, column=0, padx=5, pady=5)
entry_title = tk.Entry(form_frame, width=30)
entry_title.grid(row=1, column=1)

tk.Label(form_frame, text="Genre").grid(row=2, column=0, padx=5, pady=5)
entry_genre = tk.Entry(form_frame, width=30)
entry_genre.grid(row=2, column=1)

tk.Label(form_frame, text="Stock").grid(row=3, column=0, padx=5, pady=5)
entry_stock = tk.Entry(form_frame, width=30)
entry_stock.grid(row=3, column=1)

# Buttons
button_frame = tk.Frame(root)
button_frame.pack(pady=10)

tk.Button(
    button_frame,
    text="Add Game",
    width=15,
    command=add_game
).grid(row=0, column=0, padx=5)

tk.Button(
    button_frame,
    text="Update Game",
    width=15,
    command=update_game
).grid(row=0, column=1, padx=5)

tk.Button(
    button_frame,
    text="Delete Game",
    width=15,
    command=delete_game
).grid(row=0, column=2, padx=5)

tk.Button(
    button_frame,
    text="Refresh",
    width=15,
    command=view_games
).grid(row=0, column=3, padx=5)

tk.Button(
    button_frame,
    text="Clear",
    width=15,
    command=clear_entries
).grid(row=0, column=4, padx=5)

# Listbox
listbox = tk.Listbox(root, width=100, height=15)
listbox.pack(pady=15)

view_games()

root.mainloop()