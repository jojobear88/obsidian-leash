## Nhân vật, hình ảnh, biến và hàm dùng chung ################################

define ren = Character("Ren", image="ren", who_color="#d9b98a")
define caelen = Character("Caelen", image="caelen", who_color="#f3ecdc")
define alden = Character("Alden Vane", image="alden", who_color="#c8ccd8")
define marcus = Character("Marcus", image="marcus", who_color="#9fb0c4")
define vespera = Character("Vespera Nyx", image="vespera", who_color="#b99ae6")
define varek = Character("Varek Korv", image="varek", who_color="#e0a060")
define sera = Character("Sera Bell", image="sera", who_color="#ff9d5c")
define hob = Character("Ông Hob", image="hob", who_color="#c9b08a")
define ba = Character("Bà nội", image="ba", who_color="#e8c9b0")
define doctor = Character("Bác sĩ", who_color="#a8d0d8")
define tomas = Character("Tomas", image="tomas", who_color="#a9a4b8")
define mob = Character("Lính đánh thuê", who_color="#b06a5a")
define khach = Character("Khách VIP", who_color="#d0b0c0")
define phone = Character("Điện thoại", who_color="#8fb4d8")
define letter = Character(None, what_italic=True, what_color="#e6d3a4")

## Chỉ số ngầm
default devotion = 0      # Lệ thuộc
default corruption = 0    # Tha hóa
default evidence = 0      # Chứng cứ
default marcus_trust = 0
default tomas_helped = False
default saw_ledger = False
default caelen_safe = True
default chapter_name = "Khúc dạo"

default persistent.endings = set()
default persistent.warned = False

init python:
    def _define_sprites():
        looks = {
            "ren": (["work", "assistant", "wounded", "suit"], ["normal", "tired", "panic", "numb", "fierce", "smile", "cry"], {"awkward": "tired"}),
            "caelen": (["uniform", "hurt"], ["gentle", "haughty", "hurt", "jealous", "tyrant", "cry", "smile", "remorse"], {"scheming": "haughty"}),
        }
        for who, (outfits, faces, alias) in looks.items():
            for o in outfits:
                ## Bộ "hurt" của Caelen gọi là "torn" để không trùng tên biểu cảm.
                tag = "torn" if (who, o) == ("caelen", "hurt") else o
                for f in faces:
                    renpy.image((who, tag, f), "images/chara/%s_%s_%s.webp" % (who, o, f))
                for f, real in alias.items():
                    renpy.image((who, tag, f), "images/chara/%s_%s_%s.webp" % (who, o, real))
        for who, faces, alias in (
            ("alden", ["cold", "pressure", "contempt", "calc"], {}),
            ("marcus", ["stern", "alert", "wounded", "soft"], {}),
            ("vespera", ["bored", "curious"], {"mock": "curious"}),
            ("varek", ["fierce", "grin", "snarl"], {}),
            ("sera", ["sly", "tense", "manic"], {}),
            ("ba", ["gentle", "worry", "stern"], {}),
            ("hob", ["calm", "worry"], {}),
            ("niko", ["happy", "lost"], {}),
            ("tomas", ["normal", "smile", "bitter", "wounded"], {}),
            ("reporter", ["sharp", "doubt"], {}),
            ("elise", ["gentle"], {})):
            for f in faces:
                renpy.image((who, f), "images/chara/%s_%s.webp" % (who, f))
            for f, real in alias.items():
                renpy.image((who, f), "images/chara/%s_%s.webp" % (who, real))
        for m in ("raider", "blacksun", "medic", "crowd"):
            renpy.image(("mob", m), "images/chara/mob_%s.webp" % m)

        side = {
            "ren": "normal tired awkward panic numb fierce smile cry",
            "caelen": "gentle haughty hurt jealous scheming tyrant cry smile remorse",
            "alden": "cold pressure contempt calc", "marcus": "stern alert wounded soft",
            "vespera": "bored curious mock", "varek": "fierce grin snarl", "sera": "sly tense manic",
            "ba": "gentle worry stern", "hob": "calm worry", "niko": "happy lost",
            "tomas": "normal smile bitter wounded", "reporter": "sharp doubt"}
        for who, faces in side.items():
            for f in faces.split():
                renpy.image(("side", who, f), Portrait("images/side/%s_%s.webp" % (who, f)))

    def Portrait(fn):
        return Fixed(
            Transform("gui/portrait_bg.png"),
            Transform(fn, fit="contain", xysize=(226, 226), xalign=.5, yalign=1.0, yoffset=-5),
            Transform("gui/portrait_frame.png"),
            xysize=(236, 262))

    _define_sprites()

    def shift(**kw):
        """Đổi chỉ số và báo nhẹ cho người chơi."""
        names = {"devotion": "Lệ thuộc", "corruption": "Tha hóa", "evidence": "Chứng cứ", "marcus_trust": "Niềm tin của Marcus"}
        out = []
        for k, v in kw.items():
            setattr(store, k, max(0, getattr(store, k) + v))
            out.append("%s %+d" % (names[k], v))
        renpy.notify("  ·  ".join(out))

    def reach_ending(key):
        persistent.endings = set(persistent.endings) | {key}
        renpy.save_persistent()

    ENDINGS = [
        ("A", "Trang sổ dưới bình minh", "Giữ nguyên tắc, lật đổ Hội Mực Đen."),
        ("B", "Kẻ cầm sợi xích", "Dùng chính luật chơi của nhà Vane để thống lãnh nó."),
        ("C", "Món nợ không người đòi", "Caelen bị bắt đi, còn anh không có gì trong tay."),
        ("D", "Chiếc đồng hồ dừng lại", "Bỏ mạng tại dinh thự."),
    ]

    ## Kết ẩn: (khóa, tên, mô tả, câu đố gợi ý)
    HIDDEN_ENDINGS = [
        ("E", "Lối có đèn đường", "Có những người chỉ thoát được vì đã từng không thoát.", "Đêm mưa đầu tiên luôn có hai lối về. Lần đầu, anh chỉ thấy một."),
        ("F", "Sáu chỗ trên thuyền", "Marcus cắt sợi dây neo chín năm chưa tháo.", "Người quản gia kín tiếng có một thứ chưa từng dùng. Hãy để ông tin anh, và biết trước ngày lửa tới."),
        ("G", "Mặt trời khoét rỗng", "Anh trở thành người chọn con hẻm.", "Cả chiếc ghế cũng quá nhỏ đối với một bàn tay đã đen hẳn. Giữ lấy tấm thiệp không ghi số."),
        ("H", "Lồng mở", "Lần đầu tiên, Caelen tự mình bước ra.", "Ba giờ mười hai phút. Trả lại cho cậu ta thứ cậu ta tưởng là trống rỗng, và giữ cho tay mình sạch."),
        ("I", "Trang số không", "Lần này anh không đợi cửa bị phá.", "Chỉ người đã từng đi hết con đường mới nhớ được nó. Bốn dư âm, một chiếc đồng hồ, một đêm thứ Bảy."),
    ]

    CGS = [
        ("cg_rain_bandage", "Băng gạc trong mưa"), ("cg_hospital_contract", "Chữ ký ở bệnh viện"),
        ("cg_watch_chain", "Sợi dây đồng hồ"), ("cg_severed_ties", "Danh bạ bị gạch"),
        ("cg_ledger_discovery", "Sổ sách mực đen"), ("cg_traitor_blade", "Con dao trên bàn"),
        ("cg_locked_study", "Thư phòng khóa trái"), ("cg_tribunal_vane", "Phiên tòa nhà Vane"),
        ("cg_raid_breach", "Hội Chữ Thập Tro"), ("cg_first_kill", "Nhát dao đầu tiên"),
        ("cg_end_a_collapse", "Mực Đen sụp đổ"), ("cg_end_b_inversion", "Đảo chiều"),
        ("cg_bad_end_loss", "Mất mát"),
    ]

