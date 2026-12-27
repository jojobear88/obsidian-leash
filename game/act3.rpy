## HỒI 3 — Cực hạn đạo đức ###################################################

label act3:
    call chapter("HỒI BA", "Cái giá của sự đồng lõa", "“Tôi không ép anh.\nTôi chỉ đặt con dao ở đây.”") from _call_chapter_2

    ## 3.1 Kẻ phản bội & con dao trên tay
    play music "audio/bgm_velvet.wav" fadein 2.0
    scene bg_vane_dining with slowfade
    "Tôi ở lại. Tôi học cách không nghe thấy gì dưới cầu thang. Tôi học rất nhanh."
    call m3_route
    play music "audio/bgm_velvet.wav" fadeout 1.0 fadein 1.0
    scene bg_vane_dining with slowfade
    "Rồi tới buổi sáng có tách trà đó."
    show caelen uniform gentle at p_right
    show ren assistant numb at p_left
    with dissolve
    caelen gentle "Anh thử trà trước đi. Quy định mới của cha tôi."
    "Tôi đưa tách lên miệng. Mùi hạnh nhân. Rất nhẹ. Bảy năm rửa nồi dạy tôi mùi của từng thứ không nên có trong nồi."
    ren panic "Đừng uống!"
    play sound "audio/sfx_boom.wav" volume .5
    "Tách trà vỡ trên sàn. Lớp men trắng sủi bọt."

    play music "audio/bgm_dread.wav" fadeout 1.0 fadein 1.0
    scene bg_basement_dark with slowfade
    show mob crowd at p_mid with dissolve
    hide mob
    show tomas wounded at p_mid
    with dissolve
    "Họ tìm ra người pha trà sau một giờ. Khi Marcus kéo bao trùm đầu ra, tôi quên cả thở."
    tomas wounded "Chào Ren. Áo vẫn đẹp nhỉ."
    if niko_safe:
        tomas wounded "Thằng Niko còn sống, nhờ cậu. Nó gửi thư về, vẽ kín cả mặt sau. Nhưng bốn đứa khác ở bến số chín thì không ai đẩy lên xe chở cá. Tôi là tổ trưởng của chúng, Ren."
    elif tomas_helped:
        tomas wounded "Cậu từng giúp tôi. Tôi không quên. Nhưng con trai tôi chết ở bến số chín, vì mấy cái ống sáng đó. Cậu ký nhận chúng mà, phải không?"
    else:
        tomas wounded "Tôi chờ cậu nói một câu. Một câu thôi. Rồi con trai tôi đi làm thay tôi ở bến số chín, chỗ mấy cái ống sáng đó. Nó mười chín tuổi."

    scene cg_traitor_blade at cg_drift with slowfade
    play sound "audio/sfx_blade.wav"
    caelen tyrant "Hắn định giết tôi. Hắn dùng tay anh để đưa tách trà."
    caelen gentle "Tôi không ép anh. Tôi chỉ đặt con dao ở đây. Anh cứ cho tôi thấy, anh đứng về phía ai."
    marcus stern "Cậu chủ. Việc này để tôi."
    caelen tyrant "Tôi không hỏi ông, Marcus."

    menu:
        "Con dao nằm trên bàn. Cán dao đã được xoay sẵn về phía tôi."
        "Cầm dao lên. Trừng trị anh ta.":
            $ shift(corruption=2, devotion=1)
            $ blade = "cut"
            play sound "audio/sfx_heart.wav"
            scene bg_basement_dark with flashred
            "Tôi sẽ không kể đoạn đó. Anh ấy còn sống. Tôi đã nghĩ điều đó khiến tôi tốt đẹp hơn."
            show caelen uniform gentle at p_right
            show ren assistant numb at p_left
            with dissolve
            caelen gentle "Tay anh không run. Lần đầu tiên."
            ren numb "Thưa cậu. Tôi lên rửa tay."
        "Đẩy con dao ra xa. “Không.”" (need="Lệ thuộc dưới 14") if devotion < LE_THUOC_CAO:
            $ shift(devotion=-1)
            $ blade = "refuse"
            scene bg_basement_dark with dissolve
            show ren assistant fierce at p_left
            show caelen uniform jealous at p_right
            with dissolve
            show tomas wounded at p_mid behind ren with dissolve
            ren fierce "Không. Cậu muốn làm quái vật thì tự cầm lấy."
            play sound "audio/sfx_blade.wav"
            "Trong một giây mọi người nhìn tôi, Tomas vùng dậy chụp lấy con dao. Lưỡi dao sượt qua cánh tay Caelen trước khi Marcus kịp chặn."
            show caelen torn hurt at p_right with flashred
            caelen hurt "...Đây là cái giá của chữ “không” đấy, Ren."
        "Đứng chắn trước Tomas, xin giao anh ta cho Marcus." (need="Niềm tin của Marcus 3") if marcus_trust >= 3:
            $ shift(marcus_trust=1)
            $ blade = "spare"
            scene bg_basement_dark with dissolve
            show ren assistant normal at p_left
            show marcus alert at p_right
            with dissolve
            show tomas wounded at p_mid behind ren with dissolve
            ren normal "Anh ta biết ai cung cấp chất độc. Người chết không khai được. Để ông Thorne hỏi."
            marcus stern "Cậu ấy nói đúng, cậu chủ."
            "Đêm đó, có một chiếc thuyền rời bến mà không bật đèn. Marcus không bao giờ nhắc đến nó. Tôi cũng vậy."

    call m3_after_blade
    call x_memorial

    ## 3.2 Nghi án thông đồng
    scene bg_ren_quarters with slowfade
    "Ba ngày sau, một lô hàng bị cướp. Có kẻ biết trước giờ và tuyến đường. Lịch trình nằm trong sổ của tôi."
    show marcus stern at p_mid with dissolve
    play sound "audio/sfx_door.wav"
    marcus stern "Cầm áo khoác theo. Dưới đó... à không. Cậu chủ muốn tự mình hỏi cậu."
    marcus alert "Nghe tôi. Nếu là tôi hỏi, mọi chuyện sẽ nhanh. Cậu ấy thì không nhanh. Ăn gì đi trước đã."

    play music "audio/bgm_dread.wav" if_changed
    scene cg_locked_study at cg_drift with slowfade
    "Thư phòng khóa trái. Một cái đèn. Hai cái ghế. Đồng hồ của tôi bị lấy đi, nên tôi không biết đã bao lâu."
    "Người của tổ canh gác đã “hỏi” tôi trước ở hành lang. Đó là vết máu trên áo. Caelen nổi giận với họ, đích thân mang gạc tới. Rồi khóa cửa lại, và bắt đầu."
    caelen jealous "Ai trả tiền cho anh?"
    ren tired "Không ai cả."
    caelen gentle "Anh khát không? Nói tôi nghe một cái tên rồi uống nước."
    ren tired "Tôi không có cái tên nào hết."
    "Cậu ta đọc lại lời khai của tôi, sai đi một chút. Tôi sửa. Cậu ta ghi: “Thay đổi lời khai”. Lần thứ mười, tôi không chắc bản nào là thật."
    "Mỗi khi tôi gục xuống bàn, cậu ta gõ thước. Rồi đắp áo khoác lên vai tôi. Rồi lại gõ thước."
    caelen hurt "Anh tưởng tôi thích thế này à? Anh làm tôi phải làm thế này."

    call m3_interrogation
    menu:
        "Hai đêm. Có lẽ ba."
        "Bám vào những điều chắc chắn thật." (need="giữ được ít nhất một chi tiết, hoặc Chứng cứ 3") if held_truth >= 1 or evidence >= 3:
            "Bà tôi tên Mai. Mì của ông Hob giá bốn đồng. Đêm đó tôi băng ngược, và nó vẫn cầm máu."
            ren normal "Tôi không phản cậu. Cậu biết thế. Cậu chỉ muốn nghe tôi van xin."
            "Cây thước dừng giữa chừng."
        "Nhận hết. Miễn là cậu ta thôi nhìn tôi như vậy.":
            $ shift(devotion=2)
            ren tired "Là tôi. Cậu muốn nó là gì cũng được. Tôi xin lỗi. Tôi xin lỗi."
            caelen remorse "...Không phải anh. Tôi biết không phải anh. Sao anh lại nhận?"
        "Dùng chính chiêu của cậu ta: im lặng cho tới khi cậu ta sợ." (need="Tha hóa 3") if corruption >= 3:
            $ shift(corruption=1)
            "Tôi ngả lưng ra ghế và nhìn cậu ta. Không trả lời. Không chớp mắt. Đếm nhịp trang giấy."
            "Đến lượt cậu ta lên tiếng trước."

    ## Vết nứt của kẻ thao túng
    play music "audio/bgm_theme.wav" fadeout 2.0 fadein 2.0
    scene bg_vane_study with slowfade
    show caelen uniform hurt at p_right
    show ren wounded tired at p_left
    with dissolve
    caelen remorse "Con chim đó. Chuyện tôi kể ở quán ấy. Cha tôi không bán nó."
    caelen remorse "Nó tên là Ngân. Tại màu lông."
    caelen "Tôi quên đóng lồng. Nó bay mất. Tôi ngồi dưới sân đợi bốn ngày. Tôi tưởng nó sẽ về, vì tôi đã tốt với nó."
    caelen "Tôi không biết cách nào khác để giữ một thứ, Ren. Nếu không khóa nó lại."
    menu:
        "Lần đầu tiên, tay cậu ta run không đúng lúc."
        "“Cậu mở cửa ra, rồi hỏi nó có muốn ở lại không.”":
            $ shift(devotion=1)
            ren tired "Cậu mở cửa ra. Rồi hỏi nó có muốn ở lại không. Khó thế thôi."
            caelen hurt "Lỡ nó nói không?"
            ren "Thì cậu buồn. Người ta vẫn sống được."
            "Cậu ta nhìn tôi như thể tôi vừa nói một ngoại ngữ."
        "“Đó là lời giải thích. Không phải lời xin lỗi.”":
            $ shift(devotion=-1)
            ren numb "Đó là lời giải thích. Không phải lời xin lỗi."
            caelen remorse "...Không. Không phải."
        "Ghi nhớ điểm yếu đó, và không nói gì.":
            $ shift(corruption=1)
            ren numb "Tôi hiểu, thưa cậu."
            "Tôi hiểu thật. Bốn ngày dưới sân. Đó là chỗ để đặt lưỡi dao, nếu có ngày cần đến."
    call m3_drawer
    scene bg_vane_study with dissolve
    "Sáng ra, thủ phạm lộ diện: một kế toán bên cánh của Alden. Không ai xin lỗi tôi. Chiếc đồng hồ được trả về bàn, dây đã đánh bóng lại."

    ## 3.3 Phiên tòa
    play music "audio/bgm_dread.wav" fadeout 1.0 fadein 1.0
    scene cg_tribunal_vane at cg_drift with slowfade
    "Rồi ông chủ thật sự trở về."
    alden cold "Con trai ta giữ một con chó hoang trong nhà, và hàng của ta thì biến mất. Ta muốn xem con chó đó."
    vespera curious "Đối tác của tôi cũng lo lắm, Alden. Bên tôi nghe nói cậu chủ nhỏ giấu ông một khoản. Tiền viện phí, chẳng hạn. Rút từ quỹ của chúng ta."
    "Bốn trăm hai mươi nghìn. Caelen đã lấy tiền của Black Sun để cứu bà tôi. Đứng bên tường, mặt cậu ta trắng hơn cả lông."
    alden pressure "Có đúng vậy không? Trả lời cẩn thận. Ta chỉ thanh lý một lần."

    menu:
        "Cả căn phòng đợi tôi."
        "Nhận hết về mình để bảo vệ Caelen.":
            $ shift(devotion=2)
            ren tired "Tôi giả mạo chữ ký của cậu ấy. Cậu ấy không biết."
            alden contempt "Trung thành và ngu ngốc. Một tài sản tốt. Giữ lại."
            "Ở bên tường, Caelen nhìn tôi như nhìn con chim quay về."
        "Nói sự thật.":
            ren normal "Đúng. Cậu ấy trả tiền mổ cho bà tôi. Đó là việc tử tế duy nhất tôi từng thấy trong cái nhà này."
            alden cold "Tử tế. Một khoản lỗ. Ta sẽ ghi lại."
            "Alden không phạt tôi. Ông ta phạt Caelen, bằng cách không nhìn cậu ta nữa."
        "Hướng nghi ngờ sang Vespera." (need="Tha hóa 4") if corruption >= 4:
            $ shift(corruption=1)
            ren numb "Lạ thật. Quỹ đó chỉ ba người biết. Vậy bà Nyx nghe từ ai? Trừ khi bà cũng biết lịch trình của lô hàng bị cướp."
            vespera mock "Ôi. Nó biết cắn này."
            alden calc "...Câu hỏi hay. Ta sẽ tự hỏi."
            "Tôi vừa bắt chước đúng giọng của Caelen. Không ai nhận ra, trừ Caelen."
        "Giữ họ nói chuyện, để Marcus kịp rút chìa khóa két." (need="Niềm tin của Marcus 5") if marcus_trust >= 5:
            $ shift(evidence=2)
            ren normal "Tôi muốn được trình bày từ đầu. Từ đêm mưa đó."
            "Tôi nói hai mươi phút. Sau lưng Alden, Marcus rót rượu, và chùm chìa khóa đổi chủ. Tối đó tôi có bản sao của toàn bộ sổ cái quý Một."
            marcus stern "Tôi đã đánh mất chùm chìa đó. Cậu nhớ cho kỹ."
    scene black with slowfade
    "Tôi đứng vững suốt buổi. Tôi chỉ gục khi đã về tới phòng, và cửa đã khóa. Từ bên ngoài, như mọi khi."
    call x_wall
    call m3_door
    return
