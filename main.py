import os
import sys
import cv2
import customtkinter
import keyboard
import winsound
import json
import pyautogui
import threading
import queue

from pyscreeze import screenshot
from warnings import simplefilter
from time import sleep
from numpy import where as np_where
from numpy import sqrt as np_sqrt
from tkinter import messagebox
from cv2 import resize, matchTemplate, TM_CCOEFF_NORMED, minMaxLoc

CHEAT_SHEET = {
    ("5", "2"): "hit", ("5", "3"): "hit", ("5", "4"): "hit", ("5", "5"): "hit", ("5", "6"): "hit", ("5", "7"): "hit", ("5", "8"): "hit", ("5", "9"): "hit", ("5", "10"): "hit", ("5", "A"): "hit",
    ("6", "2"): "hit", ("6", "3"): "hit", ("6", "4"): "hit", ("6", "5"): "hit", ("6", "6"): "hit", ("6", "7"): "hit", ("6", "8"): "hit", ("6", "9"): "hit", ("6", "10"): "hit", ("6", "A"): "hit",
    ("7", "2"): "hit", ("7", "3"): "hit", ("7", "4"): "hit", ("7", "5"): "hit", ("7", "6"): "hit", ("7", "7"): "hit", ("7", "8"): "hit", ("7", "9"): "hit", ("7", "10"): "hit", ("7", "A"): "hit",
    ("8", "2"): "hit", ("8", "3"): "hit", ("8", "4"): "hit", ("8", "5"): "hit", ("8", "6"): "hit", ("8", "7"): "hit", ("8", "8"): "hit", ("8", "9"): "hit", ("8", "10"): "hit", ("8", "A"): "hit",
    ("9", "2"): "hit", ("9", "3"): "double", ("9", "4"): "double", ("9", "5"): "double", ("9", "6"): "double", ("9", "7"): "hit", ("9", "8"): "hit", ("9", "9"): "hit", ("9", "10"): "hit", ("9", "A"): "hit",
    ("10", "2"): "double", ("10", "3"): "double", ("10", "4"): "double", ("10", "5"): "double", ("10", "6"): "double", ("10", "7"): "double", ("10", "8"): "double", ("10", "9"): "double", ("10", "10"): "hit", ("10", "A"): "hit",
    ("11", "2"): "double", ("11", "3"): "double", ("11", "4"): "double", ("11", "5"): "double", ("11", "6"): "double", ("11", "7"): "double", ("11", "8"): "double", ("11", "9"): "double", ("11", "10"): "double", ("11", "A"): "double",
    ("12", "2"): "hit", ("12", "3"): "hit", ("12", "4"): "stand", ("12", "5"): "stand", ("12", "6"): "stand", ("12", "7"): "hit", ("12", "8"): "hit", ("12", "9"): "hit", ("12", "10"): "hit", ("12", "A"): "hit",
    ("13", "2"): "stand", ("13", "3"): "stand", ("13", "4"): "stand", ("13", "5"): "stand", ("13", "6"): "stand", ("13", "7"): "hit", ("13", "8"): "hit", ("13", "9"): "hit", ("13", "10"): "hit", ("13", "A"): "hit",
    ("14", "2"): "stand", ("14", "3"): "stand", ("14", "4"): "stand", ("14", "5"): "stand", ("14", "6"): "stand", ("14", "7"): "hit", ("14", "8"): "hit", ("14", "9"): "hit", ("14", "10"): "hit", ("14", "A"): "hit",
    ("15", "2"): "stand", ("15", "3"): "stand", ("15", "4"): "stand", ("15", "5"): "stand", ("15", "6"): "stand", ("15", "7"): "hit", ("15", "8"): "hit", ("15", "9"): "hit", ("15", "10"): "hit", ("15", "A"): "hit",
    ("16", "2"): "stand", ("16", "3"): "stand", ("16", "4"): "stand", ("16", "5"): "stand", ("16", "6"): "stand", ("16", "7"): "hit", ("16", "8"): "hit", ("16", "9"): "hit", ("16", "10"): "hit", ("16", "A"): "hit",
    ("17", "2"): "stand", ("17", "3"): "stand", ("17", "4"): "stand", ("17", "5"): "stand", ("17", "6"): "stand", ("17", "7"): "stand", ("17", "8"): "stand", ("17", "9"): "stand", ("17", "10"): "stand", ("17", "A"): "stand",
    ("18", "2"): "stand", ("18", "3"): "stand", ("18", "4"): "stand", ("18", "5"): "stand", ("18", "6"): "stand", ("18", "7"): "stand", ("18", "8"): "stand", ("18", "9"): "stand", ("18", "10"): "stand", ("18", "A"): "stand",
    ("19", "2"): "stand", ("19", "3"): "stand", ("19", "4"): "stand", ("19", "5"): "stand", ("19", "6"): "stand", ("19", "7"): "stand", ("19", "8"): "stand", ("19", "9"): "stand", ("19", "10"): "stand", ("19", "A"): "stand",
    ("20", "2"): "stand", ("20", "3"): "stand", ("20", "4"): "stand", ("20", "5"): "stand", ("20", "6"): "stand", ("20", "7"): "stand", ("20", "8"): "stand", ("20", "9"): "stand", ("20", "10"): "stand", ("20", "A"): "stand",
    ("A,2", "2"): "hit", ("A,2", "3"): "hit", ("A,2", "4"): "hit", ("A,2", "5"): "double", ("A,2", "6"): "double", ("A,2", "7"): "hit", ("A,2", "8"): "hit", ("A,2", "9"): "hit", ("A,2", "10"): "hit", ("A,2", "A"): "hit",
    ("A,3", "2"): "hit", ("A,3", "3"): "hit", ("A,3", "4"): "hit", ("A,3", "5"): "double", ("A,3", "6"): "double", ("A,3", "7"): "hit", ("A,3", "8"): "hit", ("A,3", "9"): "hit", ("A,3", "10"): "hit", ("A,3", "A"): "hit",
    ("A,4", "2"): "hit", ("A,4", "3"): "hit", ("A,4", "4"): "double", ("A,4", "5"): "double", ("A,4", "6"): "double", ("A,4", "7"): "hit", ("A,4", "8"): "hit", ("A,4", "9"): "hit", ("A,4", "10"): "hit", ("A,4", "A"): "hit",
    ("A,5", "2"): "hit", ("A,5", "3"): "hit", ("A,5", "4"): "double", ("A,5", "5"): "double", ("A,5", "6"): "double", ("A,5", "7"): "hit", ("A,5", "8"): "hit", ("A,5", "9"): "hit", ("A,5", "10"): "hit", ("A,5", "A"): "hit",
    ("A,6", "2"): "hit", ("A,6", "3"): "double", ("A,6", "4"): "double", ("A,6", "5"): "double", ("A,6", "6"): "double", ("A,6", "7"): "hit", ("A,6", "8"): "hit", ("A,6", "9"): "hit", ("A,6", "10"): "hit", ("A,6", "A"): "hit",
    ("A,7", "2"): "stand", ("A,7", "3"): "double", ("A,7", "4"): "double", ("A,7", "5"): "double", ("A,7", "6"): "double", ("A,7", "7"): "stand", ("A,7", "8"): "stand", ("A,7", "9"): "hit", ("A,7", "10"): "hit", ("A,7", "A"): "hit",
    ("A,8", "2"): "stand", ("A,8", "3"): "stand", ("A,8", "4"): "stand", ("A,8", "5"): "stand", ("A,8", "6"): "stand", ("A,8", "7"): "stand", ("A,8", "8"): "stand", ("A,8", "9"): "stand", ("A,8", "10"): "stand", ("A,8", "A"): "stand",
    ("A,9", "2"): "stand", ("A,9", "3"): "stand", ("A,9", "4"): "stand", ("A,9", "5"): "stand", ("A,9", "6"): "stand", ("A,9", "7"): "stand", ("A,9", "8"): "stand", ("A,9", "9"): "stand", ("A,9", "10"): "stand", ("A,9", "A"): "stand",
    ("A,10", "2"): "stand", ("A,10", "3"): "stand", ("A,10", "4"): "stand", ("A,10", "5"): "stand", ("A,10", "6"): "stand", ("A,10", "7"): "stand", ("A,10", "8"): "stand", ("A,10", "9"): "stand", ("A,10", "10"): "stand", ("A,10", "A"): "stand",
    ("A,A", "2"): "split", ("A,A", "3"): "split", ("A,A", "4"): "split", ("A,A", "5"): "split", ("A,A", "6"): "split", ("A,A", "7"): "split", ("A,A", "8"): "split", ("A,A", "9"): "split", ("A,A", "10"): "split", ("A,A", "A"): "split",
    ("2,2", "2"): "split", ("2,2", "3"): "split", ("2,2", "4"): "split", ("2,2", "5"): "split", ("2,2", "6"): "split", ("2,2", "7"): "split", ("2,2", "8"): "hit", ("2,2", "9"): "hit", ("2,2", "10"): "hit", ("2,2", "A"): "hit",
    ("3,3", "2"): "split", ("3,3", "3"): "split", ("3,3", "4"): "split", ("3,3", "5"): "split", ("3,3", "6"): "split", ("3,3", "7"): "split", ("3,3", "8"): "hit", ("3,3", "9"): "hit", ("3,3", "10"): "hit", ("3,3", "A"): "hit",
    ("4,4", "2"): "hit", ("4,4", "3"): "hit", ("4,4", "4"): "hit", ("4,4", "5"): "split", ("4,4", "6"): "split", ("4,4", "7"): "hit", ("4,4", "8"): "hit", ("4,4", "9"): "hit", ("4,4", "10"): "hit", ("4,4", "A"): "hit",
    ("5,5", "2"): "double", ("5,5", "3"): "double", ("5,5", "4"): "double", ("5,5", "5"): "double", ("5,5", "6"): "double", ("5,5", "7"): "double", ("5,5", "8"): "double", ("5,5", "9"): "double", ("5,5", "10"): "hit", ("5,5", "A"): "hit",
    ("6,6", "2"): "split", ("6,6", "3"): "split", ("6,6", "4"): "split", ("6,6", "5"): "split", ("6,6", "6"): "split", ("6,6", "7"): "hit", ("6,6", "8"): "hit", ("6,6", "9"): "hit", ("6,6", "10"): "hit", ("6,6", "A"): "hit",
    ("7,7", "2"): "split", ("7,7", "3"): "split", ("7,7", "4"): "split", ("7,7", "5"): "split", ("7,7", "6"): "split", ("7,7", "7"): "split", ("7,7", "8"): "hit", ("7,7", "9"): "hit", ("7,7", "10"): "hit", ("7,7", "A"): "hit",
    ("8,8", "2"): "split", ("8,8", "3"): "split", ("8,8", "4"): "split", ("8,8", "5"): "split", ("8,8", "6"): "split", ("8,8", "7"): "split", ("8,8", "8"): "split", ("8,8", "9"): "split", ("8,8", "10"): "split", ("8,8", "A"): "split",
    ("9,9", "2"): "split", ("9,9", "3"): "split", ("9,9", "4"): "split", ("9,9", "5"): "split", ("9,9", "6"): "split", ("9,9", "7"): "stand", ("9,9", "8"): "split", ("9,9", "9"): "split", ("9,9", "10"): "stand", ("9,9", "A"): "stand",
    ("10,10", "2"): "stand", ("10,10", "3"): "stand", ("10,10", "4"): "stand", ("10,10", "5"): "stand", ("10,10", "6"): "stand", ("10,10", "7"): "stand", ("10,10", "8"): "stand", ("10,10", "9"): "stand", ("10,10", "10"): "stand", ("10,10", "A"): "stand",
}

