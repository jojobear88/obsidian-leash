## HỆ THỐNG: nhánh theo chỉ số, câu đố, dư âm lần chơi trước #################
##
## Muốn chỉnh độ khó của các nhánh, sửa các ngưỡng NG_* ngay dưới đây.

## Ngưỡng dùng chung cho cả kịch bản
define LE_THUOC_CAO = 14     # từ mức này Ren không còn nói "không" được
define THA_HOA_CAO = 10      # mở đường kết B
define THA_HOA_TOT = 15      # mở đường kết ẩn của Vespera
define CHUNG_CU_DU = 18      # đủ để lật đổ Hội Mực Đen (kết A)

default ng = False               # đang chơi lại sau khi đã xem ít nhất một kết thúc
default echoes = set()           # các "dư âm" đã nắm được, chỉ có khi chơi lại
default route = "leash"          # leash / ink / page: nhánh đang đi ở hồi ba
default watch_open = False       # đã mở được ngăn kín trong đồng hồ
default knows_time = False       # đã thấy chiếc đồng hồ đứng ở 3:12
default knows_bird = False       # biết tên con chim
default knows_number = False     # thuộc số của ông Hob
default vespera_card = False
default niko_safe = False
default niko_met = False
default blade = "none"           # cut / refuse / spare
default held_truth = 0           # số lần giữ vững lời khai
default page_restored = False
default visits = set()
default week_left = 3
default alden_open = False
default elise_known = False

## Lựa chọn thiếu chỉ số vẫn hiện, kèm điều kiện, để người chơi thấy chỉ số
## đang đóng và mở đường nào. Lựa chọn có secret=True thì bị giấu hẳn.
define config.menu_include_disabled = True

define niko = Character("Niko", image="niko", who_color="#9cc7a0")
define radio = Character("Giọng qua loa", who_color="#c8ccd8")
define reporter = Character("Ivy Renn", image="reporter", who_color="#d8b98a")
define dace = Character("Ông Dace", who_color="#c0a890")
define debtor = Character("Người thợ đóng tàu", who_color="#a8b098")
define nurse = Character("Y tá", who_color="#a8d0d8")
define isaure = Character("Dì Isaure", who_color="#d6c6e0")

