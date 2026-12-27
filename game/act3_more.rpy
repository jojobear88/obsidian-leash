## HỒI 3 — phần mở rộng #######################################################

## Ba con đường: mỗi lượt chơi chỉ thấy một.
label m3_route:
    $ route = dominant()
    if route == "ink":
        jump m3_ink
    if route == "page":
        jump m3_page
    jump m3_leash

## --- Lệ thuộc: "Cái bóng" ---------------------------------------------------
label m3_leash:
    play music "audio/bgm_velvet.wav" fadeout 1.5 fadein 1.5
    scene bg_private_suite with slowfade
    show caelen uniform gentle at p_right
    show ren assistant normal at p_left
    with dissolve
    caelen gentle "Từ hôm nay anh không cần làm việc nhà nữa. Anh chỉ cần ở trong tầm mắt tôi."
    "Cậu ta nói như thể đó là một sự thăng chức. Tôi nhận nó như một sự thăng chức."
    "Tôi đứng ở góc phòng khi cậu ta học. Đứng ở góc phòng khi cậu ta ăn. Tôi biết cậu ta sắp ho trước khi cậu ta ho. Người trong nhà thôi gọi tên tôi. Họ gọi tôi là “cái bóng”."
    "Có một buổi sáng tôi tìm mãi không ra chữ mình cần. Một chữ đơn giản, chỉ thứ dùng để quét nhà. Tôi đứng đó, miệng mở ra, và chợt nhận ra ba ngày rồi tôi chưa nói câu nào ngoài “vâng, thưa cậu”."
    scene bg_ren_quarters with dissolve
    show ren assistant tired at p_mid with dissolve
    play sound "audio/sfx_phone.wav"
    nurse "Anh Kade? Chủ nhật này là sinh nhật bà cụ. Cụ dặn tôi gọi, nói là anh bận thì thôi."
    "Bảy mươi tám tuổi. Tôi đã quên. Tôi nhớ Caelen uống trà ở bảy mươi hai độ, và tôi quên sinh nhật bà tôi."
    scene bg_vane_study with dissolve
    show caelen uniform hurt at p_right
    show ren assistant awkward at p_left
    with dissolve
    ren awkward "Chủ nhật này tôi xin nghỉ nửa ngày, thưa cậu."
    caelen hurt "Chủ nhật cha tôi gọi về. Anh biết mà."
    caelen gentle "Không sao. Anh cứ đi. Tôi tự lo được. Tôi vẫn luôn tự lo được trước khi có anh."
    "Đó là cái khóa tinh vi nhất tôi từng thấy. Nó được làm hoàn toàn bằng sự cho phép."
    menu:
        "Chủ nhật."
        "Ở lại. Bà sẽ hiểu.":
            $ shift(devotion=2)
            "Tôi gửi một bó hoa. Loại đắt. Người giao hàng chụp ảnh gửi về: bà ngồi bên bàn, có hai cái chén, và bó hoa cao quá nên bà phải nghiêng đầu mới thấy cửa."
            "Cuộc gọi của Alden kéo dài bốn phút. Sau đó Caelen bảo tôi có thể ra ngoài. Lúc ấy đã tám giờ tối."
            call m3_leash_kept
        "Đi. Không xin phép nữa." (need="Lệ thuộc dưới 14") if devotion < LE_THUOC_CAO:
            $ shift(devotion=-3)
            scene bg_care_home with slowfade
            "Tôi đi bộ, vì xe của dinh thự “đang bảo trì”. Mười một cây số, đi lên dốc. Tôi thở như con trâu, và thấy đường phố có màu."
            show ren assistant normal at p_left with dissolve
            show ba worry at p_right with dissolve
            ba worry "Con đi bộ à?"
            ren normal "Con đi ngắm cảnh."
            "Bà cắt bánh. Có hai cái chén. Bà đã để sẵn cái thứ hai từ sáng, “phòng khi”."
            ba worry "Tay con run kìa."
            "Tôi đang nhìn đồng hồ. Tôi đã nhìn nó mỗi phút một lần từ khi ngồi xuống. Bà đặt tay lên mặt đồng hồ, che nó lại, và cứ để tay ở đó cho tới khi chúng tôi ăn xong."
            "Khi tôi về, Caelen ngồi trong bóng tối. Cậu ta không mắng. Cậu ta chỉ nói: “Ông ấy hỏi bốn lần, và tôi đọc lại bốn lần.”"
            "Tôi thấy có lỗi. Nhưng lần này cái cảm giác đó đứng cách tôi một quãng, như một người lạ có khuôn mặt quen."
        "Rủ cậu ấy đi cùng." (need="Lệ thuộc 6") if devotion >= 6:
            $ shift(devotion=-1, marcus_trust=1)
            ren normal "Vậy cậu đi với tôi. Rút dây loa ra. Nói là chập điện. Ông Thorne có kinh nghiệm."
            "Cậu ta nhìn tôi như thể tôi đề nghị cùng bay ra cửa sổ. Rồi, rất chậm, cậu ta đứng lên đi lấy áo khoác."
            scene bg_care_home with slowfade
            show caelen uniform haughty at p_right
            show ren assistant normal at p_left
            with dissolve
            show ba stern at p_mid with dissolve
            ba stern "Cậu là người trả tiền gạc đây hả?"
            caelen haughty "...Vâng, thưa bà."
            ba gentle "Ngồi xuống. Gầy quá. Ở nhà không ai cho ăn à?"
            "Caelen Vane, người làm giám đốc ngân hàng đổ mồ hôi, ngồi thẳng lưng và ăn ba miếng bánh vì không biết cách từ chối."
            "Lúc về cậu ta im lặng rất lâu, rồi hỏi: “Bà anh muốn gì ở tôi?” Tôi bảo không muốn gì. Cậu ta không tin. Cậu ta mất ngủ vì chuyện đó."
    return