NUMBER = ["a", "2", "3", "4", "5", "6", "7", "8", "9", "t", "j", "q", "k"]
COLOR = ["c", "d", "h", "s"]

BET_AMOUNT = {
    "1k": 1, "2.5k": 2.5, "5k": 5, "10k": 10, 
    "25k": 25, "50k": 50, "100k": 100, "200k": 200, 
    "500k": 500, "1m": 1000, "2.5m": 2500, "5m": 5000, 
    "10m": 10000, "20m": 20000, "50m": 50000, "100m": 100000,
}

BUTTON_WIDTH_PERCENT, BUTTON_HEIGHT_PERCENT = 0.112, 0.106
FIRST_HAND_X_PERCENT = (0.466, 0.475)
SPLIT_FIRST_GROUP_FIRST_HAND_X_PERCENT = (0.388, 0.396)
SPLIT_SECOND_GROUP_FIRST_HAND_X_PERCENT = (0.952, 0.962)
SECOND_HAND_X_PERCENT = (0.489, 0.496)
SPLIT_FIRST_GROUP_SECOND_HAND_X_PERCENT = (0.411, 0.418)
SPLIT_SECOND_GROUP_SECOND_HAND_X_PERCENT = (0.993, 1.003)
OP_POS_PERCENT = {"stand": (0.444, 0.897), "hit": (0.309, 0.895), "double": (0.585, 0.897), "split": (0.715, 0.897)}
FIRST_HAND_X, SPLIT_FIRST_GROUP_FIRST_HAND_X, SPLIT_SECOND_GROUP_FIRST_HAND_X = (895, 912), (744, 762), (1028, 1040)
SECOND_HAND_X, SPLIT_FIRST_GROUP_SECOND_HAND_X, SPLIT_SECOND_GROUP_SECOND_HAND_X = (939, 953), (789, 803), (1072, 1084)
OP_POS = {"stand": (852, 969), "hit": (594, 967), "double": (1123, 969), "split": (1373, 969)}
BUTTON_WIDTH, BUTTON_HEIGHT = 215, 115
WINDOW_WIDTH, WINDOW_HEIGHT = 1920, 1080

