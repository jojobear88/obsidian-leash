## Màn hình riêng của game: cảnh báo, sổ cái, phòng tranh, kết thúc #########

screen content_warning():
    modal True
    add "gui/chapter.png"
    frame:
        align (.5, .5) xsize 1100 padding (70, 56)
        background Frame("gui/frame.png", 40, 40)
        vbox:
            xfill True
            spacing 26
            text "Cảnh báo nội dung" font gui.interface_text_font size 46 color "#c9a35a" xalign .5
            text "Trò chơi dành cho người từ 18 tuổi. Truyện có thao túng tâm lý, gaslight, giam giữ, thẩm vấn, bạo lực, máu và cái chết." font gui.text_font size 28 xalign .5 textalign .5
            text "Những hành vi của Caelen và nhà Vane được mô tả để nhận diện, không phải để noi theo." font gui.text_font size 28 color "#a89a86" xalign .5 textalign .5
            hbox:
                xalign .5 spacing 60
                textbutton "Tôi hiểu, tiếp tục" action Return()
                textbutton "Thoát" action Quit(confirm=False)

screen ledger_row(label, value, top, note, left="#7a1c2a"):
    vbox:
        spacing 8
        hbox:
            xsize 1240
            text label font gui.interface_text_font size 36 color "#c9a35a"
            text "[value]" font gui.interface_text_font size 36 color "#f3ecdc" xalign 1.0
        fixed:
            ysize 14
            add Solid("#221c22", xysize=(1240, 10))
            add Solid(left, xysize=(int(1240 * min(1.0, value / float(top))), 10))
        text note font gui.text_font size 24 color "#a89a86"

screen ledger():
    tag menu
    use game_menu("Sổ cái"):
        vbox:
            spacing 34
            text "[chapter_name]" font gui.text_font size 32 color "#f3ecdc"
            use ledger_row("Lệ thuộc", devotion, 22, ("Anh vẫn là chính mình." if devotion < 6 else "Anh bắt đầu nhìn đồng hồ trước khi nhìn mình." if devotion < LE_THUOC_CAO else "Anh không nhớ lần cuối tự quyết định là khi nào. Vài lựa chọn đã khép lại."))
            use ledger_row("Tha hóa", corruption, 20, ("Tay còn sạch." if corruption < 4 else "Mực đã thấm vào kẽ tay." if corruption < THA_HOA_CAO else "Anh đọc cuốn sổ đó trôi chảy như tiếng mẹ đẻ."), "#6a3aa0")
            use ledger_row("Chứng cứ", evidence, 28, ("Chưa đủ để ai tin." if evidence < CHUNG_CU_DU else "Đủ để lật đổ Hội Mực Đen."), "#c9a35a")
            if marcus_trust > 0 or ng:
                text ("Niềm tin của Marcus: [marcus_trust]" + ("      Dư âm: %d/4" % len(echoes) if ng else "")) font gui.interface_text_font size 28 color "#9fb0c4"

screen gallery():
    tag menu
    use game_menu("Phòng tranh"):
        vpgrid:
            cols 3 spacing 22 mousewheel True draggable True scrollbars "vertical"
            side_yfill True
            for name, title in CGS:
                if renpy.seen_image(name):
                    button:
                        xysize (400, 270) padding (8, 8)
                        background Frame("gui/button/slot_idle_background.png", 20, 20)
                        hover_background Frame("gui/button/slot_hover_background.png", 20, 20)
                        action Show("cg_view", img=name)
                        add Transform(name, xysize=(384, 216))
                        text title font gui.interface_text_font size 24 color "#d9cdb8" align (.5, 1.0)
                else:
                    frame:
                        xysize (400, 270)
                        background Frame("gui/button/slot_idle_background.png", 20, 20)
                        text "Chưa mở khóa" font gui.interface_text_font size 26 color "#5a5048" align (.5, .5)

screen cg_view(img):
    modal True
    zorder 210
    add img
    button:
        xysize (1920, 1080) background None
        action Hide("cg_view", transition=dissolve)
    key "game_menu" action Hide("cg_view", transition=dissolve)

screen ending_row(key, title, note, seen, hidden=False):
    frame:
        xysize (1230, 128) padding (36, 18)
        background Frame("gui/frame.png", 40, 40)
        vbox:
            yalign .5 spacing 6
            if seen:
                text "[key]   [title]" font gui.interface_text_font size 34 color ("#b99ae6" if hidden else "#c9a35a")
            else:
                text ("?   Kết ẩn" if hidden else "[key]   Chưa khám phá") font gui.interface_text_font size 34 color "#6a6058"
            if note:
                text note font gui.text_font size 23 color ("#cfc4b2" if seen else "#8a7f72")

screen endings():
    tag menu
    use game_menu("Kết thúc"):
        viewport:
            mousewheel True draggable True scrollbars "vertical"
            side_yfill True
            vbox:
                spacing 16
                text "Đã tìm thấy [len(persistent.endings)] / [len(ENDINGS) + len(HIDDEN_ENDINGS)] kết thúc" font gui.interface_text_font size 30 color "#a89a86"
                for key, title, note in ENDINGS:
                    use ending_row(key, title, note if key in persistent.endings else "", key in persistent.endings)
                null height 10
                if persistent.endings:
                    text "Kết ẩn" font gui.interface_text_font size 34 color "#b99ae6"
                    for key, title, note, riddle in HIDDEN_ENDINGS:
                        use ending_row(key, title, note if key in persistent.endings else riddle, key in persistent.endings, True)
                else:
                    text "Xem một kết thúc bất kỳ để nhận gợi ý về các kết ẩn." font gui.text_font size 25 color "#8a7f72"