label m3_leash_kept:
    scene bg_ren_quarters with dissolve
    show ren assistant numb at p_mid with dissolve
    "Đêm đó tôi ngồi viết thư xin lỗi bà. Viết xong đọc lại, tôi thấy câu mở đầu là: “Thưa cậu.”"
    menu:
        "Tôi nhìn hai chữ đó."
        "Xé đi, viết lại bằng giọng của mình.":
            $ shift(devotion=-1)
            "Mất bốn tờ giấy. Bản cuối cùng chỉ có một dòng: “Con nhớ cháo bà nấu.” Đọc nghe giống tôi. Tôi mừng vì vẫn nhận ra được."
        "Gạch hai chữ đó, gửi luôn.":
            $ shift(devotion=1)
            "Bà không nhắc gì đến chữ bị gạch. Trong thư trả lời, bà viết tên tôi ba lần, như người ta gọi ai đó đang ở xa."
    return

## --- Tha hóa: "Bàn tay phải" -------------------------------------------------
label m3_ink:
    play music "audio/bgm_dread.wav" fadeout 1.5 fadein 1.5
    scene bg_vane_study with slowfade
    show caelen uniform scheming at p_right
    show ren assistant numb at p_left
    with dissolve
    caelen scheming "Cha tôi hỏi ai xử lý vụ Pell. Tôi nói là anh. Từ hôm nay, anh lo phần thu nợ ở cảng."
    "Ông Dace mang sổ tới. Ông ta không dám ngồi trước khi tôi ngồi. Tôi để ông ta đứng thêm một lúc, để xem cảm giác thế nào."
    dace "Có... có một chỗ lệch, thưa anh Kade. Chín mươi nghìn mất khỏi quỹ quý trước. Ở trên bảo tôi tìm. Nếu tôi không tìm ra thì..."
    ren numb "Đưa đây."
    window hide
    $ ok = play_puzzle("puzzle_sum", title="Chín mươi nghìn đi đâu", goal="Có người rút trộm đúng 90.000, rồi xé nhỏ ra thành nhiều khoản. Chọn các khoản cộng lại vừa khớp.",
        entries=[("Sửa mái kho số ba", 17500), ("Hoa cho lễ nhậm chức", 8200), ("Dầu máy, bến chín", 23800), ("Quà cho hội đồng", 31400), ("Găng tay lót chì", 12600), ("Thuê xe tải đêm", 26300), ("Trợ cấp tai nạn", 14900), ("Sơn lại hàng rào", 19700)],
        target=90000, hint="Tổng có số tròn nghìn: để ý chữ số hàng trăm. Khoản quà cho hội đồng nằm trong đó, trợ cấp tai nạn thì không.")
    if ok:
        $ shift(evidence=1, corruption=1)
        "Các con số khớp vào nhau như răng khóa. Tôi thấy thích thú, và mất một giây mới nhớ ra những con số này là gì."
        ren numb "Ông rút, ông Dace. Khoản quà hội đồng do chính tay ông ghi. Chữ số 4 của ông hở đầu."
        "Dace quỳ xuống. Tôi chưa từng thấy ai quỳ trước mặt mình. Trần nhà bỗng thấp hẳn đi."
        dace "Con gái tôi... tiền học của con bé... Xin anh..."
        menu:
            "Tay ông ta túm lấy gấu áo tôi. Áo may cho một người khác."
            "Giữ ông ta trong túi. Một chủ ngân hàng biết nghe lời thì hữu dụng.":
                $ shift(corruption=2)
                ren numb "Đứng lên. Từ giờ ông làm việc cho tôi. Không phải cho họ. Cho tôi."
                "Ông ta hôn tay tôi. Tôi lau tay sau đó. Tôi nhớ Caelen cũng lau tay như thế."
            "Che cho ông ta, và bảo ông ta đi khỏi thành phố.":
                $ shift(corruption=-2, evidence=1)
                ren tired "Có chuyến tàu lúc bảy giờ. Mang con gái ông theo. Để sổ thật lại."
                "Ông ta để lại cả hai quyển. Quyển thật có những cái tên mà quyển giả gọi là “dầu máy”."
    else:
        "Tôi không ra. Tôi bảo ông ta về, ngày mai tính. Ngày mai, bàn của ông ta trống trơn, và cô hầu đang lau cái ghế."
        $ shift(corruption=1)
        "Tôi đã có thể nói “để ông ấy yên”. Tôi có quyền nói câu đó. Tôi chỉ quên mất là mình có."

    play ambient "audio/amb_rain.wav" fadein 1.0 volume .4
    scene bg_dock_fog with slowfade
    show ren assistant numb at p_left
    show mob crowd at p_right
    with dissolve
    "Món tiếp theo ở xưởng đóng tàu. Một người thợ già nợ mười hai nghìn. Ông ta có đôi tay giống tay tôi."
    debtor "Cậu là thằng Ren bến số bốn phải không? Cậu từng vác gỗ cho tôi. Cậu còn đỡ tôi dậy hôm tôi trượt chân."
    ren numb "Mười hai nghìn. Hạn là hôm qua."
    debtor "Cho tôi một tháng. Con thuyền gần xong rồi. Bán được là tôi trả hết."
    menu:
        "Phía sau ông ta là khung một con thuyền dang dở, thơm mùi gỗ mới."
        "Đốt con thuyền. Cả bến cảng sẽ nhớ.":
            $ shift(corruption=3)
            play sound "audio/sfx_boom.wav" volume .5
            scene bg_vane_hall_fire with flashred
            "Gỗ khô cháy nhanh. Ông ta không la. Ông ta chỉ ngồi xuống, như thể ai vừa rút hết xương ra."
            "Cả bến cảng nhớ thật. Tuần đó không ai trễ hạn. Đêm nào tôi cũng ngửi thấy mùi gỗ mới."
        "Dọa. Không làm. Để nỗi sợ làm nốt phần còn lại.":
            $ shift(corruption=1)
            ren numb "Tôi rất thích con thuyền này. Tôi sẽ buồn nếu có chuyện gì xảy ra với nó."
            "Câu đó tới môi tôi trơn tru, đã mòn sẵn, như thể có người dùng nó trước tôi nhiều lần. Ông ta trả đủ trong ba ngày. Tôi không hỏi ông ta đã bán gì."
        "Trả hộ ông ta, bằng phần trăm của tôi." (need="Tha hóa dưới 15") if corruption < THA_HOA_TOT:
            $ shift(corruption=-2)
            ren tired "Xong rồi. Đừng hỏi ai trả."
            debtor "Cậu... Cậu vẫn là thằng Ren bến số bốn."
            "Tôi quay đi nhanh. Tôi không muốn ông ta nhìn kỹ hơn, rồi đổi ý."
    stop ambient fadeout 1.5
    return