def is_close(pt1, pt2, threshold=8):
    return np_sqrt((pt1[0] - pt2[0]) ** 2 + (pt1[1] - pt2[1]) ** 2) < threshold

def card_num_from_card_name(card_name):
    if card_name[1] in ["t", "j", "q", "k"]: return 10
    elif card_name[1] == "a": return 11
    else: return int(card_name[1])

def card_num_str_from_card_name(card_name):
    if card_name[1] in ["t", "j", "q", "k"]: return "10"
    elif card_name[1] == "a": return "A"
    else: return card_name[1]

def card_suite_from_two_card_num(card_num1: int, card_num2: int) -> str:
    if card_num1 == card_num2:
        if card_num1 == 11 and card_num2 == 11: return "A,A"
        return str(card_num1) + "," + str(card_num2)
    elif card_num1 == 11 or card_num2 == 11:
        if card_num1 == 11 and card_num2 == 11: return "A,A"
        elif card_num1 == 11: return "A," + str(card_num2)
        else: return "A," + str(card_num1)
    else: return str(card_num1 + card_num2)

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

def safe_imread(file_path, flag=0):
    return cv2.imread(resource_path(file_path), flag)

def safe_screenshot(file_path):
    os.makedirs(os.path.dirname(resource_path(file_path)), exist_ok=True)
    screenshot(resource_path(file_path))

