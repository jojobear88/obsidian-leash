## HỒI 4 — phần mở rộng #######################################################

## Tuần cuối cùng: ba buổi tối, chọn ở cạnh ai.
label m4_week:
    play music "audio/bgm_theme.wav" fadein 2.0
    scene bg_ren_quarters with slowfade
    show ren wounded tired at p_mid with dissolve
    "Bà Perla đưa bữa sáng, kèm một túi giấy vụn. “Ông chủ bảo đốt,” bà nói. “Lò của tôi hôm nay hỏng.”"
    "Mười hai mảnh. Mép cháy sém. Tôi trải chúng ra sàn."
    window hide
    $ ok = play_puzzle("puzzle_swap", title="Mười hai mảnh giấy cháy", goal="Bấm hai mảnh để đổi chỗ cho nhau, tới khi trang giấy liền lại.", img="images/puzzle_page.webp",
        start=[5, 0, 7, 2, 1, 9, 3, 11, 8, 4, 10, 6], hint="Bắt đầu từ bốn góc: mép giấy cháy sém nằm ở viền ngoài.")
    if ok:
        $ page_restored = True
        $ shift(evidence=1)
        "Một bản hợp đồng thuê người. “Hội Chữ Thập Tro. Đã trả một nửa. Nửa còn lại: từ chối thanh toán.” Bên lề là nét bút chì của ai đó: sơ đồ hàng rào, và một ngày tháng."
        "Bảy ngày nữa. Đúng một năm kể từ đêm mưa đó. Có người sắp tới đòi nợ, và ông chủ nhà này biết."
    else:
        "Tôi chỉ ghép được một góc: hình một cây thánh giá bằng tro, và chữ “từ chối thanh toán”. Phần còn lại vụn ra dưới tay tôi."
        "Có ai đó đang giận nhà Vane. Danh sách đó dài lắm."
    "Alden cho mở cửa phòng tôi. Không phải vì tha. Vì ông ta không còn coi tôi là thứ cần khóa."
    $ visits = set()
    $ week_left = 3
    jump m4_hub

label m4_hub:
    if week_left <= 0:
        call x_city
        jump m4_eve
    scene bg_vane_foyer with dissolve
    $ night_name = {3: "Tối thứ Hai", 2: "Tối thứ Tư", 1: "Tối thứ Sáu"}[week_left]
    menu:
        "[night_name]. Người ta cho tôi hai tiếng."
        "Về quán mì của ông Hob." if "hob" not in visits:
            call m4_hob
        "Lên đồi thăm bà." if "ba" not in visits:
            call m4_ba
        "Tìm Marcus ở nhà xe." if "marcus" not in visits:
            call m4_marcus
        "Ngồi chơi cờ với Caelen." if "caelen" not in visits:
            call m4_caelen
        "Đi theo chiếc lông đen, tới chỗ Vespera." (need="danh thiếp của Vespera") if vespera_card and "vespera" not in visits:
            call m4_vespera
    $ week_left -= 1
    jump m4_hub

label m4_hob:
    $ visits = visits | {"hob"}
    play music "audio/bgm_warm.wav" fadeout 1.0 fadein 1.0
    scene bg_diner_night with slowfade
    show ren work tired at p_left with dissolve
    show hob worry at p_right with dissolve
    hob worry "Cậu gầy quá. Ngồi xuống."
    "Ông không hỏi về vết bầm. Ông cho thêm một quả trứng. Ở quán ông Hob, đó là một bài diễn văn."
    ren normal "Ông Hob, nếu một người làm sai một việc rất lâu, từng chút một, thì từ lúc nào người đó thành người xấu?"
    hob calm "Từ lúc thôi hỏi câu đó."
    "Ông lau quầy. Ông lau đúng một chỗ đó suốt hai mươi hai năm, gỗ lõm xuống thành cái đĩa."
    hob calm "Hồi trẻ tôi chạy hàng lậu cho bến số hai. Hai năm. Đêm nọ tôi bỏ cái xe tải giữa cầu, đi bộ về, và nấu mì. Người ta tưởng phải có gì ghê gớm lắm xảy ra. Không có. Tôi chỉ đói."
    if evidence >= 10:
        hob calm "Nồi nước dùng đầy rồi đấy. Cậu bảo mang đi lúc nào thì tôi mang. Ba tòa báo, một cái Cục. Tôi thuộc đường."
        $ shift(evidence=1)
        ren tired "Nếu họ tìm ra ông thì sao?"
        hob calm "Thì họ phải gọi món trước đã. Quán có luật."
    else:
        hob worry "Cậu có gì muốn gửi chỗ tôi không?"
        ren tired "Cháu không có đủ."
        hob calm "Thì gửi cái không đủ. Còn hơn là không có gì."
        $ shift(evidence=1, devotion=-1)
    "Khi tôi ra cửa, ông nói với theo: “Lần sau tới thì rửa cái nồi.” Nghĩa là: lần sau phải tới."
    return