## --- Chứng cứ: "Buồng điện thoại sau nhà giặt" ------------------------------
label m3_page:
    play music "audio/bgm_theme.wav" fadeout 1.5 fadein 1.5
    scene bg_ren_quarters with slowfade
    show ren assistant normal at p_mid with dissolve
    "Tôi có giấy. Thứ tôi thiếu là một người biết đọc giấy. Trong bốn vị khách của bàn trà ngày ấy, có một người viêm họng quanh năm vì hỏi quá nhiều."
    "Ivy Renn, tờ Valkenhar Buổi Sáng. Tôi không dám gọi cho cô ấy từ trong nhà. Nhưng ông Hob thì gọi được."
    "Buồng điện thoại sau nhà giặt. Hai mươi giờ mười lăm. Người gác đi vòng hết bốn phút."
    "Bảy chữ số. Ông Hob từng dạy tôi cách nhớ: “Bốn đồng một tô, một quả trứng, mở bảy giờ, hai mươi hai năm, số nhà không năm.”"
    window hide
    $ ok = play_puzzle("puzzle_code", title="Số của ông Hob", goal="“Bốn đồng một tô, một quả trứng, mở bảy giờ, hai mươi hai năm, số nhà không năm.”", answer="4172205", hint="4 · 1 · 7 · 22 · 05")
    if ok:
        $ knows_number = True
        hob calm "Quán mì."
        ren normal "Cháu đây."
        "Im lặng. Rồi tiếng ông đặt cái muôi xuống."
        hob worry "Nồi nước dùng của cậu vẫn còn nguyên dưới thùng muối. Cần tôi nêm thêm gì không?"
        ren normal "Cần một người nếm thử. Cô ấy họ Renn."
        $ shift(evidence=1)
    else:
        "Tôi quay nhầm hai lần. Lần thứ hai, một giọng đàn ông trong dinh thự hỏi: “Ai ở đầu dây?” Tôi gác máy và chạy."
        $ shift(devotion=1)
        "Phải thêm chín ngày, và một mẩu giấy gói trong bánh của bà Perla, tôi mới liên lạc được."
    scene bg_diner_night with slowfade
    show reporter sharp at p_right
    show ren work normal at p_left
    with dissolve
    reporter sharp "Tôi có mười phút, và tôi không trả tiền cho nguồn tin. Nói đi."
    ren normal "Tôi cũng không lấy tiền."
    reporter doubt "Vậy anh muốn gì? Ai cũng muốn gì đó."
    ren tired "Tôi muốn có người khác cũng biết. Để nếu tôi biến mất, nó không biến mất theo."
    "Cô ấy thôi khuấy trà. Trà hoa cúc."
    reporter doubt "Vụ này tôi theo sáu năm rồi. Trước tôi là thầy tôi. Ông ấy tìm được một nhân chứng, mười một năm trước. Một phu nhân. Cô ấy hẹn mang tới “trang số không”, trang đầu tiên của cuốn sổ, trang duy nhất có chữ ký thật của Alden Vane. Cô ấy không tới."
    $ elise_known = True
    ren normal "Cô ấy tên gì?"
    reporter doubt "Elise."
    menu:
        "Có xe đậu bên kia đường. Người trong xe không bật đèn."
        "Giao hết bản sao cho cô ấy ngay bây giờ.":
            $ shift(evidence=2)
            "Cô ấy nhét tập giấy vào giữa hai cái bánh kẹp rồi cắn một miếng thật to, mắt nhìn thẳng ra cửa sổ."
            reporter sharp "Tôi sẽ không đăng cho tới khi có trang đó. Thiếu nó, họ bảo anh giả mạo tất cả. Và họ sẽ đúng: chữ ký trên này toàn là của anh."
        "Chỉ đưa một nửa. Giữ lại phần đủ để tự vệ." (need="Niềm tin của Marcus 2") if marcus_trust >= 2:
            $ shift(evidence=1, marcus_trust=1)
            ren normal "Một nửa. Nửa kia ở chỗ một người còn cẩn thận hơn cả tôi."
            reporter sharp "Anh học nhanh đấy. Tiếc là học ở chỗ đó."
        "Bảo cô ấy ra cửa sau. Tôi ra cửa trước để chúng bám theo.":
            $ shift(evidence=1, devotion=-1)
            "Tôi đi bộ bốn cây số trong mưa với một chiếc xe bám sau lưng, thong thả, như dắt một con chó rất to đi dạo."
            "Khi tôi về, Caelen hỏi mì hôm nay thế nào. Tôi bảo hơi mặn."
    return