class ProgramThread(threading.Thread):
    BET_TABLES = [
        ["1k", "2.5k", "5k", "10k"], ["25k", "50k", "100k", "200k"],
        ["500k", "1m", "2.5m", "5m"], ["10m", "20m", "50m", "100m"]
    ]
    def __init__(self, initial_bet, use_martingale, queue):
        super().__init__()
        self.initial_bet = initial_bet
        self.use_martingale = use_martingale
        self.queue = queue
        self.running = True
        self.image_prefix = "image/en-us/"
        self.card_images = {c+n: safe_imread(fr"image/card/{c+n}.png", 0) for n in NUMBER for c in COLOR}
        self.martingale_index = 0
        self.current_table_bets = None
        if self.use_martingale:
            for table in self.BET_TABLES:
                if self.initial_bet in table:
                    self.current_table_bets = table
                    self.martingale_index = table.index(self.initial_bet)
                    break
        if self.current_table_bets is None:
            self.current_table_bets = [self.initial_bet]
            self.use_martingale = False
        self.bet_images = {}
        for bet_amount in self.current_table_bets:
            path = r"image/bet/bet" + bet_amount + ".png"
            image = safe_imread(path, 0)
            if image is None:
                self.queue.put(("error", f"Failed to load bet image: {path}"))
                self.running = False
                return
            self.bet_images[bet_amount] = image

    def compare(self, target, screen):
        if target is None: return None
        res = matchTemplate(screen, target, TM_CCOEFF_NORMED)
        _, val, _, loc = minMaxLoc(res)
        return loc if val >= 0.9 else None

    def clickz(self, top_left):
        x = top_left[0] + BUTTON_WIDTH / 2
        y = top_left[1] + BUTTON_HEIGHT / 2
        pyautogui.click(x, y, button="left", duration=0.25)
        pyautogui.moveTo(WINDOW_WIDTH / 2, WINDOW_HEIGHT / 2, duration=0.25)

    def run(self):
        is_doubled, split_round = False, 0
        win, lose, bust, draw, double, stand, blackjack = (safe_imread(self.image_prefix + f"{name}.png", 0) for name in ["win", "lose", "bust", "draw", "double", "stand", "blackjack"])
        if any(asset is None for asset in [win, lose, bust, draw, double, stand, blackjack]) or not self.card_images:
            self.queue.put(("error", "One or more essential image assets could not be loaded."))
            return
        while self.running:
            safe_screenshot("image/screen.png")
            screen = safe_imread(r"image/screen.png", 0)
            screen = resize(screen, (WINDOW_WIDTH, WINDOW_HEIGHT))
            current_bet_str = self.current_table_bets[self.martingale_index]
            bet_k = BET_AMOUNT[current_bet_str]
            if self.compare(win, screen):
                amount_rate = 2 if is_doubled else 1
                is_doubled, split_round = False, 0
                self.queue.put(("stat_update", (amount_rate, "win", bet_k)))
                if self.use_martingale: self.martingale_index = 0
                sleep(2)
            elif self.compare(lose, screen):
                amount_rate = 2 if is_doubled else 1
                is_doubled, split_round = False, 0
                self.queue.put(("stat_update", (amount_rate, "lose", bet_k)))
                if self.use_martingale: self.martingale_index = (self.martingale_index + 1) % len(self.current_table_bets)
                sleep(2)
            elif self.compare(bust, screen) and self.compare(bust, screen)[1] > WINDOW_HEIGHT / 2:
                amount_rate = 2 if is_doubled else 1
                is_doubled, split_round = False, 0
                self.queue.put(("stat_update", (amount_rate, "lose", bet_k)))
                if self.use_martingale: self.martingale_index = (self.martingale_index + 1) % len(self.current_table_bets)
                sleep(2)
            elif self.compare(draw, screen):
                is_doubled, split_round = False, 0
                self.queue.put(("stat_update", (1, "draw", 0)))
                sleep(2)
            elif self.compare(blackjack, screen) and self.compare(blackjack, screen)[1] > WINDOW_HEIGHT / 2:
                is_doubled, split_round = False, 0
                self.queue.put(("stat_update", (1.5, "win", bet_k)))
                if self.use_martingale: self.martingale_index = 0
                sleep(2)
            elif self.compare(double, screen) or self.compare(stand, screen):
                self.handle_player_turn(screen, split_round, is_doubled)
            else:
                game_state_found = any([self.compare(img, screen) for img in [win, lose, bust, draw, blackjack, double, stand]])
                if not game_state_found:
                    bet_image_to_find = self.bet_images.get(current_bet_str)
                    loc = self.compare(bet_image_to_find, screen)
                    if loc:
                        self.clickz(loc)
                        sleep(1)

    def handle_player_turn(self, screen, split_round, is_doubled):
        first_card, second_card, dealer_card = "", "", ""
        detected_coords = []
        for card_name, card_image in self.card_images.items():
            res = matchTemplate(screen, card_image, TM_CCOEFF_NORMED)
            locs = np_where(res >= 0.95)
            for x, y in zip(*locs[::-1]):
                if not any(is_close((x, y), coord) for coord in detected_coords):
                    detected_coords.append((x,y))
                    if y < WINDOW_HEIGHT / 2: dealer_card = card_name
                    else:
                        if not first_card: first_card = card_name
                        elif not second_card: second_card = card_name
        if not all([first_card, second_card, dealer_card]): return
        card_num1, card_num2 = card_num_from_card_name(first_card), card_num_from_card_name(second_card)
        if card_num1 + card_num2 == 21:
            self.queue.put(("round_info", (dealer_card, f"{first_card},{second_card}", "stand")))
            return
        dealer_card_num_str = card_num_str_from_card_name(dealer_card)
        strategy = CHEAT_SHEET[(card_suite_from_two_card_num(card_num1, card_num2), dealer_card_num_str)]
        if strategy == "double": is_doubled = True
        self.queue.put(("round_info", (dealer_card, f"{first_card},{second_card}", strategy)))
        self.clickz(OP_POS[strategy])
    
    def stop(self):
        self.running = False