label m4_ba:
    $ visits = visits | {"ba"}
    play music "audio/bgm_warm.wav" fadeout 1.0 fadein 1.0
    scene bg_care_home with slowfade
    show ren work tired at p_left with dissolve
    show ba gentle at p_right with dissolve
    ba gentle "Con ngồi xa thế?"
    "Tôi ngồi xa vì áo có mùi khói. Tôi dịch lại gần. Bà cầm tay tôi, lật lên lật xuống, như xem vải."
    ba worry "Chai cũ mất rồi. Có chai mới. Chỗ này là cầm bút. Chỗ này là gì đây?"
    if blade == "cut" or corruption >= 8:
        "Chỗ đó là cán dao. Tôi không trả lời. Bà không buông tay ra."
        ba worry "Bà già rồi, Ren. Bà không cần biết con đã làm gì. Bà chỉ cần biết con có định về không."
        $ shift(corruption=-1)
    else:
        ren normal "Chỗ đó là do con nắm tay chặt quá."
        ba gentle "Vậy thì mở ra."
        $ shift(devotion=-1)
    "Trái tim mới của bà kêu tích tắc rất khẽ, nếu áp tai lại gần. Nó là loại tốt nhất. Bốn trăm hai mươi nghìn. Tôi từng nghĩ mình trả bằng bốn năm đời mình là rẻ."
    ba stern "Bà nói chuyện này, con đừng cãi. Nếu biết giá của nó là con, bà không ký."
    ren tired "Con biết. Vì vậy con mới không hỏi bà."
    ba stern "Ừ. Con giống hệt cái cậu mèo trắng đó. Quyết định hộ người ta, rồi gọi là thương."
    "Tôi mở miệng, và không tìm được chỗ nào sai trong câu đó."
    return

label m4_marcus:
    $ visits = visits | {"marcus"}
    scene bg_basement_dark with slowfade
    show marcus stern at p_right
    show ren wounded normal at p_left
    with dissolve
    "Nhà xe nằm dưới tầng hầm phía tây. Marcus đang đánh bóng một chiếc xe không ai lái."
    marcus stern "Cầm lấy. Giữ thấp."
    "Ông ném cho tôi một con dao gỗ. Rồi ông đánh ngã tôi, bảy lần, không lần nào mạnh hơn mức cần thiết."
    marcus alert "Cậu cứ lùi. Ai dạy cậu lùi?"
    ren tired "Cả đời."
    marcus "Người to hơn cậu quen với chuyện người ta lùi. Hắn đã tính sẵn chỗ đó. Bước vào chỗ hắn không tính."
    "Lần thứ tám, tôi bước tới. Con dao gỗ chạm vào vai ông, đúng khớp. Ông nhìn nó, như nhìn thấy một người quen."
    $ shift(marcus_trust=1)
    if marcus_trust >= 7:
        marcus alert "Tôi có một chiếc thuyền. Nhỏ. Tôi mua nó chín năm trước và chưa từng tháo dây neo. Nó chở được sáu người."
        ren normal "Sao ông nói với tôi?"
        marcus soft "Vì mua thuyền mà không có ai để chở thì chỉ là mua một cái hối tiếc."
    else:
        marcus stern "Đủ rồi. Mai cậu sẽ đau. Đau là tốt. Nghĩa là cậu nhớ."
    return