## Câu đố thẩm vấn: giữ vững lời khai
label m3_interrogation:
    $ held_truth = 0
    "Đêm thứ hai, cậu ta đổi cách. Cậu ta đọc lại lời khai của tôi, rất chậm, và mỗi lần lại cài vào đó một chi tiết sai. Nếu tôi gật đầu, nó thành sự thật."
    "Tôi phải nhớ. Chỉ cần nhớ thôi. Đó là thứ cuối cùng trong phòng này còn là của tôi."
    caelen gentle "“Đêm đó tôi gặp cậu Vane trong con hẻm. Cậu ấy bị thương ở cổ tay. Tôi băng cho cậu ấy bằng khăn tay của mình.” Đúng chưa, Ren?"
    menu:
        "Chỗ nào sai?"
        "Con hẻm.":
            call m3_i_miss
        "Cổ tay.":
            call m3_i_miss
        "Khăn tay.":
            call m3_i_hit
        "Không chỗ nào. Đúng hết rồi.":
            call m3_i_miss
    caelen gentle "“Viện phí của bà tôi là bốn trăm hai mươi nghìn. Cậu Vane trả trước nửa đêm. Hợp đồng bốn năm. Điều mười chín cấm tiết lộ thông tin.”"
    menu:
        "Chỗ nào sai?"
        "Số tiền.":
            call m3_i_miss
        "Bốn năm.":
            call m3_i_miss
        "Điều mười chín.":
            call m3_i_hit
        "Không chỗ nào. Đúng hết rồi.":
            call m3_i_miss
    caelen jealous "“Tôi đứng trong thư phòng tới hai giờ sáng. Cậu Vane đọc một cuốn sách năm trăm trang. Đêm cúp điện, tôi ra tới cổng lúc ba giờ hai mươi.”"
    menu:
        "Chỗ nào sai?"
        "Hai giờ sáng.":
            call m3_i_miss
        "Năm trăm trang.":
            call m3_i_miss
        "Ba giờ hai mươi.":
            call m3_i_hit
        "Không chỗ nào. Đúng hết rồi.":
            call m3_i_miss
    if held_truth == 3:
        $ shift(devotion=-2, evidence=1)
        ren tired "Khăn tay, điều mười chín, ba giờ hai mươi. Là gạc. Là điều mười bảy. Là ba giờ mười hai. Cậu muốn thử nữa không? Tôi còn nhớ nhiều lắm."
        "Cậu ta đặt bút xuống. Tôi nhận ra cậu ta không ghi gì cả từ nãy đến giờ. Trang giấy trắng."
    elif held_truth >= 1:
        "Tôi giữ được vài chỗ, để mất vài chỗ. Những chỗ mất cứ lung lay như răng sâu. Tôi không biết sáng mai mình sẽ nhớ bản nào."
    else:
        $ shift(devotion=2)
        "Tôi gật đầu, rồi lại gật đầu. Thật nhẹ nhõm khi có người nhớ hộ mình. Đó là điều đáng sợ nhất tôi từng cảm thấy, và tôi cảm thấy nó như một cái chăn."
    if ng:
        menu:
            "Cây thước gõ xuống bàn. Tôi đã nghe tiếng này rồi. Không phải đêm qua. Trước đó nữa."
            "Đọc tiếp lời khai thay cho cậu ta, kể cả đoạn chưa xảy ra." (secret=True) if ng:
                $ echo("study")
                ren tired "“Sáng ra, thủ phạm lộ diện: một kế toán bên cánh của Alden. Không ai xin lỗi tôi.” Cậu ghi đi, Caelen. Rồi sáng mai mở ra xem."
                caelen hurt "...Sao anh biết là kế toán?"
                ren tired "Tôi không biết. Hình như tôi đã ngồi ở đây rồi."
                "Cậu ta ghi. Tay cậu ta run, và lần này nó run không đúng lúc."
            "Im lặng.":
                "Tôi để cảm giác đó trôi qua. Thiếu ngủ thì người ta tưởng tượng ra đủ thứ."
    return

