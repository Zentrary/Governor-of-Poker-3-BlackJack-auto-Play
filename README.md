# Blackjack Automation Engine

*I couldn't find the file 'Program.png'. I've added a placeholder below. Please provide the correct image name, and I will add it.*

![Program GUI](<REPLACE_WITH_IMAGE_PATH>)

A bot designed to automate playing Blackjack based on a predefined strategy. It reads the screen to identify cards and game states, and then simulates mouse clicks to perform actions.

## Features

- **Automated Gameplay**: Plays Blackjack automatically based on a standard basic strategy table.
- **Configurable limits**: Set limits for the number of rounds, target profit, or maximum loss to control the bot's runtime.
- **Martingale Strategy**: Optionally uses the Martingale betting system, automatically increasing bets after a loss and resetting after a win.
- **Customizable Bet Levels**: The bot supports a wide range of bet amounts, which are grouped into levels (Low, Normal, High, Xtream).
- **Global Hotkey**: Start and stop the bot at any time using a global hotkey, which can be configured within the application.
- **Settings Persistence**: The application saves all your settings (bet amounts, limits, hotkey, etc.) when you close it and automatically loads them the next time it starts.
- **Audio Feedback**: Provides simple audio cues (beeps) when the bot is started or stopped.

## How to Run

### Prerequisites
- Python 3.x

### Installation & Execution

1. **Clone the repository or download the files.**

2. **Install the required libraries.**
   A `requirements.txt` file has been provided. Run the following command in your terminal in the project directory:
   ```sh
   pip install -r requirements.txt
   ```

3. **Run the application.**
   ```sh
   python main.py
   ```

## Configuration

The user interface allows you to configure the following options:

- **Bet Amount**: Select your starting bet amount. This is also used to determine the "table" for the Martingale strategy.
- **Game Rounds**: The maximum number of rounds the bot will play before stopping.
- **Target Profit (k)**: The bot will stop if it reaches this amount of profit (in thousands).
- **Loss Limit (k)**: The bot will stop if its net profit drops to this negative amount (in thousands).
- **Hotkey**: A button to change the global start/stop key. Click "Change", then press the desired key.
- **Use Martingale Strategy**: A checkbox to enable or disable the Martingale betting feature.

---

# (ภาษาไทย) โปรแกรมเล่นแบล็คแจ็คอัตโนมัติ

*ผมหาไฟล์ชื่อ 'Program.png' ไม่เจอ จึงได้ใส่ข้อความตัวยึดตำแหน่งไว้ด้านล่าง หากคุณมีชื่อไฟล์ที่ถูกต้อง กรุณาแจ้งให้ทราบเพื่อที่จะได้เพิ่มเข้าไปในนี้ครับ*

![Program GUI](<REPLACE_WITH_IMAGE_PATH>)

บอทที่ออกแบบมาเพื่อเล่นเกมแบล็คแจ็คโดยอัตโนมัติตามกลยุทธ์ที่กำหนดไว้ โปรแกรมจะทำการอ่านหน้าจอเพื่อระบุไพ่และสถานะของเกม จากนั้นจะจำลองการคลิกเมาส์เพื่อดำเนินการต่างๆ

## คุณสมบัติ

- **เล่นเกมอัตโนมัติ**: เล่นแบล็คแจ็คตามตารางกลยุทธ์พื้นฐาน (Basic Strategy) โดยอัตโนมัติ
- **กำหนดขีดจำกัดได้**: สามารถตั้งค่าจำนวนรอบที่จะเล่น, กำไรเป้าหมาย, หรือขีดจำกัดการขาดทุนเพื่อควบคุมการทำงานของบอท
- **กลยุทธ์ Martingale**: สามารถเลือกใช้ระบบการเดินเงินแบบ Martingale ได้ โดยจะเพิ่มเงินเดิมพันโดยอัตโนมัติเมื่อแพ้ และกลับไปเริ่มต้นใหม่เมื่อชนะ
- **ระดับการเดิมพันที่ปรับได้**: รองรับจำนวนเงินเดิมพันที่หลากหลาย ซึ่งจัดกลุ่มเป็นระดับต่างๆ (Low, Normal, High, Xtream)
- **ปุ่มลัด (Hotkey)**: เริ่มและหยุดบอทได้ตลอดเวลาโดยใช้ปุ่มลัด (Global Hotkey) ซึ่งสามารถตั้งค่าได้เองภายในโปรแกรม
- **บันทึกการตั้งค่า**: โปรแกรมจะบันทึกการตั้งค่าล่าสุดของคุณทั้งหมด (จำนวนเงินเดิมพัน, ขีดจำกัด, ปุ่มลัด ฯลฯ) เมื่อปิดโปรแกรม และจะโหลดการตั้งค่านั้นกลับมาเมื่อเปิดโปรแกรมครั้งถัดไป
- **เสียงตอบสนอง**: มีเสียง "บี๊บ" เพื่อแจ้งเตือนเมื่อบอทเริ่มหรือหยุดทำงาน

## วิธีการใช้งาน

### สิ่งที่ต้องมี
- Python 3.x

### การติดตั้งและรันโปรแกรม

1. **Clone repository หรือดาวน์โหลดไฟล์ทั้งหมด**

2. **ติดตั้งไลบรารีที่จำเป็น**
   มีไฟล์ `requirements.txt` เตรียมไว้ให้แล้ว รันคำสั่งต่อไปนี้ใน terminal ของคุณที่อยู่ในโฟลเดอร์ของโปรเจค:
   ```sh
   pip install -r requirements.txt
   ```

3. **รันโปรแกรม**
   ```sh
   python main.py
   ```

## การตั้งค่า

หน้าจอของโปรแกรมสามารถตั้งค่าต่างๆ ได้ดังนี้:

- **Bet Amount**: เลือกจำนวนเงินเดิมพันเริ่มต้นของคุณ และใช้เพื่อกำหนด "โต๊ะ" สำหรับกลยุทธ์ Martingale
- **Game Rounds**: จำนวนรอบสูงสุดที่บอทจะเล่นก่อนที่จะหยุดทำงาน
- **Target Profit (k)**: บอทจะหยุดทำงานหากทำกำไรได้ถึงจำนวนนี้ (หน่วยเป็นพัน)
- **Loss Limit (k)**: บอทจะหยุดทำงานหากขาดทุนถึงจำนวนนี้ (หน่วยเป็นพัน)
- **Hotkey**: ปุ่มสำหรับเปลี่ยนคีย์ลัดเพื่อเริ่ม/หยุดการทำงาน คลิกที่ "Change" แล้วกดปุ่มที่ต้องการ
- **Use Martingale Strategy**: ช่องสำหรับเปิดหรือปิดใช้งานระบบการเดินเงินแบบ Martingale
"# Governor-of-Poker-3-BlackJack-auto-Play" 