label m4_caelen:
    $ visits = visits | {"caelen"}
    play music "audio/bgm_velvet.wav" fadeout 1.0 fadein 1.0
    scene bg_private_suite with slowfade
    show caelen uniform haughty at p_right
    show ren wounded tired at p_left
    with dissolve
    "Cậu ta đã bày sẵn bàn cờ. Quân hậu bên tôi bị thiếu. Cậu ta bảo làm mất từ lâu rồi."
    caelen haughty "Anh chơi mà không có nó. Tôi cũng bỏ hậu của tôi ra. Vậy là công bằng."
    ren tired "Cậu biết dùng từ đó à?"
    caelen remorse "...Tôi đang tập."
    "Chúng tôi chơi trong im lặng. Đến nước thứ hai mươi, cậu ta đi một nước dở. Tôi biết cậu ta cố ý. Cậu ta không biết cách nào khác để tặng quà."
    if watch_open:
        menu:
            "Mẩu giấy của Elise nằm trong túi áo tôi, nhẹ như không."
            "Đưa cậu ta lá thư của mẹ.":
                $ alden_open = True
                $ shift(devotion=-1, evidence=1)
                play music "audio/bgm_theme.wav" fadeout 2.0 fadein 2.0
                "Tôi đặt mẩu giấy lên bàn cờ, vào ô của quân hậu."
                "Cậu ta đọc. Đọc lại. Rồi đọc lại lần thứ ba, và lần này môi mấp máy theo, như trẻ con mới học chữ."
                caelen remorse "“Mở cửa. Không phải đi khỏi con.”"
                caelen cry "Tôi thử hai trăm mười bốn lần. Tôi thử ngày sinh của tôi. Tôi thử giờ tàu. Tôi chưa từng thử giờ đó. Tôi không muốn nó là giờ đó."
                "Cậu ta không khóc theo kiểu tôi từng thấy, cái kiểu nhìn qua kẽ tay xem có tác dụng không. Cậu ta chỉ ngồi đó, và nó chảy xuống, và cậu ta quên cả lau."
                caelen cry "Tôi làm y hệt ông ấy. Mẹ dặn đừng học. Tôi đã học giỏi nhất lớp."
                ren tired "Ừ. Cậu đã làm thế."
                "Tôi không an ủi. Tôi ngồi lại tới khi nến tàn. Hai chuyện đó khác nhau, và hình như cậu ta bắt đầu thấy được chỗ khác nhau."
            "Giữ lại. Chưa phải lúc.":
                $ shift(corruption=1)
                "Tôi giữ nó trong túi, và thắng ván cờ. Tôi đang giấu một người lá thư của mẹ người ta, vì nó có thể hữu ích. Tôi biết tên của việc đó."
    else:
        caelen hurt "Anh có bao giờ nghĩ, nếu gặp nhau kiểu khác thì sao không? Tôi vào quán, gọi một tô mì, trả bốn đồng."
        ren tired "Thì tôi sẽ thối tiền cho cậu, và chẳng nhớ mặt cậu."
        caelen smile "Nghe hay thật."
        $ shift(devotion=1)
    return

label m4_vespera:
    $ visits = visits | {"vespera"}
    play music "audio/bgm_dread.wav" fadeout 1.0 fadein 1.0
    scene bg_dock_fog with slowfade
    show vespera curious at p_right
    show ren wounded numb at p_left
    with dissolve
    vespera curious "Anh tới. Tôi cá với đồng nghiệp là anh sẽ tới. Tôi thắng một ngón tay. Đừng hỏi của ai."
    vespera bored "Nói thẳng nhé. Nhà Vane là một cái máy cũ. Alden rỉ rồi, thằng bé thì nứt. Chúng tôi cần một bộ phận thay thế."
    ren numb "Tôi là bộ phận?"
    vespera mock "Anh là người đọc được sổ mà không ói. Anh không biết điều đó hiếm tới mức nào đâu."
    menu:
        "Sóng đánh vào cọc bến. Ở dưới nước có thứ gì phát sáng tím."
        "Kể cho bà ta nghe điểm yếu của từng người trong nhà.":
            $ shift(corruption=3)
            "Ba dòng cho một người. Alden. Marcus. Caelen. Tôi nói chưa hết điếu thuốc của bà ta."
            vespera curious "Còn anh? Ba dòng về anh?"
            ren numb "Tôi chưa viết."
            vespera mock "Tôi viết rồi."
        "Hỏi về đêm Elise biến mất.":
            $ shift(evidence=2)
            ren normal "Mười một năm trước. Bà ấy không lên tàu."
            vespera bored "Không. Alden tự lái xe. Chúng tôi chỉ được mời tới để chứng kiến ông ta nghiêm túc cỡ nào. Tôi thấy... thô."
            "Bà ta nói từ “thô” như người ta nói về một cái áo xấu. Tôi ghi lại từng chữ khi về tới phòng."
        "“Tôi tới để trả lại tấm danh thiếp.”":
            $ vespera_card = False
            $ shift(corruption=-2)
            vespera bored "Ồ. Buồn thật."
            "Bà ta thả tấm danh thiếp xuống nước. Nó cháy tím suốt một lúc rồi mới chìm."
    return