label m3_i_hit:
    $ held_truth += 1
    play sound "audio/sfx_blade.wav" volume .4
    ren tired "Sai chỗ đó."
    "Cây thước dừng nửa nhịp, rồi gõ tiếp."
    return

label m3_i_miss:
    play sound "audio/sfx_heart.wav"
    caelen gentle "Anh thấy chưa? Anh nhớ lẫn rồi. May mà có tôi ghi lại."
    "Cậu ta viết. Ngòi bút sột soạt. Một mảnh nhỏ của tôi vừa đổi hình dạng."
    return

## Thư phòng sau thẩm vấn: ngăn kéo khóa chữ
label m3_drawer:
    play music "audio/bgm_theme.wav" if_changed
    scene bg_vane_study with slowfade
    show ren wounded tired at p_left with dissolve
    "Caelen gục xuống bàn ngủ lúc rạng sáng. Cậu ta cũng thức suốt mấy đêm đó. Người canh ngục ngủ trước tù nhân. Cửa vẫn khóa, và chìa ở trong túi áo cậu ta."
    "Khi ngủ trông cậu ta đúng bằng tuổi của mình. Tôi suýt đắp áo cho cậu ta. Rồi tôi nhớ ra cái áo đó đã được dùng để làm gì."
    "Ngăn kéo khóa chữ nằm ngay trước mặt tôi. Bốn vòng."
    menu:
        "Đồng hồ đứng ở góc phòng chỉ ba giờ mười hai, như mọi khi."
        "Mở ngăn kéo.":
            window hide
            $ ok = play_puzzle("puzzle_word", title="Ngăn kéo của Caelen", goal="Bốn chữ cái, không dấu. Các vòng chữ mòn vẹt vì bị xoay quá nhiều lần.\nCả đời cậu ta chỉ từng đặt tên cho một thứ.",
                wheels=["TMNVC", "HOGNA", "IAEOU", "TCMNG"], answer="NGAN", hint="Tấm biển đồng trên bệ lồng chim. Cậu ta vừa nhắc lại cái tên đó.")
            if ok:
                jump m3_drawer_open
            "Vòng chữ kêu tách một tiếng to. Vai Caelen giật nhẹ. Tôi rụt tay lại và ngồi im như tượng cho tới sáng."
        "Ngồi yên. Tôi không muốn nợ thêm bí mật nào nữa.":
            $ shift(devotion=1)
            "Tôi ngồi canh cho cậu ta ngủ. Nếu ai nhìn vào lúc đó, họ sẽ không biết trong hai người ai mới là tù nhân."
    return