class App(customtkinter.CTk):
    def __init__(self):
        super().__init__()
        self.title("Blackjack bot - by Zentrary")
        self.geometry("480x680")
        self.resizable(False, False)
        customtkinter.set_appearance_mode("Dark")
        customtkinter.set_default_color_theme("blue")
        self.program_thread = None
        self.queue = queue.Queue()
        self.hotkey = "f10"
        self.hotkey_active = False
        self.bet_options = [
            "--- LOW ---", "1k", "2.5k", "5k", "10k",
            "--- NORMAL ---", "25k", "50k", "100k", "200k",
            "--- HIGH ---", "500k", "1m", "2.5m", "5m",
            "--- XTREAM ---", "10m", "20m", "50m", "100m"
        ]
        self.reset_stats()
        self.init_ui()
        self.load_settings()
        self.process_queue()
        self.protocol("WM_DELETE_WINDOW", self.on_closing)

    def init_ui(self):
        self.grid_columnconfigure(0, weight=1)
        title_label = customtkinter.CTkLabel(self, text="Blackjack Bot Player", font=customtkinter.CTkFont(size=20, weight="bold"))
        title_label.grid(row=0, column=0, padx=20, pady=(10, 5), sticky="ew")
        config_group = customtkinter.CTkFrame(self, corner_radius=8)
        config_group.grid(row=1, column=0, padx=20, pady=5, sticky="ew")
        config_group.grid_columnconfigure(1, weight=1)
        config_title = customtkinter.CTkLabel(config_group, text="Configuration", font=customtkinter.CTkFont(weight="bold"))
        config_title.grid(row=0, column=0, columnspan=2, pady=(5,5))
        customtkinter.CTkLabel(config_group, text="Bet Amount:").grid(row=1, column=0, padx=10, pady=2, sticky="w")
        self.bet_input = customtkinter.CTkComboBox(config_group, values=self.bet_options, command=self.validate_bet_selection)
        self.bet_input.grid(row=1, column=1, padx=10, pady=2, sticky="ew")
        customtkinter.CTkLabel(config_group, text="Game Rounds:").grid(row=2, column=0, padx=10, pady=2, sticky="w")
        self.rounds_input = customtkinter.CTkEntry(config_group, placeholder_text="1000")
        self.rounds_input.grid(row=2, column=1, padx=10, pady=2, sticky="ew")
        customtkinter.CTkLabel(config_group, text="Target Profit (k):").grid(row=3, column=0, padx=10, pady=2, sticky="w")
        self.profit_input = customtkinter.CTkEntry(config_group, placeholder_text="100")
        self.profit_input.grid(row=3, column=1, padx=10, pady=2, sticky="ew")
        customtkinter.CTkLabel(config_group, text="Loss Limit (k):").grid(row=4, column=0, padx=10, pady=2, sticky="w")
        self.loss_input = customtkinter.CTkEntry(config_group, placeholder_text="100")
        self.loss_input.grid(row=4, column=1, padx=10, pady=2, sticky="ew")
        hotkey_frame = customtkinter.CTkFrame(config_group, fg_color="transparent")
        hotkey_frame.grid(row=5, column=0, columnspan=2, padx=10, pady=2, sticky="ew")
        customtkinter.CTkLabel(hotkey_frame, text="Hotkey:").pack(side="left")
        self.hotkey_display = customtkinter.CTkLabel(hotkey_frame, text=self.hotkey.upper())
        self.hotkey_display.pack(side="left", padx=5)
        self.hotkey_button = customtkinter.CTkButton(hotkey_frame, text="Change", command=self.change_hotkey, width=80)
        self.hotkey_button.pack(side="left", padx=5)
        self.martingale_checkbox = customtkinter.CTkCheckBox(config_group, text="Use Martingale Strategy")
        self.martingale_checkbox.grid(row=6, column=0, columnspan=2, padx=10, pady=5, sticky="w")

        status_group = customtkinter.CTkFrame(self, corner_radius=8)
        status_group.grid(row=2, column=0, padx=20, pady=5, sticky="ew")
        status_group.grid_columnconfigure((1, 3), weight=1)
        customtkinter.CTkLabel(status_group, text="Live Status", font=customtkinter.CTkFont(weight="bold")).grid(row=0, column=0, columnspan=4, pady=(5,5))
        customtkinter.CTkLabel(status_group, text="Status:").grid(row=1, column=0, padx=10, pady=2, sticky="w")
        self.status_indicator = customtkinter.CTkLabel(status_group, text="Idle", text_color="#D8DEE9")
        self.status_indicator.grid(row=1, column=1, columnspan=3, padx=10, pady=2, sticky="w")
        customtkinter.CTkLabel(status_group, text="Rounds:").grid(row=2, column=0, padx=10, pady=2, sticky="w")
        self.rounds_display = customtkinter.CTkLabel(status_group, text="0 / 1000")
        self.rounds_display.grid(row=2, column=1, padx=10, pady=2, sticky="w")
        customtkinter.CTkLabel(status_group, text="Wins:").grid(row=3, column=0, padx=10, pady=2, sticky="w")
        self.wins_display = customtkinter.CTkLabel(status_group, text="0")
        self.wins_display.grid(row=3, column=1, padx=10, pady=2, sticky="w")
        customtkinter.CTkLabel(status_group, text="Losses:").grid(row=3, column=2, padx=10, pady=2, sticky="w")
        self.losses_display = customtkinter.CTkLabel(status_group, text="0")
        self.losses_display.grid(row=3, column=3, padx=10, pady=2, sticky="w")
        customtkinter.CTkLabel(status_group, text="Net Profit:").grid(row=4, column=0, padx=10, pady=2, sticky="w")
        self.profit_display = customtkinter.CTkLabel(status_group, text="0")
        self.profit_display.grid(row=4, column=1, padx=10, pady=2, sticky="w")
        customtkinter.CTkLabel(status_group, text="Draws:").grid(row=4, column=2, padx=10, pady=2, sticky="w")
        self.draws_display = customtkinter.CTkLabel(status_group, text="0")
        self.draws_display.grid(row=4, column=3, padx=10, pady=2, sticky="w")
        game_info_group = customtkinter.CTkFrame(self, corner_radius=8)
        game_info_group.grid(row=3, column=0, padx=20, pady=5, sticky="ew")
        game_info_group.grid_columnconfigure(1, weight=1)
        customtkinter.CTkLabel(game_info_group, text="Live Game", font=customtkinter.CTkFont(weight="bold")).grid(row=0, column=0, columnspan=2, pady=(5,5))
        customtkinter.CTkLabel(game_info_group, text="Dealer's Card:").grid(row=1, column=0, padx=10, pady=2, sticky="w")
        self.dealer_card_display = customtkinter.CTkLabel(game_info_group, text="N/A")
        self.dealer_card_display.grid(row=1, column=1, padx=10, pady=2, sticky="w")
        customtkinter.CTkLabel(game_info_group, text="Your Cards:").grid(row=2, column=0, padx=10, pady=2, sticky="w")
        self.player_cards_display = customtkinter.CTkLabel(game_info_group, text="N/A")
        self.player_cards_display.grid(row=2, column=1, padx=10, pady=2, sticky="w")
        customtkinter.CTkLabel(game_info_group, text="Recommended Action:").grid(row=3, column=0, padx=10, pady=2, sticky="w")
        self.action_display = customtkinter.CTkLabel(game_info_group, text="N/A", text_color="#8FBCBB", font=customtkinter.CTkFont(weight="bold"))
        self.action_display.grid(row=3, column=1, padx=10, pady=2, sticky="w")
        self.control_button = customtkinter.CTkButton(self, text="Start Automation", command=self.toggle_program, height=40, font=customtkinter.CTkFont(size=14, weight="bold"))
        self.control_button.grid(row=4, column=0, padx=20, pady=10, sticky="sew")
        self.update_button_style()

    def validate_bet_selection(self, selection):
        if selection.startswith("---"):
            self.bet_input.set("1k")

    def update_button_style(self, running=False):
        if running: self.control_button.configure(text="Stop Automation", fg_color="#BF616A", hover_color="#D08770")
        else: self.control_button.configure(text="Start Automation", fg_color="#A3BE8C", text_color="#2E3440", hover_color="#B4D39C")

    def toggle_program(self, event=None):
        if self.program_thread is None or not self.program_thread.is_alive(): self.start_program()
        else: self.stop_program("Stopped by user.")

    def set_hotkey_active(self, active):
        if self.hotkey_active == active: return
        try:
            if active: keyboard.add_hotkey(self.hotkey, self.toggle_program, suppress=True)
            else: keyboard.remove_hotkey(self.hotkey)
            self.hotkey_active = active
        except Exception as e: self.show_error_message(f"Failed to set hotkey '{self.hotkey}':\n{e}")

    def change_hotkey(self):
        self.hotkey_button.configure(text="Press a key...", state="disabled")
        threading.Thread(target=self._threaded_read_key, daemon=True).start()

    def _threaded_read_key(self):
        key = keyboard.read_key(suppress=True)
        self.queue.put(("hotkey_captured", key))

    def start_program(self):
        self.set_hotkey_active(True)
        winsound.Beep(1000, 150)
        self.reset_stats()
        bet_amount = self.bet_input.get()
        if bet_amount.startswith("---"):
            self.show_error_message("Please select a valid bet amount.")
            self.set_hotkey_active(False)
            winsound.Beep(600, 150)
            return
        use_martingale = self.martingale_checkbox.get() == 1
        self.program_thread = ProgramThread(bet_amount, use_martingale, self.queue)
        if self.program_thread.running:
            self.program_thread.start()
            self.status_indicator.configure(text="Running", text_color="#A3BE8C")
            self.update_button_style(running=True)
            self.set_controls_enabled(False)
        else:
            self.set_hotkey_active(False)
            winsound.Beep(600, 150)

    def stop_program(self, reason=""):
        self.set_hotkey_active(False)
        winsound.Beep(600, 150)
        if self.program_thread and self.program_thread.is_alive():
            self.program_thread.stop()
            self.program_thread = None
        self.status_indicator.configure(text=f"Idle ({reason})", text_color="#D8DEE9")
        self.update_button_style(running=False)
        self.set_controls_enabled(True)

    def process_queue(self):
        try:
            message_type, data = self.queue.get_nowait()
            if message_type == "stat_update": self.update_stat(*data)
            elif message_type == "round_info": self.update_round_info(*data)
            elif message_type == "error": self.show_error_message(data)
            elif message_type == "hotkey_captured":
                self.set_hotkey_active(False)
                self.hotkey = data
                self.hotkey_display.configure(text=self.hotkey.upper())
                self.hotkey_button.configure(text="Change", state="normal")
                messagebox.showinfo("Hotkey Set", f"Hotkey has been set to '{self.hotkey.upper()}'.")
                if self.program_thread and self.program_thread.is_alive():
                    self.set_hotkey_active(True)
        except queue.Empty: pass
        finally: self.after(100, self.process_queue)

    def show_error_message(self, error_message):
        self.stop_program("Error")
        messagebox.showerror("Error", error_message)

    def update_stat(self, bet_rate, condition, bet_k):
        self.total_rounds += 1
        base_bet = bet_k * 1000
        if condition == "win": self.total_wins += 1; self.net_profit += base_bet * bet_rate
        elif condition == "lose": self.total_losses += 1; self.net_profit -= base_bet * bet_rate
        else: self.total_draws += 1
        self.update_display()
        try:
            rounds_limit = int(self.rounds_input.get())
            profit_target = int(self.profit_input.get()) * 1000
            loss_limit = int(self.loss_input.get()) * 1000
        except (ValueError, TypeError):
            self.show_error_message("Invalid number in configuration fields."); return
        if self.total_rounds >= rounds_limit: self.stop_program("Rounds limit reached.")
        elif profit_target > 0 and self.net_profit >= profit_target: self.stop_program("Profit target reached.")
        elif loss_limit > 0 and self.net_profit <= -loss_limit: self.stop_program("Loss limit reached.")
            
    def update_round_info(self, dealer, player, action):
        self.dealer_card_display.configure(text=str(dealer))
        self.player_cards_display.configure(text=str(player))
        self.action_display.configure(text=action.capitalize())

    def update_display(self):
        try:
            rounds_text = self.rounds_input.get()
            self.rounds_display.configure(text=f"{self.total_rounds} / {rounds_text if rounds_text else '0'}")
        except: self.rounds_display.configure(text=f"{self.total_rounds} / 0")
        self.wins_display.configure(text=str(self.total_wins))
        self.losses_display.configure(text=str(self.total_losses))
        self.draws_display.configure(text=str(self.total_draws))
        self.profit_display.configure(text=f"{self.net_profit:,.0f}")
        self.profit_display.configure(text_color="#A3BE8C" if self.net_profit >= 0 else "#BF616A")

    def reset_stats(self):
        self.total_rounds, self.total_wins, self.total_losses, self.total_draws, self.net_profit = 0, 0, 0, 0, 0
        if hasattr(self, 'rounds_display'):
             self.update_display()
             self.update_round_info("N/A", "N/A", "N/A")

    def set_controls_enabled(self, enabled):
        state = "normal" if enabled else "disabled"
        for widget in [self.bet_input, self.rounds_input, self.profit_input, self.loss_input, self.hotkey_button, self.martingale_checkbox]:
            widget.configure(state=state)
        
    def save_settings(self):
        settings = {
            "bet_amount": self.bet_input.get(),
            "game_rounds": self.rounds_input.get(),
            "target_profit": self.profit_input.get(),
            "loss_limit": self.loss_input.get(),
            "use_martingale": self.martingale_checkbox.get(),
            "hotkey": self.hotkey,
        }
        with open("settings.json", "w") as f:
            json.dump(settings, f, indent=4)
            
    def load_settings(self):
        try:
            with open("settings.json", "r") as f:
                settings = json.load(f)
                self.bet_input.set(settings.get("bet_amount", "1k"))
                self.rounds_input.delete(0, "end")
                self.rounds_input.insert(0, settings.get("game_rounds", "1000"))
                self.profit_input.delete(0, "end")
                self.profit_input.insert(0, settings.get("target_profit", "100"))
                self.loss_input.delete(0, "end")
                self.loss_input.insert(0, settings.get("loss_limit", "100"))   
                
                if settings.get("use_martingale", 0) == 1:
                    self.martingale_checkbox.select()
                else:
                    self.martingale_checkbox.deselect()

                self.hotkey = settings.get("hotkey", "f10")
                self.hotkey_display.configure(text=self.hotkey.upper())
        except (FileNotFoundError, json.JSONDecodeError):
            pass

    def on_closing(self):
        self.save_settings()
        self.set_hotkey_active(False)
        if self.program_thread and self.program_thread.is_alive():
            self.program_thread.stop()
        self.destroy()

if __name__ == "__main__":
    simplefilter("ignore")
    pyautogui.FAILSAFE = False
    app = App()
    app.mainloop()