## Đêm trước cuộc đột kích: các lối ra ẩn
label m4_eve:
    play music "audio/bgm_theme.wav" fadeout 1.0 fadein 1.0
    call watch_try
    scene bg_ren_quarters with dissolve
    show ren wounded normal at p_mid with dissolve
    "Thứ Bảy. Mưa từ chiều. Tôi ngồi trên giường, và lần đầu tiên sau rất lâu, không ai gọi."
    if devotion >= LE_THUOC_CAO:
        "Tôi nên thấy nhẹ nhõm. Thay vào đó tôi ngồi nghe ngóng cái chuông."
    elif corruption >= THA_HOA_CAO:
        "Tôi tính nhẩm: nếu Alden biến mất đêm nay thì ai ký séc sáng thứ Hai? Tôi tính ba lần. Lần nào cũng ra tên tôi."
    elif evidence >= CHUNG_CU_DU:
        "Tôi kiểm lại trong đầu: thùng muối của ông Hob, lớp lót áo, ván sàn thứ ba. Đủ rồi. Chỉ còn thiếu một buổi sáng."
    else:
        "Tôi không biết mình đang chờ cái gì. Tôi chỉ biết là nó đang tới."
    if page_restored:
        "Tôi biết ngày. Tôi biết cả giờ. Hàng rào sẽ tắt trong mười một giây."
    menu:
        "Còn ba tiếng nữa là tới ba giờ mười hai."
        "Chờ.":
            "Tôi tắt đèn, để nguyên giày."
            return
        "Tới nhà xe. Chiếc thuyền của Marcus chở được sáu người." (secret=True) if marcus_trust >= 10 and devotion < 8 and page_restored:
            jump ending_f
        "Đánh thức cả nhà. Lần này tôi đi trước một bước." (secret=True) if len(echoes) == 4 and watch_open:
            jump ending_i
    return