label m3_drawer_open:
    play sound "audio/sfx_page.wav"
    $ elise_known = True
    $ knows_time = True
    $ shift(evidence=1)
    "Bên trong không có tiền, không có súng. Có một tấm ảnh: một người phụ nữ lông trắng, áo khoác lữ hành, tay đặt trên vai một cậu bé ôm lồng chim."
    "Sau ảnh, nét chữ trẻ con, bút chì tô đi tô lại:"
    letter "Mẹ đi lúc 3 giờ 12 phút. Mẹ bảo 4 ngày. Con đợi dưới sân."
    "Bên dưới, cùng một nét chữ nhưng đã lớn hơn vài tuổi:"
    letter "Đồng hồ của mẹ. Đã thử 214 lần. Không mở được. Có lẽ bên trong chẳng có gì."
    "Bốn ngày. Không phải là con chim. Hoặc không chỉ là con chim."
    "Tôi nhìn chiếc đồng hồ quả quýt nằm trên bàn, thứ đã bị lấy khỏi người tôi. Cậu ta đã trao cho tôi vật duy nhất của mẹ mình, rồi gọi nó là sợi xích."
    menu:
        "Caelen cựa mình. Tôi còn vài giây."
        "Trả mọi thứ về chỗ cũ. Không nhắc tới.":
            $ shift(marcus_trust=1)
            "Tôi khóa ngăn kéo lại, xoay lệch các vòng chữ. Có những thứ tìm thấy rồi thì nên biết xấu hổ vì đã tìm."
        "Đặt tấm ảnh lên bàn, chờ cậu ta thức dậy.":
            $ shift(devotion=1, evidence=1)
            show caelen uniform hurt at p_right with dissolve
            caelen hurt "...Anh mở được."
            ren tired "Con chim không phải là con chim."
            caelen remorse "Có con chim thật mà. Nó bay mất cùng tuần đó. Tôi thấy kể chuyện con chim thì dễ hơn."
            "Đó là câu dài nhất cậu ta từng nói mà không nhằm lấy thứ gì."
        "Ghi nhớ. Đây là cái cán để cầm cậu ta.":
            $ shift(corruption=2)
            "Hai trăm mười bốn lần. Người ta làm được rất nhiều thứ với một con số như vậy. Tôi cất nó cạnh bốn ngày dưới sân."
    return

