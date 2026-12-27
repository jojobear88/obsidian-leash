## HỒI 1 — Món nợ sinh tử & Lồng nhung hợp pháp ##############################

label act1:
    call chapter("HỒI MỘT", "Món nợ sinh tử", "“Thiện ý nhỏ vẫn có giá trị.\nVấn đề là ai định giá.”") from _call_chapter

    ## 1.1 Đêm mưa sau ca làm
    play music "audio/bgm_warm.wav" fadein 2.0
    play ambient "audio/amb_rain.wav" fadein 2.0
    scene bg_diner_night with slowfade
    "Valkenhar có hai loại mưa. Loại rơi trên đồi, nơi người ta nhìn nó qua cửa kính. Và loại rơi dưới cảng, nơi nó chui vào giày."
    "Tôi là Renzo Kade. Hai mươi lăm tuổi. Bốc vác buổi sáng, sửa mái nhà buổi chiều, phụ bếp buổi đêm. Nghề nghiệp ổn định duy nhất của tôi là thiếu tiền."
    show ren work tired at p_left with dissolve
    show hob calm at p_right with dissolve
    hob calm "Về đi, Ren. Cậu rửa cái nồi đó ba lần rồi."
    ren tired "Tại nó bẩn ba lần."
    hob worry "Bà cậu khỏe không?"
    ren normal "Bà bảo khỏe. Nghĩa là không khỏe lắm."
    "Ông Hob dúi cho tôi hộp cơm thừa. Ông luôn gọi nó là cơm thừa, dù lần nào nó cũng còn nóng."
    hide ren
    hide hob
    with dissolve

    call m1_other_way
    scene bg_alley_rain with slowfade
    "Tôi đi lối hẻm sau cho đỡ ướt. Đó là lý do duy nhất. Sau này tôi đã tự hỏi rất nhiều lần, và đó vẫn là lý do duy nhất."
    play sound "audio/sfx_boom.wav" volume .4
    "Tiếng kim loại va vào tường gạch. Tiếng chân chạy. Rồi im."
    show caelen torn hurt at p_right with dissolve
    "Một cậu mèo trắng ngồi tựa thùng rác. Áo ghi lê may đo, cổ tay rớm máu. Đồng phục của Học viện Aurelia, nơi học phí một kỳ bằng cả căn nhà tôi ở."
    show ren work panic at p_left with dissolve
    ren panic "Này. Này, cậu nghe tôi nói không?"
    caelen hurt "...Đừng gọi ai cả."
    ren "Cậu đang chảy máu."
    caelen hurt "Tôi biết. Tôi đang ở ngay đây mà."

    menu:
        "Vết cắt thẳng và gọn. Không phải tai nạn."
        "Đưa cậu ta vào bếp quán trước, hỏi sau.":
            $ shift(devotion=1)
            ren normal "Vào trong đã. Muốn cãi thì cãi lúc khô ráo."
        "Vẫn gọi cấp cứu. Người bị thương thì cần bác sĩ.":
            ren normal "Tôi gọi cấp cứu."
            caelen jealous "Kẻ làm việc này đọc được tổng đài cấp cứu nhanh hơn xe cứu thương."
            "Cậu ta nói câu đó bình thản như đọc giờ tàu. Tôi cất điện thoại đi, và ghét mình vì đã tin."

    scene cg_rain_bandage at cg_drift with slowfade
    "Tôi băng cho cậu ta dưới mái hiên, bằng cuộn gạc mua cho bà. Tay tôi hợp với việc vác bao tải hơn là việc này."
    caelen hurt "Anh băng ngược rồi."
    ren awkward "Nó vẫn cầm máu mà."
    caelen gentle "...Ừ. Vẫn cầm."
    "Cậu ta nhìn tôi rất lâu. Không phải kiểu biết ơn. Kiểu người ta nhìn một món đồ lạ ở chợ trời và thắc mắc nó dùng để làm gì."
    caelen "Anh muốn bao nhiêu?"
    ren normal "Cái gì?"
    caelen "Tiền. Cho việc này."
    ren "Hộp cơm này tôi ăn một nửa, cậu ăn một nửa. Coi như xong."
    "Đèn pha quét qua đầu hẻm. Một chiếc xe đen, không biển số. Người bước xuống là một con sói xám trong bộ lễ phục, che ô cho cậu ta mà không nói lời nào."
    caelen gentle "Tôi là Caelen. Anh tên gì?"
    ren "Ren."
    caelen scheming "Ren. Tôi sẽ nhớ."
    "Tôi tưởng đó là một lời cảm ơn."

    ## 1.2 Cuộc gọi cấp cứu
    stop ambient fadeout 2.0
    call m1_harbor
    scene bg_ren_room with slowfade
    "Đêm thứ mười một."
    play sound "audio/sfx_phone.wav"
    show ren work tired at p_mid with dissolve
    phone "Anh Renzo Kade? Đây là Bệnh viện Trung tâm Valkenhar. Bà của anh vừa nhập viện."
    ren panic "Tôi tới ngay."

    play music "audio/bgm_dread.wav" fadeout 1.0 fadein 1.0
    scene bg_hospital_corridor with slowfade
    show mob medic at p_right
    show ren work panic at p_left
    with dissolve
    doctor "Tim. Phải mổ trong đêm nay. Ca này cần van ma-kỹ thuật, bảo hiểm lao động tự do không chi trả."
    ren panic "Bao nhiêu?"
    doctor "Bốn trăm hai mươi nghìn."
    "Tôi có sáu trăm mười. Không phải nghìn."
    doctor "Tôi rất tiếc. Phòng tài vụ cần bảo lãnh trước nửa đêm."
    hide mob with dissolve
    "Tôi gọi hết danh bạ. Ông Hob đòi cầm cố cái quán. Tôi bảo ông đừng. Tomas ở bến cảng gửi tôi toàn bộ những gì anh ấy có: tám trăm."
    "Mười một giờ bốn mươi, đèn đỏ trước phòng cấp cứu chuyển sang xanh."
    show mob medic at p_right with dissolve
    doctor "Anh Kade? Viện phí đã thanh toán đủ. Chúng tôi bắt đầu mổ."
    ren panic "Ai trả?"
    hide mob
    show caelen uniform gentle at p_right
    with dissolve
    caelen gentle "Chào anh Ren. Anh băng ngược, nhưng không nhiễm trùng."

    scene cg_hospital_contract at cg_drift with slowfade
    caelen gentle "Đừng nghĩ đó là bố thí. Anh sẽ ghét tôi mất. Đây là một hợp đồng."
    caelen haughty "Trợ lý riêng tại dinh thự Vane. Ăn ở tại chỗ. Lương trừ dần vào nợ. Bốn năm, có khi ngắn hơn."
    ren tired "Sao lại là tôi?"
    caelen gentle "Vì đêm đó anh không hỏi tôi là ai."
    "Phía sau cửa kính, người ta đang mở lồng ngực bà tôi. Cây bút nặng hơn mọi bao hàng tôi từng vác."

    menu:
        "Ký thế nào?"
        "Ký. Tôi không có lựa chọn nào khác.":
            ren tired "Đưa bút đây. Đừng giả vờ là tôi được chọn."
            caelen haughty "Anh luôn được chọn, Ren. Chỉ là các lựa chọn có giá khác nhau."
        "Ký, vì tôi tin cậu ta.":
            $ shift(devotion=2)
            ren normal "Cậu đã cứu bà tôi. Tôi sẽ làm cho đáng."
            caelen gentle "Tôi biết mà."
        "Đọc từng điều khoản, rồi xin một bản sao.":
            $ shift(evidence=1)
            ren normal "Điều mười bảy: “Bên B không tiết lộ bất kỳ thông tin nào của Bên A, vô thời hạn.” Vô thời hạn?"
            caelen scheming "Anh đọc kỹ hơn người ta tưởng. Được. Một bản cho anh."
    play sound "audio/sfx_page.wav"
    "Mực đen, thấm rất nhanh. Bà tôi sống qua đêm đó. Tôi đã nghĩ như vậy là thắng."

    ## 1.3 Trợ lý trong đồng phục
    play music "audio/bgm_velvet.wav" fadeout 1.5 fadein 1.5
    scene bg_vane_foyer with slowfade
    show marcus stern at p_right with dissolve
    marcus stern "Marcus Thorne. Quản gia. Dậy lúc năm giờ. Không chạy trong hành lang. Không mở cửa nào đang đóng."
    show ren assistant awkward at p_left with dissolve
    ren awkward "Cái áo này hơi chật."
    marcus "Nó được may theo số đo của cậu."
    ren normal "Tôi chưa đưa số đo cho ai cả."
    marcus alert "Đúng vậy."
    hide marcus with dissolve
    call x_first_night
    call m1_training
    scene bg_vane_foyer with slowfade
    show ren assistant normal at p_left with dissolve
    "Rồi công việc thành nếp. Nó không khó. Xếp lịch. Mang cặp. Đứng sau ghế, cách hai bước. Nhớ loại trà nào dành cho vị khách nào."
    "Caelen dạy tôi đọc người khác: ai chạm cổ áo khi nói dối, ai cười trước khi đe dọa. Cậu ta dạy rất hay. Tôi quên tự hỏi vì sao một cậu học sinh lại biết những điều đó."

    scene bg_vane_dining with slowfade
    show caelen uniform gentle at p_left
    show mob crowd at p_right
    with dissolve
    khach "Lô hàng tháng Ba của tập đoàn tới trễ sáu ngày. Cậu nói là do bão?"
    caelen gentle "Do bão. Ren trực cảng hôm đó. Phải không, Ren?"
    "Tháng Ba tôi còn đang rửa nồi. Hôm đó trời nắng."

    menu:
        "Cả bàn tiệc quay sang nhìn tôi."
        "“Đúng, thưa ông. Bão rất lớn.”":
            $ shift(corruption=1, devotion=1)
            ren numb "Đúng, thưa ông. Bão rất lớn."
            caelen scheming "Thấy không? Tôi chỉ thuê người trung thực."
            "Lời nói dối trôi ra dễ đến mức tôi phải nuốt nước bọt để chắc rằng mình vừa nói."
        "“Tôi không nắm chuyện đó, thưa ông.”":
            ren normal "Tôi không nắm chuyện đó, thưa ông. Tôi sẽ kiểm tra lại sổ trực."
            caelen gentle "Cẩn thận quá mức. Tính anh ấy vậy."
            "Tối đó, trà của Caelen bị trả về ba lần vì “nguội”. Cậu ta không nhắc gì đến bữa tiệc. Không cần nhắc."

    scene bg_vane_foyer with dissolve
    show tomas normal at p_right
    show ren assistant normal at p_left
    with dissolve
    tomas normal "Ren? Trời, là cậu thật à? Họ đuổi cả tổ bốc xếp. Ba tháng lương, không một đồng. Cậu nói giúp một câu được không?"
    show marcus stern at p_mid behind tomas with dissolve
    marcus stern "Người này không có hẹn."
    menu:
        "Tomas, người đã gửi tôi toàn bộ tám trăm của mình."
        "Im lặng. Đây không phải chỗ của tôi.":
            $ shift(corruption=1)
            ren numb "...Mời anh ra cổng phụ."
            tomas bitter "Ừ. Cổng phụ. Áo đẹp đấy, Ren."
            hide tomas with dissolve
        "Lén đưa anh ấy tiền và lấy bảng lương bị quỵt.":
            $ tomas_helped = True
            $ shift(evidence=1, marcus_trust=1)
            ren normal "Để tôi tiễn anh ấy."
            hide tomas with dissolve
            "Ngoài cổng, tôi đưa anh ấy số tiền mình có và giữ lại bảng lương. Khi quay vào, Marcus đang đứng ngay sau cửa."
            marcus alert "Cậu tiễn khách hơi lâu."
            ren "Trời mưa. Đường trơn."
            marcus stern "...Ừ. Đường trơn."

    call m1_reading

    ## 1.4 Những vết xước dịu dàng
    play music "audio/bgm_warm.wav" fadeout 1.5 fadein 1.5
    play ambient "audio/amb_rain.wav" fadein 2.0 volume .5
    scene bg_diner_night with slowfade
    "Đêm nghỉ đầu tiên, tôi về quán cũ. Caelen đã ngồi sẵn ở quầy, đồng phục viền vàng, giữa những tay lái xe tải."
    show caelen uniform gentle at p_right
    show ren work normal at p_left
    with dissolve
    ren normal "Cậu lạc đường à?"
    caelen gentle "Marcus nói anh kể về món mì ở đây suốt. Tôi muốn biết cái gì mà không mua được."
    ren "Nó giá bốn đồng."
    caelen haughty "Tôi biết. Tôi đang ngạc nhiên đây."
    "Cậu ta ăn hết tô. Rồi nói, mắt nhìn vào đáy tô:"
    caelen hurt "Ở nhà, cha tôi ăn cùng tôi mỗi năm hai lần. Ông gọi đó là “kỳ đánh giá”. Tôi có nuôi một con chim hồi nhỏ. Ông bán nó, để dạy tôi về thanh khoản."
    "Tôi không biết câu chuyện đó thật bao nhiêu phần. Tay cậu ta không chạm cổ áo."

    menu:
        "Tôi đáp:"
        "“Cậu cứ tới đây ăn. Ông Hob không đánh giá ai.”":
            $ shift(devotion=1)
            ren normal "Cậu cứ tới đây ăn. Ông Hob không đánh giá ai cả."
            caelen smile "...Anh nói mấy câu như vậy mà không thấy xấu hổ nhỉ."
            "Lần đầu tiên cậu ta cười mà không nhìn xem tôi phản ứng thế nào."
        "“Sao cậu kể tôi nghe chuyện này?”":
            ren normal "Sao cậu kể tôi nghe chuyện này?"
            caelen scheming "Để anh thương hại tôi. Có hiệu quả không?"
            ren awkward "Có."
            caelen haughty "Tốt. Tôi thích người nói thật."

    stop ambient fadeout 2.0
    call x_gala
    call m1_wander

    ## 1.5 Sợi dây đồng hồ
    play music "audio/bgm_theme.wav" fadeout 1.5 fadein 1.5
    scene bg_private_suite with slowfade
    "Ngày bà tôi xuất viện, Caelen gọi tôi tới phòng cờ. Trên bàn là một chiếc hộp nhung."
    show caelen uniform gentle at p_right
    show ren assistant normal at p_left
    with dissolve
    caelen gentle "Ba tháng. Anh chưa trễ một lần nào. Mở ra đi."
    scene cg_watch_chain at cg_drift with slowfade
    play sound "audio/sfx_chain.wav"
    "Một chiếc đồng hồ quả quýt. Dây vàng, nặng tay. Mắt xích cuối cùng khắc gia huy nhà Vane."
    caelen gentle "Người trong nhà mới có. Đeo nó, sẽ không ai ở Valkenhar dám đụng tới anh."
    ren awkward "Tôi không nhận được. Cái này đáng giá..."
    caelen scheming "Tôi trừ vào đâu được chứ? Nó là quà. Chỉ cần khi tôi gọi, anh nhìn đồng hồ, và anh tới."
    caelen gentle "Hứa với tôi đi. Rằng anh sẽ không bỏ đi như những người khác."

    menu:
        "Sợi dây nằm trong lòng bàn tay tôi, lạnh và rất đẹp."
        "Hứa, và cài dây vào áo ngay trước mặt cậu ta.":
            $ shift(devotion=2)
            ren normal "Tôi hứa."
            "Tiếng khóa cài nghe rất khẽ. {i}Tách.{/i}"
            caelen gentle "Hợp với anh lắm."
        "Nhận, nhưng chỉ cất trong túi.":
            ren normal "Tôi sẽ giữ cẩn thận. Còn hứa thì... tôi chỉ hứa làm hết hợp đồng."
            caelen haughty "Anh mặc cả với cả lòng tốt nữa à, Ren?"
            "Cậu ta cười. Nhưng ngón tay gõ lên bàn cờ, đúng nhịp kim giây."
    "Nhiều năm rồi mới có người cần tôi, chứ không chỉ cần sức của tôi. Đó là điều tôi tự nói với mình."
    "Một con chó hoang không nhận ra sợi xích, nếu nó được làm bằng vàng."
    call m1_close
    return