## Vị trí và chuyển cảnh
transform p_left:
    xcenter 0.27 yanchor 1.0 ypos 1.13
transform p_right:
    xcenter 0.73 yanchor 1.0 ypos 1.13
transform p_mid:
    xcenter 0.5 yanchor 1.0 ypos 1.13
transform p_far:
    xcenter 0.9 yanchor 1.0 ypos 1.13
## Người chỉ còn trong ký ức: bạc màu, hơi trong suốt
transform memory:
    matrixcolor SaturationMatrix(.45) * TintMatrix("#f2dfbd") alpha .88
transform cg_drift:
    subpixel True zoom 1.06 xalign 0.5 yalign 0.5
    ease 14 zoom 1.0
transform jolt:
    xoffset 0
    linear .05 xoffset -18
    linear .05 xoffset 16
    linear .05 xoffset -8
    linear .05 xoffset 0

define slowfade = Fade(.7, .3, .9)
define flashred = Fade(.08, .05, .5, color="#5a0a12")
define inkwipe = ImageDissolve(Transform("gui/chapter.png"), 1.2, 60)

## Thẻ chương
screen chapter_card(num, title, quote):
    add "gui/chapter.png"
    vbox:
        align (.5, .48) spacing 22
        text num font gui.interface_text_font size 38 color "#c9a35a" xalign .5 kerning 8 at card_in(0.0)
        text title font gui.text_font size 74 color "#f3ecdc" xalign .5 textalign .5 at card_in(.4)
        add Solid("#c9a35a", xysize=(220, 2)) xalign .5 at card_in(.8)
        text quote font gui.text_font size 28 color "#a89a86" xalign .5 textalign .5 at card_in(1.0)

transform card_in(d):
    alpha 0.0 yoffset 16
    pause d
    ease .8 alpha 1.0 yoffset 0

label chapter(num, title, quote):
    window hide
    scene black with fade
    $ chapter_name = num + " — " + title
    play sound "audio/sfx_chain.wav"
    show screen chapter_card(num, title, quote)
    with dissolve
    pause 4.0
    hide screen chapter_card
    with dissolve
    return