## Đêm sau vụ con dao: hệ quả của lựa chọn
label m3_after_blade:
    play music "audio/bgm_theme.wav" fadeout 1.5 fadein 1.5
    if blade == "cut":
        scene bg_ren_quarters with slowfade
        show ren assistant numb at p_mid with dissolve
        "Tôi rửa tay bằng nước nóng, rồi nước lạnh, rồi xà phòng nhà bếp. Rửa nồi mười năm, tôi biết khi nào một thứ đã sạch. Lần này tôi không biết."
        "Dưới cửa có một tờ giấy đẩy vào. Không phải của Marcus. Là một bức vẽ bằng bút chì: con thuyền không buồm, mũi thuyền đã được sửa nhẹ đi. Ở góc: “Cố vấn: Ren”."
        "Tomas đã giữ nó trong túi áo. Có người nhặt được lúc lau sàn."
        menu:
            "Bút chì lem ở chỗ có vết nước."
            "Giữ nó. Để nó làm tôi đau.":
                $ shift(corruption=-1)
                "Tôi dán nó phía trong cửa tủ, nơi sáng nào tôi cũng phải nhìn. Đau là dấu hiệu tay còn cảm giác."
            "Đốt đi.":
                $ shift(corruption=2)
                "Giấy cháy nhanh hơn người ta nghĩ. Tôi ngủ rất ngon. Đó mới là phần tôi không kể cho ai."
    elif blade == "refuse":
        scene bg_ren_quarters with slowfade
        show ren assistant tired at p_left with dissolve
        "Vết cắt của Caelen dài bảy phân. Bác sĩ nói không sâu. Cả nhà nhìn tôi như thể chính tôi cầm dao."
        show caelen torn hurt at p_right with dissolve
        "Nửa đêm cậu ta tới, tay quấn băng, đứng ở cửa. Không bước vào. Lần đầu tiên cậu ta không bước vào."
        caelen hurt "Nếu có thể làm lại, anh vẫn nói không à?"
        menu:
            "Câu hỏi nghe như một cái bẫy. Nó cũng nghe như một câu hỏi."
            "“Vẫn nói không. Và vẫn băng cho cậu.”":
                $ shift(devotion=-1, evidence=1)
                ren normal "Vẫn không. Và tôi vẫn sẽ băng cho cậu sau đó. Hai chuyện đó đi cùng nhau được, Caelen."
                "Cậu ta đứng đó thêm một lúc, như đang dịch một câu ra ngôn ngữ của mình. Hôm sau, tôi thấy tên Tomas đã bị gạch khỏi danh sách dưới hầm. Mực gạch là của cậu ta."
            "“Tôi xin lỗi. Lỗi của tôi.”":
                $ shift(devotion=2)
                "Tôi xin lỗi vì đã không làm hại một người. Tôi nghe rõ từng chữ, và vẫn nói cho đến hết câu."
    else:
        scene bg_dock_fog with slowfade
        show marcus alert at p_right
        show ren assistant normal at p_left
        with dissolve
        "Tôi không được phép có mặt ở bến tàu đêm đó, nên tôi không có mặt. Tôi chỉ tình cờ đứng trong bóng tối cạnh một người cũng không có mặt."
        marcus alert "Mười chín năm. Tôi đưa mười bốn người xuống hầm đó."
        ren normal "Và tối nay?"
        marcus stern "Tối nay là người đầu tiên đi lên."
        "Trên thuyền, Tomas ngồi quay lưng về phía chúng tôi. Đến khi sương gần khép lại, anh ấy mới giơ tay, không ngoái đầu."
        menu:
            "Marcus châm một điếu thuốc rồi quên hút."
            "“Sao ông ở lại nhà này?”":
                $ shift(marcus_trust=1)
                marcus soft "Bà ấy nhờ tôi trông thằng bé. Trước khi đi. Tôi đã nhìn nó lớn lên thành cha nó, đúng giờ, từng ngày một. Tôi gọi đó là giữ lời."
                $ elise_known = True
                ren tired "Vẫn còn kịp mà."
                marcus "Cậu hai mươi lăm tuổi. Cái gì với cậu cũng còn kịp."
            "Đứng cạnh ông ấy, im lặng.":
                $ shift(marcus_trust=1, devotion=-1)
                "Chúng tôi đứng tới khi điếu thuốc cháy hết. Đó là cuộc trò chuyện dài nhất giữa chúng tôi cho tới lúc đó."
    return

## Sau phiên tòa: ai tới gõ cửa, và chiếc đồng hồ
label m3_door:
    play music "audio/bgm_theme.wav" fadeout 1.5 fadein 1.5
    scene bg_ren_quarters with slowfade
    show ren wounded tired at p_left with dissolve
    if marcus_trust >= 3:
        show marcus stern at p_right with dissolve
        marcus stern "Đừng ngồi dậy."
        "Marcus đặt một khay cháo xuống sàn, rồi ngồi luôn xuống sàn cạnh nó. Tôi chưa từng thấy ông ngồi."
        marcus soft "Bà Elise nấu dở lắm. Lần duy nhất bà ấy vào bếp, bà ấy làm cháy cái ấm. Thằng bé cười suốt một tuần. Tôi chỉ muốn cậu biết là đã có lúc nó cười như thế."
        ren tired "Chuyện gì đã xảy ra với bà ấy?"
        marcus soft "Ông chủ nói bà ấy lên tàu. Tôi lau chiếc xe đêm đó. Bùn trên lốp xe không phải bùn nhà ga."
        $ shift(evidence=1)
        "Ông đứng lên, phủi gối, và lại là quản gia. Ông để quên cái thìa. Trên cán thìa có quấn một mẩu giấy ghi số xe và ngày tháng."
        hide marcus with dissolve
    elif devotion >= 8:
        show caelen uniform gentle at p_right with dissolve
        "Caelen ngồi ngoài cửa, lưng tựa vào phía bên kia. Tôi biết vì nghe thấy tiếng cậu ta thở."
        caelen remorse "Tôi không ra lệnh khóa cửa này. Là cha tôi. Tôi không có chìa."
        ren tired "Lần đầu cậu ở cùng phía với tôi."
        caelen hurt "Tôi vẫn luôn ở cùng phía với anh."
        "Cậu ta tin điều đó. Tôi áp lưng vào cửa. Mười phân gỗ sồi, hai tù nhân, và chỉ một người biết mình là tù nhân."
        hide caelen with dissolve
    elif corruption >= 5:
        show vespera mock at p_right with dissolve
        "Cửa khóa từ bên ngoài. Vespera Nyx vẫn ngồi trên bậc cửa sổ, đung đưa chân."
        vespera mock "Tôi thích cách anh nhìn Alden hôm nay. Không sợ. Đo đạc. Như thợ may."
        ren numb "Bà muốn gì?"
        vespera curious "Tôi muốn biết anh định may cho ông ta cái gì. Áo, hay quan tài?"
        $ vespera_card = True
        "Khi tôi chớp mắt, bà ta đã đi. Trên bậc cửa có một chiếc lông đen và tấm danh thiếp không ghi số."
        hide vespera with dissolve
    else:
        "Không ai tới. Tôi nghe tiếng mưa, tiếng ống nước, tiếng căn nhà rắc rắc tự kéo giãn xương mình. Tôi chưa từng ở nơi nào đông người mà vắng đến vậy."
        "Gần sáng, bà Perla đẩy một ổ bánh qua khe cửa. Bà không nói gì. Bà gõ hai tiếng, để tôi biết là có người biết."
        $ shift(evidence=1)
        "Trong ổ bánh có một mẩu giấy gói thuốc, ghi tên người gác đêm và giờ đổi ca."
    call watch_try
    return

