## HỒI 4 — Cuộc đột kích & Ngã rẽ sinh tử ####################################

label act4:
    call chapter("HỒI BỐN", "Giữ lại “tôi”, hay nuốt chửng ngai vàng", "“Tôi từng nghĩ mình cứu cậu ta trong con hẻm đó.”") from _call_chapter_3

    call m4_week

    ## 4.1 Đêm máu ở nhà Vane
    play music "audio/bgm_velvet.wav" fadein 1.0
    play ambient "audio/amb_rain.wav" fadein 1.0
    scene bg_ren_quarters with slowfade
    show ren wounded tired at p_mid with dissolve
    "Lại là một đêm mưa. Đúng một năm. Tôi biết vì chiếc đồng hồ có ghi cả ngày."
    "Hàng rào ngoài kia nhấp nháy ba lần. Rồi tắt hẳn."
    stop music
    play sound "audio/sfx_boom.wav"
    show ren wounded panic at jolt
    pause .6
    play music "audio/bgm_raid.wav"
    scene cg_raid_breach at cg_drift with flashred
    sera manic "Mười một giây! Hàng rào triệu đô, mười một giây! Ai đó khen tôi đi!"
    varek snarl "Hội Chữ Thập Tro gửi lời chào nhà Vane! Kho lưu trữ ở tầng dưới. Ai mặc đồ đẹp thì cứ nện!"
    "Tôi nhận ra cây gậy ống sắt đó. Tôi từng nghe tiếng nó đập vào tường gạch, một năm trước, trong con hẻm."

    stop ambient fadeout 1.0
    play ambient "audio/amb_fire.wav" fadein 1.0
    scene bg_vane_hall_fire with slowfade
    show marcus wounded at p_right
    show ren wounded panic at p_left
    with dissolve
    marcus wounded "Cánh đông mất rồi. Ông chủ ở phòng họp, không ai lên được. Cậu chủ còn ở thư phòng."
    ren panic "Ông chảy nhiều máu quá."
    if page_restored:
        marcus wounded "Người trong bếp ra hết rồi. Nhờ cậu nói trước ngày giờ. Bà Perla còn kịp mang theo bộ dao."
    if blade == "spare":
        marcus "Tôi phục vụ nhà này gần hai mươi năm. Tôi mới cứu được đúng một người. Đi đi, kiếm cho tôi người thứ hai."
    else:
        marcus "Tôi phục vụ nhà này gần hai mươi năm. Tôi chưa từng cứu ai trong đó cả. Đi đi."
    if marcus_trust >= 1:
        "Ông ấy tháo con dao găm bên hông, đặt vào tay tôi, rồi khép ngón tay tôi lại quanh cán."
        marcus wounded "Giữ thấp. Bước tới, đừng bước lùi."
    else:
        "Tôi nhặt con dao găm rơi giữa lớp kính vỡ. Không ai dạy tôi cầm nó thế nào."

    call x_cellar
    scene bg_vane_hall_fire with dissolve
    show ren wounded panic at p_left

    ## 4.2 Nhát dao đầu tiên
    show caelen torn hurt at p_right
    hide marcus
    with dissolve
    caelen hurt "Ren? Tôi gọi ba lần. Anh không tới. Tôi tưởng anh đi rồi."
    show mob raider at p_far with dissolve
    mob "Thằng nhóc đây rồi! Sếp cần nó còn thở, thằng kia thì khỏi!"
    play sound "audio/sfx_heart.wav"
    "Hành lang hẹp. Lửa sau lưng. Hắn giơ búa lên. Tôi không nghĩ gì cả."
    play sound "audio/sfx_blade.wav"
    scene cg_first_kill at cg_drift with flashred
    "Nó nhanh hơn tôi tưởng. Và nặng hơn."
    "Mặt nạ của hắn rơi ra. Hắn trạc tuổi tôi. Hắn cũng có vẻ ngạc nhiên."
    ren panic "Tôi không... Tôi không định..."
    menu:
        "Tôi vừa giết một người."
        "Quỳ xuống, vuốt mắt cho hắn.":
            "Tôi không biết tên hắn. Tôi sẽ mang theo khuôn mặt đó. Đó là việc ít nhất tôi làm được."
            ren tired "...Xin lỗi."
        "Lau dao vào áo hắn. Đi tiếp.":
            $ shift(corruption=1)
            ren numb "Đi. Còn ba tên ở cầu thang."
            "Caelen nhìn tôi. Lần đầu tiên, cậu ta lùi lại một bước."

    ## Sự thật về mồi nhử
    play music "audio/bgm_dread.wav" fadeout 1.0 fadein .5
    scene bg_vane_foyer with slowfade
    show varek grin at p_right
    show ren wounded fierce at p_left
    with dissolve
    varek grin "Khoan. Tao biết mày. Thằng đầu bếp trong hẻm! Ha! Lão Vane trả tiền cho tụi tao đêm đó đấy, mày biết không?"
    ren panic "...Gì cơ?"
    varek "“Rạch thằng con ta một nhát, để nó nằm đó, xem ai tới nhặt.” Kiểm tra lòng trung thành, lão bảo vậy. Hóa ra nhặt được mày. Rồi lão quỵt nửa tiền còn lại."
    show caelen torn hurt at p_mid with dissolve
    caelen remorse "Tôi không biết là cha sắp đặt. Lúc đó tôi không biết. Tới khi anh ký hợp đồng thì... tôi biết rồi."
    ren numb "Cậu biết. Và vẫn để tôi ký."
    caelen remorse "Nếu tôi nói ra, anh sẽ đi mất."
    "Một năm. Bà tôi, món nợ, chiếc đồng hồ. Tất cả bắt đầu từ một bài kiểm tra mà tôi thậm chí không phải thí sinh. Tôi là câu hỏi."
    varek snarl "Cảm động ghê. Xong chưa? Thằng nhóc theo tao."

    play music "audio/bgm_raid.wav" fadein .3
    menu:
        "Varek bước tới. Tôi đứng giữa hắn và Caelen."
        "Đánh. Giữ thấp, bước tới." (need="Niềm tin của Marcus 5") if marcus_trust >= 5:
            $ caelen_safe = True
            jump fight_win
        "Kéo sập chùm đèn xuống đầu hắn.":
            $ caelen_safe = True
            jump fight_chandelier
        "Lấy thân mình chắn cho Caelen.":
            jump fight_shield
        "Tránh sang một bên." (need="Lệ thuộc dưới 14") if devotion < LE_THUOC_CAO:
            $ caelen_safe = False
            jump fight_yield