## Giữa đám cháy: cánh cửa phòng họp
label m4_alden:
    play music "audio/bgm_dread.wav" fadeout 1.0 fadein .5
    scene bg_vane_hall_fire with slowfade
    show ren wounded tired at p_left with dissolve
    "Muốn về thư phòng phải đi ngang phòng họp. Cửa kẹt, xà nhà đổ chắn ngang. Từ bên trong có tiếng gõ. Ba tiếng, đều, không vội."
    show alden cold at p_right with dissolve
    alden cold "Kade. Ta nhận ra tiếng chân cậu. Marcus dạy tốt đấy. Mở cửa."
    ren numb "Ông trả tiền cho chúng rạch cổ tay con trai ông."
    alden calc "Ta đầu tư vào một phép thử. Kết quả là cậu. Lãi, nhìn chung là vậy. Mở cửa, rồi ta xóa nợ. Toàn bộ."
    if watch_open:
        ren fierce "Còn Elise? Bà ấy là lãi hay lỗ?"
        "Lần đầu tiên, có một khoảng trống mà không phải ông ta cố ý để lại."
        alden contempt "...Bà ấy là một sai số."
    "Tôi khỏe. Tôi vác xà gỗ cả đời. Một mình tôi nâng được nó, nếu tôi muốn."
    menu:
        "Khói luồn ra dưới khe cửa."
        "Nâng xà lên. Ông ta phải sống để trả lời.":
            $ shift(evidence=2, corruption=-1)
            $ alden_alive = True
            "Vai tôi kêu rắc. Cái xà nhích lên một gang. Đủ cho cánh cửa mở, không đủ cho một lời cảm ơn."
            show alden pressure at p_right
            alden pressure "Sai lầm, Kade. Lòng tốt là khoản không thu hồi được."
            "Tôi đấm ông ta một cái. Chỉ một. Rồi trói tay ông ta vào lan can bằng chính sợi dây đồng hồ. Vàng thật. Chắc lắm."
        "Đi tiếp. Tôi không đốt căn phòng này.":
            "Tôi bước đi. Tiếng gõ vẫn đều sau lưng tôi, ba tiếng một. Nó không nhanh lên. Tới tận cuối ông ta vẫn không chịu nhanh lên."
            "Tôi không giết ông ta. Tôi sẽ còn nhắc lại câu đó với mình nhiều lần."
        "Mặc cả qua cánh cửa: lấy số hiệu các tài khoản, rồi đi." (need="Tha hóa 6") if corruption >= 6:
            $ shift(corruption=3, evidence=1)
            ren numb "Số tài khoản trước. Đọc chậm thôi. Đừng thở ở giữa câu."
            "Ông ta đọc. Tôi thuộc. Rồi tôi chúc ông ta ngủ ngon."
            alden contempt "...Ra là cậu. Ta cứ tưởng sẽ là con trai ta."
            "Trong giọng ông ta có gì đó gần giống tự hào. Tôi mang theo nó đi, như mang một mùi khói."
    return

default alden_alive = False

## Trước lần lựa chọn cuối: lời nói thật, khác nhau theo chỉ số
label m4_last_talk:
    if devotion >= LE_THUOC_CAO:
        "Tôi thấy mình đứng cách ghế cậu ta đúng hai bước, tay sau lưng. Không ai bảo tôi đứng thế. Nhà đã cháy, và tôi vẫn đang làm việc."
        caelen hurt "Ren. Ngồi xuống đi."
        "Tôi chờ một giây xem đó có phải là bài kiểm tra không."
        caelen remorse "...Không phải kiểm tra đâu. Tôi đã làm gì anh vậy?"
        "Tôi không biết trả lời thế nào. Tôi suýt nói: “Thưa cậu, cậu tốt với tôi lắm.” Câu đó đã nằm sẵn trên lưỡi."
    elif corruption >= THA_HOA_CAO:
        "Cậu ta nhìn tay tôi. Rồi nhìn mắt tôi. Cậu ta đang làm đúng cái việc cậu ta đã dạy tôi: tìm xem tôi muốn gì."
        caelen hurt "Tôi không đọc được anh nữa."
        ren numb "Cậu dạy tốt mà."
        caelen remorse "Tôi từng nghĩ đó là điều tôi muốn. Có một người giống mình."
        "Cậu ta lùi ghế ra sau. Chỉ một chút. Tôi để ý khoảng cách đó, và ghi nhớ nó."
    elif evidence >= CHUNG_CU_DU:
        caelen hurt "Anh có đủ rồi, phải không? Giấy tờ. Tôi biết từ mùa đông. Bà Perla nướng bánh dở lắm, không ai ăn nhiều bánh đến thế."
        ren normal "Sao cậu không ngăn tôi?"
        caelen remorse "Mỗi sáng tôi tự hỏi câu đó. Rồi tôi uống trà."
        "Cậu ta đã biết. Cậu ta đã để yên. Tôi không biết nên xếp chuyện đó vào cột nào."
    else:
        caelen haughty "Buồn cười thật. Một năm trời, và tôi vẫn không biết anh nghĩ gì về tôi."
        ren tired "Tôi cũng vậy."
        "Đó là câu trả lời trung thực nhất tôi có."
    if alden_open:
        "Mẩu giấy của Elise nằm trong túi áo ngực cậu ta. Tôi thấy góc giấy thò ra. Cậu ta cứ chạm vào nó, như người ta chạm vào vết thương xem còn đau không."
    return