init python:
    def dominant():
        """Chỉ số đang trội quyết định nhánh truyện."""
        score = {
            "leash": devotion * 1.0,
            "ink": corruption * 1.7,
            "page": evidence * 0.8,
        }
        return max(("leash", "ink", "page"), key=lambda k: score[k])

    def echo(key):
        store.echoes = set(store.echoes) | {key}
        renpy.notify("Dư âm %d/4" % len(store.echoes))

    def play_puzzle(name, **kw):
        """Mở một câu đố. Trả về True nếu giải được, False nếu bỏ cuộc."""
        return renpy.call_screen(name, **kw)

    def _rune_press(state, i):
        r, c = divmod(i, 3)
        for dr, dc in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
            a, b = r + dr, c + dc
            if 0 <= a < 3 and 0 <= b < 3:
                state[a * 3 + b] = not state[a * 3 + b]

    def _reset(state, start):
        state[:] = list(start)

    def _swap(order, a, b):
        order[a], order[b] = order[b], order[a]

    def _clock_hand(length, width, color):
        return Fixed(Solid(color, xysize=(width, length), xpos=260 - width // 2, ypos=260 - length), xysize=(520, 520))

    PUZZLE_FAIL = Play("sound", "audio/sfx_door.wav")
    PUZZLE_TICK = Play("sound", "audio/sfx_page.wav")

## Khung chung ################################################################

style pz_button is default:
    background Frame("gui/button/slot_idle_background.png", 20, 20)
    hover_background Frame("gui/button/slot_hover_background.png", 20, 20)
    padding (24, 14)
style pz_button_text is default:
    font gui.interface_text_font
    size 30
    color "#d9cdb8"
    hover_color "#fff3d8"
    insensitive_color "#6a6058"
    align (.5, .5)
    textalign .5
style pz_text is default:
    font gui.text_font
    size 27
    color "#e6dcc8"

screen puzzle_base(title, goal, hint):
    modal True
    default show_hint = False
    add Solid("#07060be6")
    frame:
        align (.5, .46) xysize (1680, 940) padding (60, 40)
        background Frame("gui/frame.png", 40, 40)
        vbox:
            xfill True spacing 14
            text title font gui.interface_text_font size 46 color "#c9a35a" xalign .5
            text goal style "pz_text" xalign .5 textalign .5 xmaximum 1480
            null height 6
            transclude
        hbox:
            align (.5, 1.0) spacing 40
            style_prefix "pz"
            textbutton ("Ẩn gợi ý" if show_hint else "Gợi ý") action ToggleLocalVariable("show_hint")
            textbutton "Bỏ cuộc" action Return(False)
        if show_hint:
            text hint style "pz_text" size 25 color "#c9a35a" align (.5, .885) textalign .5 xmaximum 1460

## 1. Ghép cặp theo manh mối ##################################################
screen puzzle_match(title, goal, clues, rows, options, answer, hint):
    default pick = [0 for r in rows]
    default wrong = 0
    use puzzle_base(title, goal, hint):
        hbox:
            xalign .5 spacing 50
            vbox:
                xsize 730 spacing 16
                for c in clues:
                    text "•  " + c style "pz_text"
            vbox:
                spacing 16
                style_prefix "pz"
                for n, r in enumerate(rows):
                    hbox:
                        spacing 18
                        text r style "pz_text" min_width 270 yalign .5
                        textbutton options[pick[n]] xysize (360, 72) action [SetDict(pick, n, (pick[n] + 1) % len(options)), PUZZLE_TICK]
                textbutton "Xác nhận" xalign 1.0 action If(pick == answer, Return(True), [SetScreenVariable("wrong", wrong + 1), PUZZLE_FAIL])
                if wrong:
                    text "Chưa đúng. ([wrong] lần)" style "pz_text" color "#c05a5a" xalign 1.0

## 2. Khóa phù văn: bấm một ô đổi cả ô kề bên #################################
screen puzzle_runes(title, goal, start, hint):
    default s = list(start)
    use puzzle_base(title, goal, hint):
        grid 3 3:
            xalign .5 spacing 14
            for i in range(9):
                button:
                    xysize (165, 145)
                    background Solid("#7d4fc0" if s[i] else "#1c1722")
                    hover_background Solid("#9a6ce0" if s[i] else "#332a40")
                    action [Function(_rune_press, s, i), PUZZLE_TICK]
                    add Transform(Solid("#f3e6ff" if s[i] else "#4a3f58", xysize=(46, 46)), rotate=45) align (.5, .5)
        hbox:
            xalign .5 spacing 30
            style_prefix "pz"
            textbutton "Đặt lại" action Function(_reset, s, start)
            textbutton "Mở khóa" sensitive all(s) action Return(True)

## 3. Chọn các khoản cộng đúng tổng ###########################################
screen puzzle_sum(title, goal, entries, target, hint):
    default on = [False for e in entries]
    $ total = sum(e[1] for e, o in zip(entries, on) if o)
    use puzzle_base(title, goal, hint):
        vpgrid:
            cols 2 xalign .5 spacing 14
            style_prefix "pz"
            for n, e in enumerate(entries):
                button:
                    style "pz_button"
                    background Frame("gui/button/slot_%s_background.png" % ("hover" if on[n] else "idle"), 20, 20)
                    xysize (720, 78)
                    action [ToggleDict(on, n), PUZZLE_TICK]
                    text e[0] style "pz_text" size 25 yalign .5 color ("#e8c47a" if on[n] else "#d9cdb8")
                    text "{:,}".format(e[1]).replace(",", ".") style "pz_text" size 27 align (1.0, .5) color ("#e8c47a" if on[n] else "#a89a86")
        null height 4
        hbox:
            xalign .5 spacing 50
            style_prefix "pz"
            text "Tổng: " + "{:,}".format(total).replace(",", ".") + " / " + "{:,}".format(target).replace(",", ".") style "pz_text" size 34 yalign .5
            textbutton "Khóa sổ" sensitive total == target action Return(True)

## 4. Ổ khóa chữ ##############################################################
screen puzzle_word(title, goal, wheels, answer, hint):
    default pos = [0 for w in wheels]
    default wrong = 0
    $ word = "".join(w[p] for w, p in zip(wheels, pos))
    use puzzle_base(title, goal, hint):
        hbox:
            xalign .5 spacing 30
            style_prefix "pz"
            for n, w in enumerate(wheels):
                vbox:
                    spacing 12
                    textbutton "+" xysize (150, 64) action [SetDict(pos, n, (pos[n] + 1) % len(w)), PUZZLE_TICK]
                    frame:
                        xysize (150, 170) background Solid("#1c1722")
                        text w[pos[n]] font gui.interface_text_font size 110 color "#e8c47a" align (.5, .5)
                    textbutton "−" xysize (150, 64) action [SetDict(pos, n, (pos[n] - 1) % len(w)), PUZZLE_TICK]
        null height 6
        style_prefix "pz"
        textbutton "Mở" xalign .5 action If(word == answer, Return(True), [SetScreenVariable("wrong", wrong + 1), PUZZLE_FAIL])
        if wrong:
            text "Ổ khóa không nhúc nhích." style "pz_text" color "#c05a5a" xalign .5

## 5. Bàn phím số #############################################################
screen puzzle_code(title, goal, answer, hint):
    default typed = ""
    default wrong = 0
    use puzzle_base(title, goal, hint):
        text (typed + "·" * (len(answer) - len(typed))) font gui.interface_text_font size 70 color "#e8c47a" xalign .5 kerning 14
        grid 3 4:
            xalign .5 spacing 12
            style_prefix "pz"
            for k in "123456789":
                textbutton k xysize (150, 84) sensitive len(typed) < len(answer) action [SetScreenVariable("typed", typed + k), PUZZLE_TICK]
            textbutton "Xóa" xysize (150, 84) action SetScreenVariable("typed", "")
            textbutton "0" xysize (150, 84) sensitive len(typed) < len(answer) action [SetScreenVariable("typed", typed + "0"), PUZZLE_TICK]
            textbutton "Gọi" xysize (150, 84) sensitive len(typed) == len(answer) action If(typed == answer, Return(True), [SetScreenVariable("typed", ""), SetScreenVariable("wrong", wrong + 1), PUZZLE_FAIL])
        if wrong:
            text "Nhầm số rồi." style "pz_text" color "#c05a5a" xalign .5

## 6. Chỉnh kim đồng hồ #######################################################
screen puzzle_clock(title, goal, answer, hint):
    default h = 12
    default m = 0
    default wrong = 0
    use puzzle_base(title, goal, hint):
        hbox:
            xalign .5 spacing 70
            fixed:
                xysize (520, 520)
                add Transform("gui/watch_face.png", xysize=(520, 520))
                add Transform(_clock_hand(130, 14, "#2a1c14"), rotate=(h % 12) * 30 + m * .5) align (.5, .5)
                add Transform(_clock_hand(200, 8, "#7a1c2a"), rotate=m * 6) align (.5, .5)
            vbox:
                yalign .5 spacing 20
                style_prefix "pz"
                text "%d:%02d" % (h, m) font gui.interface_text_font size 80 color "#e8c47a" xalign .5
                hbox:
                    spacing 14
                    textbutton "− giờ" xsize 170 action [SetScreenVariable("h", (h - 2) % 12 + 1), PUZZLE_TICK]
                    textbutton "+ giờ" xsize 170 action [SetScreenVariable("h", h % 12 + 1), PUZZLE_TICK]
                hbox:
                    spacing 14
                    textbutton "− phút" xsize 170 action SetScreenVariable("m", (m - 1) % 60)
                    textbutton "+ phút" xsize 170 action SetScreenVariable("m", (m + 1) % 60)
                hbox:
                    spacing 14
                    textbutton "− 10" xsize 170 action SetScreenVariable("m", (m - 10) % 60)
                    textbutton "+ 10" xsize 170 action SetScreenVariable("m", (m + 10) % 60)
                textbutton "Ấn núm vặn" xsize 354 action If((h, m) == answer, Return(True), [SetScreenVariable("wrong", wrong + 1), PUZZLE_FAIL])
                if wrong:
                    text "Không có gì xảy ra." style "pz_text" color "#c05a5a" xalign .5

## 7. Ghép lại trang giấy: bấm hai mảnh để đổi chỗ ############################
screen puzzle_swap(title, goal, img, start, hint):
    default order = list(start)
    default sel = None
    use puzzle_base(title, goal, hint):
        grid 4 3:
            xalign .5 spacing 6
            for i in range(12):
                button:
                    xysize (276, 156) padding (3, 3)
                    background Solid("#e8c47a" if sel == i else "#2a2430")
                    hover_background Solid("#a8874a")
                    action (SetScreenVariable("sel", i) if sel is None else [Function(_swap, order, sel, i), SetScreenVariable("sel", None), PUZZLE_TICK])
                    add Transform(img, crop=((order[i] % 4) * 480, (order[i] // 4) * 360, 480, 360), xysize=(270, 150), fit="fill")
        style_prefix "pz"
        textbutton "Đọc trang giấy" xalign .5 sensitive list(order) == list(range(12)) action Return(True)
