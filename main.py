import tkinter as tk
from tkinter import messagebox
import random


class TicTacToe:
    def __init__(self, root):
        self.root = root
        self.root.title("Хрестики-нулики")
        self.root.resizable(False, False)

        self.human = "X"
        self.computer = "O"
        self.empty = " "

        self.board = [self.empty] * 9
        self.buttons = []

        self.mistake_chance = 0.01

        self.status_label = tk.Label(
            root,
            text="Твій хід: X",
            font=("Arial", 14),
            pady=10
        )
        self.status_label.grid(row=0, column=0, columnspan=3)

        for i in range(9):
            button = tk.Button(
                root,
                text=" ",
                font=("Arial", 24),
                width=5,
                height=2,
                command=lambda i=i: self.human_move(i)
            )
            button.grid(row=i // 3 + 1, column=i % 3)
            self.buttons.append(button)

        self.reset_button = tk.Button(
            root,
            text="Почати знову",
            font=("Arial", 12),
            command=self.reset_game
        )
        self.reset_button.grid(row=4, column=0, columnspan=3, pady=10)

    def human_move(self, index):
        if self.board[index] != self.empty:
            return

        if self.check_winner(self.board) is not None:
            return

        self.board[index] = self.human
        self.update_board()

        winner = self.check_winner(self.board)
        if winner is not None:
            self.finish_game(winner)
            return

        self.status_label.config(text="Хід комп’ютера...")
        self.root.after(300, self.computer_move)

    def computer_move(self):
        available_moves = [i for i in range(9) if self.board[i] == self.empty]

        if not available_moves:
            return

        # Іноді комп'ютер помиляється і ходить випадково
        if random.random() < self.mistake_chance:
            move = random.choice(available_moves)
        else:
            best_score = -float("inf")
            best_move = None

            for i in available_moves:
                self.board[i] = self.computer
                score = self.minimax(self.board, 0, False)
                self.board[i] = self.empty

                if score > best_score:
                    best_score = score
                    best_move = i

            move = best_move

        self.board[move] = self.computer
        self.update_board()

        winner = self.check_winner(self.board)
        if winner is not None:
            self.finish_game(winner)
        else:
            self.status_label.config(text="Твій хід: X")

    def minimax(self, board, depth, is_maximizing):
        winner = self.check_winner(board)

        if winner == self.computer:
            return 10 - depth
        if winner == self.human:
            return depth - 10
        if winner == "draw":
            return 0

        if is_maximizing:
            best_score = -float("inf")
            for i in range(9):
                if board[i] == self.empty:
                    board[i] = self.computer
                    score = self.minimax(board, depth + 1, False)
                    board[i] = self.empty
                    best_score = max(best_score, score)
            return best_score
        else:
            best_score = float("inf")
            for i in range(9):
                if board[i] == self.empty:
                    board[i] = self.human
                    score = self.minimax(board, depth + 1, True)
                    board[i] = self.empty
                    best_score = min(best_score, score)
            return best_score

    def check_winner(self, board):
        winning_combinations = [
            [0, 1, 2],
            [3, 4, 5],
            [6, 7, 8],
            [0, 3, 6],
            [1, 4, 7],
            [2, 5, 8],
            [0, 4, 8],
            [2, 4, 6]
        ]

        for combo in winning_combinations:
            a, b, c = combo
            if board[a] == board[b] == board[c] != self.empty:
                return board[a]

        if self.empty not in board:
            return "draw"

        return None

    def update_board(self):
        for i in range(9):
            self.buttons[i].config(text=self.board[i])

    def finish_game(self, winner):
        if winner == self.human:
            self.status_label.config(text="Ти переміг!")
            messagebox.showinfo("Результат", "Ти переміг!")
        elif winner == self.computer:
            self.status_label.config(text="Комп’ютер переміг!")
            messagebox.showinfo("Результат", "Комп’ютер переміг!")
        else:
            self.status_label.config(text="Нічия!")
            messagebox.showinfo("Результат", "Нічия!")

    def reset_game(self):
        self.board = [self.empty] * 9
        self.update_board()
        self.status_label.config(text="Твій хід: X")


if __name__ == "__main__":
    root = tk.Tk()
    game = TicTacToe(root)
    root.mainloop()