label fight_win:
    play sound "audio/sfx_blade.wav"
    show varek snarl at jolt
    with flashred
    "Hắn to hơn, mạnh hơn, và đã quen thắng. Hắn không quen với người bước tới. Lưỡi dao của Marcus găm vào khớp vai, đúng chỗ giáp hở."
    varek snarl "Rút! Lấy sổ sách rồi rút!"
    hide varek with dissolve
    jump last_leash

label fight_chandelier:
    play sound "audio/sfx_chain.wav"
    "Tôi chém vào sợi dây neo trên tường. Hai trăm cân pha lê và đồng thau. Tôi biết con số đó vì chính tôi từng phải lau nó."
    play sound "audio/sfx_boom.wav"
    show varek snarl at jolt
    with flashred
    varek snarl "Chân tao! Sera! Kéo tao ra!"
    hide varek
    show sera tense at p_right
    with dissolve
    sera tense "Hết giờ rồi, ống thuốc cạn cả rồi! Rút, rút mau!"
    hide sera with dissolve
    "Một mảnh pha lê cắm vào sườn tôi. Tôi vẫn đứng được. Tôi quen đứng rồi."
    jump last_leash

label fight_shield:
    play sound "audio/sfx_boom.wav"
    scene bg_vane_foyer with flashred
    "Cú đầu tiên gãy xương sườn. Tôi không tránh."
    if devotion >= LE_THUOC_CAO or marcus_trust < 5:
        jump ending_d
    play sound "audio/sfx_blade.wav"
    show marcus wounded at p_right with dissolve
    marcus wounded "Tôi đã bảo là đừng bước lùi."
    "Marcus lao qua khói, một mình, với cái đầu quấn băng và hai mươi năm hối tiếc. Varek ngã. Phần còn lại bỏ chạy."
    hide marcus with dissolve
    jump last_leash

label fight_yield:
    show caelen torn hurt at p_mid
    caelen hurt "Ren?"
    "Tôi bước sang một bên. Chỉ một bước. Một năm nợ nần, và nó chỉ dài đúng một bước chân."
    varek grin "Khôn đấy, đầu bếp."
    hide varek
    hide caelen
    with dissolve
    play sound "audio/sfx_door.wav"
    "Cậu ta không hét. Cậu ta chỉ nhìn tôi cho tới khi cánh cửa khép lại."
    if corruption >= THA_HOA_CAO:
        jump ending_b
    jump ending_c