## Mở chiếc đồng hồ. Gọi ở cuối hồi ba, và lần nữa trong tuần cuối nếu chưa mở.
label watch_try:
    if watch_open:
        return
    "Chiếc đồng hồ nằm trên bàn. Nó nặng hơn một chiếc đồng hồ cỡ đó phải nặng. Lần này tôi để ý thấy nó, bằng đôi tay từng nhấc thùng hàng ghi sai nhãn."
    "Dưới núm vặn có một vòng khía nhỏ. Nếu chỉnh kim đúng một giờ nào đó rồi ấn vào..."
    menu:
        "Nhưng là mấy giờ?"
        "Thử chỉnh kim.":
            window hide
            $ ok = play_puzzle("puzzle_clock", title="Chiếc đồng hồ của Elise", goal="Chỉnh kim đến đúng thời khắc, rồi ấn núm vặn.", answer=(3, 12),
                hint=("Chiếc đồng hồ đứng trong thư phòng dừng ở mấy giờ?" if knows_time else "Đêm cúp điện, Caelen đọc giờ chính xác đến từng phút ở ngoài sân. Giờ nào cậu ta thuộc lòng đến thế?"))
            if ok:
                jump watch_opened
            "Không có gì xảy ra. Có lẽ nó chỉ là một chiếc đồng hồ. Tôi cài lại vào áo, và thấy nó nặng thêm."
        "Để yên. Nó chỉ là một sợi xích.":
            "Tôi úp nó xuống mặt bàn. Trong bóng tối nó vẫn chạy, đều đều, như có ai đang gõ nhẹ lên vai tôi."
    return

label watch_opened:
    $ watch_open = True
    $ elise_known = True
    play sound "audio/sfx_chain.wav"
    scene cg_watch_chain at cg_drift with dissolve
    "Ba giờ mười hai. Núm vặn lún xuống. Mặt sau chiếc đồng hồ bật ra như một cái vỏ sò."
    if ng and "car" in echoes:
        menu:
            "Bên trong có một mẩu giấy gấp rất nhỏ, mỏng như giấy cuốn thuốc."
            "Đọc thầm nội dung trước khi mở nó ra." (secret=True) if ng:
                $ echo("letter")
                ren tired "“Caelen, mẹ đi mở cửa. Không phải đi khỏi con.”"
                "Tôi mở mẩu giấy. Đúng từng chữ một. Tay tôi lạnh ngắt, nhưng không run."
                "Tôi đã ở đây rồi. Tôi đã làm hỏng chuyện này rồi. Có lẽ hơn một lần."
            "Mở ra đọc.":
                pass
    show elise gentle at p_mid, memory with dissolve
    letter "Caelen của mẹ.
Mẹ đi mở cửa. Không phải đi khỏi con. Bốn ngày. Nếu quá bốn ngày, đưa chiếc đồng hồ này cho người nào con tin, và nhờ người ta chỉnh kim về lúc mẹ hôn trán con."
    letter "Kèm theo đây là trang số không. Nó có chữ ký thật. Đừng để cha con thấy nó. Đừng học cách của cha con. — Elise"
    hide elise with dissolve
    "Có một tờ giấy thứ hai. Đầu trang là hình mặt trời khoét rỗng. Cuối trang là hai chữ ký: Black Sun, và Alden Vane. Không phải một cái tên mượn. Chính tay ông ta ký, mực đen, mười một năm trước."
    "Trang duy nhất trong cả cuốn sổ không có người thế mạng."
    $ shift(evidence=3)
    "Cậu ta đã thử hai trăm mười bốn lần. Cậu ta chưa bao giờ nói cho ai biết con số ba giờ mười hai, vì cậu ta nghĩ đó là giờ mình bị bỏ rơi."
    "Cậu ta giữ đáp án suốt mười một năm, và không biết đó là đáp án."
    scene bg_ren_quarters with dissolve
    return