## Lần cuối trao dây xích
label last_leash:
    call m4_alden
    stop ambient fadeout 2.0
    play music "audio/bgm_theme.wav" fadeout 1.5 fadein 1.5
    scene bg_vane_study with slowfade
    if alden_alive:
        "Gần sáng. Lửa đã tắt. Alden Vane bị xích vào lan can cầu thang, thẳng lưng, im lặng, như một món đồ chờ kiểm kê."
    else:
        "Gần sáng. Lửa đã tắt. Alden Vane được tìm thấy trong phòng họp, vẫn ngồi thẳng lưng, bên cuốn sổ đang ghi dở."
    show caelen torn hurt at p_right
    show ren wounded numb at p_left
    with dissolve
    caelen hurt "Black Sun sẽ tới trước trưa. Họ sẽ chọn người ngồi vào cái ghế đó. Tôi không làm được một mình."
    call m4_last_talk
    play sound "audio/sfx_chain.wav"
    "Cậu ta đặt lên bàn hai thứ. Tờ hợp đồng của tôi, bản gốc. Và chùm chìa khóa của Hội Mực Đen, xâu trên một sợi dây vàng giống hệt dây đồng hồ của tôi."
    if devotion >= 8:
        caelen hurt "Tôi không khóa cửa nữa. Anh thấy không? Tôi học được rồi. Nên... anh ở lại chứ?"
        "Đó là lần đầu tiên cậu ta hỏi một câu mà không biết trước đáp án."
    else:
        caelen haughty "Lấy cái nào cũng được. Tôi chỉ muốn biết anh định giá tôi bao nhiêu."
        "Cằm cậu ta hất lên, đúng kiểu nhà Vane. Nhưng tay thì giấu sau lưng."

    if corruption >= THA_HOA_CAO:
        "Tôi nhìn chùm chìa khóa. Tôi đã biết cuốn sổ đó vận hành thế nào."
    menu:
        "Bình minh sắp lên trên Valkenhar."
        "Mang chứng cứ ra ánh sáng." (need="Chứng cứ 18, Tha hóa dưới 15") if evidence >= CHUNG_CU_DU and corruption < THA_HOA_TOT:
            jump ending_a
        "Cầm lấy chùm chìa khóa." (need="Tha hóa 10") if corruption >= THA_HOA_CAO:
            jump ending_b
        "Ở lại cạnh cậu ấy. Tôi không biết sống kiểu nào khác." (need="Lệ thuộc 14") if devotion >= LE_THUOC_CAO:
            jump stay_bound
        "Hỏi cậu ấy về trang giấy của Elise." (secret=True) if alden_open and evidence >= CHUNG_CU_DU and corruption <= 6:
            jump ending_h
        "Đặt tấm danh thiếp đen lên bàn." (secret=True) if vespera_card and corruption >= THA_HOA_TOT:
            jump ending_g
        "Xé hợp đồng, rồi bước ra cổng.":
            jump walk_away

## Ở lại vì không còn biết cách rời đi: Black Sun tới, kết C theo lối khác.
label stay_bound:
    play music "audio/bgm_velvet.wav" fadeout 1.0 fadein 1.0
    ren numb "Vâng, thưa cậu."
    caelen remorse "Tôi chưa ra lệnh gì cả."
    "Tôi đứng chờ. Cậu ta nhìn tôi, và tôi thấy cậu ta hiểu ra thứ mình đã làm xong. Nó đứng ngay trước mặt cậu ta, rất ngoan, tay sau lưng."
    caelen cry "Đi đi, Ren. Tôi xin anh. Cửa mở mà."
    "Cửa mở thật. Tôi nhìn nó như nhìn một bức tranh."
    play sound "audio/sfx_door.wav"
    "Tới trưa, những chiếc xe đen in mặt trời khoét rỗng đậu kín sân. Cậu ta nhốt tôi vào ngăn tủ sau thư viện, tự tay chốt lại, rồi ra gặp họ một mình. Đó là lần cuối cùng cậu ta khóa cửa. Lần đó là để cứu tôi."
    "Tôi ngồi trong bóng tối, nhìn đồng hồ, đợi cậu ta gọi."
    $ caelen_safe = False
    jump ending_c

label walk_away:
    play sound "audio/sfx_page.wav"
    scene bg_vane_courtyard_raid with slowfade
    "Tôi xé tờ hợp đồng và đi. Tôi không có chứng cứ đủ dùng, và không muốn thứ còn lại trên bàn. Tôi chỉ muốn về nhà."
    "Ra tới cổng, tôi thấy những chiếc xe đen in hình mặt trời khoét rỗng chạy ngược lên đồi. Tôi không quay lại kịp."
    $ caelen_safe = False
    jump ending_c
