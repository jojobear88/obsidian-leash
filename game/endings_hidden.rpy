## KẾT ẨN ####################################################################
##   E: chỉ có khi chơi lại          F: niềm tin của Marcus
##   G: tha hóa rất cao              H: trả lá thư cho Caelen
##   I: chơi lại, gom đủ bốn dư âm

label ending_e:
    play music "audio/bgm_warm.wav" fadeout 2.0 fadein 2.0
    scene bg_diner_night with slowfade
    show ren work normal at p_mid with dissolve
    "Tôi đi lối trước. Giày ướt sũng. Có tiếng kim loại đập vào gạch, rất xa, ở phía bên kia dãy nhà. Tôi đứng lại dưới cột đèn."
    "Tôi biết là mình có thể quay lại. Tôi đứng đó bằng thời gian đun sôi một ấm nước."
    "Rồi tôi đi về nhà."
    scene bg_ren_room with slowfade
    "Mười một ngày sau, điện thoại reo. Tôi đã biết trước con số. Biết trước cũng không làm cho nó nhỏ đi."
    show ren work tired at p_left with dissolve
    "Lần này không có ai trả hộ. Ông Hob bán cái quán. Tomas góp tám trăm. Cả bến số bốn góp. Cha mẹ của những người tôi không biết tên cũng góp. Chúng tôi có được một nửa."
    doctor "Một nửa thì mua được loại van cũ. Nó sẽ chạy được một thời gian."
    "Nó chạy được mười bốn tháng. Bà thấy được hai mùa xuân. Tôi nấu cháo mỗi tối, và lần nào bà cũng chê nhạt."
    scene bg_dock_morning with slowfade
    show ren work normal at p_left with dissolve
    show tomas smile at p_right
    show niko happy at p_mid behind ren
    with dissolve
    "Tomas không bị đuổi. Niko nghỉ vác hàng để đi học nghề đóng tàu. Ông Hob nấu mì trong bếp nhà tôi, và cằn nhằn về cái bếp."
    hide tomas
    hide niko
    with dissolve
    "Có hôm, trên tờ báo gói cá, tôi thấy một tin nhỏ ở trang sáu: người thừa kế nhà Vane được tìm thấy trong hẻm, đã qua cơn nguy kịch. “Một nhân viên của gia đình đã có mặt kịp thời.”"
    "Vài tháng sau, có tấm ảnh dinh thự Vane. Ở góc ảnh, cách ghế cậu ta hai bước, có một người đứng. Trẻ. Vai rộng. Áo hơi chật."
    "Người đó đeo một sợi dây đồng hồ bằng vàng."
    ren tired "Không phải tôi."
    "Tôi nói câu đó thành tiếng. Người bán cá nhìn tôi."
    "Tôi thoát rồi. Sợi xích thì không mất đi đâu cả. Nó chỉ đeo vào cổ một người khác, một người đã đi lối hẻm sau cho đỡ ướt."
    "Tối đó tôi viết một lá thư gửi cho người lạ trong ảnh. Tôi không biết tên anh ta, nên đề ngoài phong bì: “Gửi anh trợ lý. Vết cắt đó thẳng và gọn. Không phải tai nạn.”"
    "Tôi không biết thư có tới không. Nhưng tôi viết một lá mỗi tuần."
    call finish_ending("E", "Lối có đèn đường")
    return

label ending_f:
    play music "audio/bgm_dawn.wav" fadeout 2.0 fadein 2.0
    scene bg_basement_dark with slowfade
    show marcus alert at p_right
    show ren wounded normal at p_left
    with dissolve
    ren normal "Sáu người. Ông, tôi, bà tôi. Ông Hob, nếu ông ấy chịu bỏ cái quán."
    marcus stern "Bốn."
    ren normal "Bà Perla. Bà ấy biết nhiều quá."
    marcus alert "Năm."
    "Cả hai chúng tôi đều nhìn lên trần. Trên đó, cách ba tầng, có người đang đi qua đi lại."
    marcus stern "Tôi đã hứa trông thằng bé."
    ren tired "Vậy thì hỏi nó. Mở cửa, rồi hỏi."
    scene bg_vane_study with dissolve
    show caelen uniform hurt at p_right
    show ren wounded normal at p_left
    with dissolve
    ren normal "Đêm nay có người tới đốt nhà này. Có thuyền ở bến số hai. Tôi đi. Tôi không ở lại nữa, và tôi không đi vì cậu. Nhưng còn một chỗ."
    "Cậu ta nhìn chiếc đồng hồ đứng. Nhìn tôi. Nhìn cánh cửa mở phía sau tôi."
    caelen hurt "Nếu tôi đi, cha sẽ lần theo cả thuyền. Ông ấy không tìm người. Ông ấy tìm tài sản."
    caelen haughty "Anh đi đi. Tôi sẽ đọc báo cáo quý cho ông ấy nghe. Tôi đọc được rất lâu mà không thở."
    if alden_open:
        caelen gentle "Bốn ngày, Ren. Rồi tôi sẽ thử tự mở cửa."
    "Cậu ta đưa tay ra, lòng bàn tay ngửa lên. Tôi đặt chiếc đồng hồ vào đó. Đây là lần đầu tiên cậu ta nhận lại một thứ gì từ tôi mà không ghi sổ."
    scene bg_dock_fog with slowfade
    play ambient "audio/amb_rain.wav" fadein 1.5 volume .5
    "Ba giờ mười hai phút. Marcus tháo sợi dây neo ông chưa từng tháo trong chín năm. Nút thắt đã cứng như đá. Ông cắt nó."
    show ren wounded normal at p_left
    show marcus stern at p_mid
    show ba stern at p_right
    with dissolve
    ba stern "Cậu lái thuyền kiểu gì mà như lái xe tang thế?"
    marcus soft "Thói quen nghề nghiệp, thưa bà."
    "Ông Hob ôm cái nồi trong lòng. Bà Perla ôm bộ dao. Không ai mang theo vàng."
    "Trên đồi, hàng rào nhấp nháy ba lần rồi tắt. Một quầng cam nở ra trong mưa. Không ai trên thuyền nói gì. Marcus đếm khẽ, môi mấp máy, và tôi biết ông đang đếm xem thằng bé cần bao nhiêu giây để chạy từ thư phòng xuống cầu thang phụ."
    ren tired "Tôi để cửa phụ mở. Tôi chèn cái chổi vào."
    marcus soft "...Cảm ơn cậu."
    scene bg_dock_morning with slowfade
    stop ambient fadeout 2.0
    show ren work normal at p_left with dissolve
    "Thị trấn mới không có đồi. Có một quán mì nhỏ, bàn kê hơi lệch. Người quản lý mặc vest đen, dọa khách bằng cách rót nước quá đúng mực."
    "Tôi mang theo đủ giấy tờ để làm một chuyện gì đó. Tôi vẫn chưa làm. Tôi có tên của Aldous Reeve, của Cass, của những người dưới hầm. Đêm nào tôi cũng tự hứa là tuần sau."
    "Ngày thứ tư, có một tấm bưu thiếp không ký tên. Mặt trước là hình một cái lồng chim. Cửa mở."
    "Mặt sau chỉ có hai chữ, nét rất đẹp, hơi run: “Gạc. Xuôi.”"
    ren smile "...Cậu ta tự băng được rồi."
    "Chúng tôi thoát được. Tôi vẫn chưa biết điều đó có giống với làm đúng hay không."
    call finish_ending("F", "Sáu chỗ trên thuyền")
    return

label ending_g:
    play music "audio/bgm_dread.wav" fadeout 2.0 fadein 2.0
    scene bg_vane_study with dissolve
    show caelen torn hurt at p_right
    show ren wounded numb at p_left
    with dissolve
    "Tôi nhìn hai thứ trên bàn. Tờ hợp đồng. Chùm chìa khóa. Tôi thấy cả hai đều nhỏ."
    ren numb "Tôi không lấy cái nào."
    caelen hurt "Vậy anh... ở lại, hay..."
    "Tôi lấy từ túi áo tấm danh thiếp đen, lật mặt sau. Dòng chữ đã đổi: “Chúng tôi biết.”"
    show vespera mock at p_mid with dissolve
    vespera mock "Đúng giờ. Tôi thích điều đó ở một đồng nghiệp."
    caelen jealous "Ren. Anh không biết họ là gì đâu."
    ren numb "Tôi biết chính xác họ là gì. Họ là cuốn sổ. Nhà cậu chỉ là một trang."
    "Tôi đọc cho Vespera ba dòng về ngôi nhà này. Tài sản. Nợ. Người thừa kế: còn dùng được, dễ dẫn dắt, sợ nhất là bị bỏ lại. Tôi đọc trước mặt cậu ta. Tôi không thở ở giữa câu."
    "Cậu ta nghe hết. Rồi hỏi, rất khẽ:"
    caelen remorse "Anh có ghi chỗ mì ngon không?"
    ren numb "Không. Khoản đó không đáng kể."
    scene bg_throne_ledger with slowfade
    show vespera bored at p_right
    show ren suit numb at p_left
    with dissolve
    "Ba năm. Bốn thành phố. Tôi không ngồi ghế cao, tôi đứng sau nó, cách hai bước. Tôi chọn người ngồi. Tôi chọn cả ngày họ thôi ngồi."
    "Ở mỗi thành phố tôi tìm một nhà giàu đang nứt, và một người nghèo tốt bụng đi ngang con hẻm đúng lúc. Hóa ra Alden đã tìm ra công thức. Ông ta chỉ thiếu kiên nhẫn."
    vespera curious "Anh có bao giờ thấy tội cho họ không?"
    ren numb "Có. Đó là cách tôi biết ai dùng được."
    scene bg_alley_rain with slowfade
    play ambient "audio/amb_rain.wav" fadein 1.0
    "Đêm nay mưa. Trong hẻm có một cô bé nằm tựa thùng rác, cổ tay rớm máu. Vết cắt thẳng và gọn. Tôi trả tiền cho vết cắt đó."
    "Tôi ngồi trong xe, tắt đèn, và chờ. Một người phụ bếp trẻ đi ra từ cửa sau, che đầu bằng hộp cơm."
    "Cô ấy dừng lại. Tôi nín thở. Có một phần trong tôi, rất nhỏ, gần như một lỗi sổ sách, đang van cô ấy đi lối khác."
    "Cô ấy quỳ xuống."
    ren numb "...Ghi vào sổ đi."
    call finish_ending("G", "Mặt trời khoét rỗng")
    return

label ending_h:
    play music "audio/bgm_theme.wav" fadeout 2.0 fadein 2.0
    scene bg_vane_study with dissolve
    show caelen torn hurt at p_right
    show ren wounded tired at p_left
    with dissolve
    ren tired "Tôi có đủ giấy để làm sập ngôi nhà này. Tôi định làm việc đó. Nhưng có một thứ tôi không có quyền dùng khi chưa hỏi."
    "Tôi nhìn vào túi áo ngực cậu ta. Trang số không vẫn gấp cùng lá thư của Elise."
    ren normal "Nó là của mẹ cậu. Nên tôi hỏi. Cậu nói không cũng được."
    "Lần thứ hai trong đời, có người mở cửa rồi hỏi cậu ta."
    caelen remorse "Nếu tôi đưa nó ra... tôi cũng phải khai. Về anh. Về Cass. Về cái hầm."
    ren tired "Ừ."
    caelen cry "Người ta sẽ ghét tôi."
    ren normal "Một số người. Trong đó có tôi, vài ngày trong tuần."
    "Cậu ta cười, một tiếng cười xấu xí và ướt nhẹp, không dùng được cho bữa tiệc nào."
    caelen smile "Vậy tôi tự đi. Anh đừng dắt."
    scene bg_vane_courtyard_raid with slowfade
    "Chúng tôi đi bộ xuống đồi. Hai người, cách nhau bốn bước, không ai đi trước ai. Khi ngang qua nhà kính vỡ, cậu ta rẽ vào, và tháo hẳn cánh cửa lồng ra khỏi bản lề."
    caelen remorse "Để khỏi phải nhớ xem đã đóng chưa."
    scene cg_end_a_collapse at cg_drift with slowfade
    play music "audio/bgm_dawn.wav" fadeout 2.0 fadein 2.0
    "Phòng khai của Cục Kiểm soát có tường màu bánh quy. Người ta hỏi cậu ta có cần người giám hộ không. Cậu ta bảo cần. Đó là lần đầu tôi nghe cậu ta nói mình cần gì mà không đặt giá."
    "Cậu ta khai mười một tiếng. Ba lần cậu ta bắt đầu nói tránh đi, và ba lần cậu ta tự dừng lại: “Không đúng. Để tôi nói lại.”"
    letter "Tôi đã nói dối anh Kade về nguồn gốc món nợ. Tôi đã nhốt anh ấy. Tôi đã làm cho anh ấy tin là lỗi của anh ấy. Tôi biết mình làm gì. Tôi còn trẻ, nhưng tôi biết."
    "Tôi ngồi ở phòng bên, nghe qua vách. Tôi tưởng mình sẽ thấy hả hê. Tôi chỉ thấy cái xương sườn nào đó trong ngực, đã nín suốt một năm, thở ra."
    scene bg_station with slowfade
    show caelen uniform remorse at p_right
    show ren work normal at p_left
    with dissolve
    "Bốn tháng sau, ở ga tàu. Dì Isaure, em gái của Elise, đứng cách đó vài bước, cầm hai cái vé. Bà có đôi mắt vàng y hệt trong bức chân dung bị úp mặt."
    isaure "Tôi viết thư cho thằng bé mười một năm. Alden trả lại hết, nguyên phong bì. Tôi giữ cả."
    caelen smile "Dì ấy có một cái hộp. To lắm. Tôi mới đọc tới năm tôi chín tuổi."
    "Tòa tuyên cậu ta năm năm quản chế, giao cho dì, và cả đời phải trả lời thư của những người muốn hỏi. Cậu ta trả lời từng lá. Lá của vợ Aldous Reeve, cậu ta viết lại mười chín lần."
    if tomas_helped or blade != "cut":
        "Tomas không trả lời thư. Anh ấy gửi lại phong bì, bên trong có một mẩu bút chì. Tôi không biết đó là tha thứ hay là lời kết tội. Caelen giữ nó cả hai kiểu."
    caelen remorse "Tôi không xin anh tha thứ. Dì bảo xin cũng là một cách đòi."
    ren normal "Dì cậu khôn đấy."
    caelen hurt "Tôi trả anh cái này."
    "Cậu ta đưa tôi một tờ tiền bốn đồng, đã nhàu."
    caelen smile "Tiền tô mì. Đêm đó tôi về mà không trả. Tôi bảo Marcus ghi vào sổ, rồi tôi bảo ông ấy xóa đi. Tôi không muốn nợ anh một thứ mà tôi trả được."
    "Tôi cầm tờ tiền. Trong tất cả các khoản giữa hai chúng tôi, đó là khoản duy nhất sòng phẳng."
    play sound "audio/sfx_chain.wav"
    ren smile "Còn chiếc đồng hồ thì cậu giữ đi. Nó là của cậu mà."
    "Cậu ta mở nắp. Bên trong giờ trống không. Cậu ta lên dây, chỉnh kim về giờ đúng, chín giờ kém năm, và để cho nó chạy."
    hide caelen with dissolve
    "Tàu chuyển bánh. Cậu ta không vẫy tay. Cậu ta mở cửa sổ toa, rồi cứ để nó mở như thế suốt quãng đường tôi còn nhìn thấy."
    scene bg_skyline_dawn with slowfade
    show ren work normal at p_mid with dissolve
    "Tôi không biết sau này cậu ta sẽ thành người thế nào. Tôi không còn phải biết nữa."
    show ren work smile with dissolve
    "Tôi đi bộ về quán, trả ông Hob bốn đồng, và rửa cái nồi. Một lần là sạch."
    call finish_ending("H", "Lồng mở")
    return

label ending_i:
    play music "audio/bgm_theme.wav" fadeout 2.0 fadein 2.0
    scene bg_ren_quarters with dissolve
    show ren wounded fierce at p_mid with dissolve
    "Tôi đã ngồi trên chiếc giường này trước đây. Tôi đã tắt đèn, để nguyên giày, và chờ. Tôi nhớ mùi khói trước khi có khói."
    "Có lần tôi mang giấy tờ ra bình minh. Có lần tôi ngồi lên ghế. Có lần tôi bước sang một bên, và có lần tôi không bước. Tôi không biết mình đang nhớ hay đang bịa. Tôi chỉ biết những lần ấy có một điểm chung: tôi luôn đợi tới khi cửa bị phá."
    "Lần này tôi không đợi."
    play sound "audio/sfx_door.wav"
    scene bg_vane_foyer with slowfade
    show marcus alert at p_right
    show ren wounded normal at p_left
    with dissolve
    ren fierce "Ông Thorne. Còn hai tiếng bốn mươi phút. Hàng rào sẽ tắt trong mười một giây, cánh đông vỡ trước. Tôi cần ông đưa hết người dưới hầm và người trong bếp ra cổng phụ."
    marcus alert "Sao cậu biết?"
    ren tired "Tôi đã thấy ông nói với tôi rằng ông chưa từng cứu ai trong nhà này. Ông nói với cái đầu đầy máu. Tôi không muốn nghe lại câu đó."
    "Ông nhìn tôi rất lâu. Rồi ông tháo găng tay trắng, gấp đôi, đặt lên bàn. Vết sẹo ở cổ tay lộ ra. Ông không kéo tay áo xuống."
    marcus stern "Bảy người dưới hầm. Mười một người trong bếp. Cho tôi bốn mươi phút."
    hide marcus with dissolve

    scene bg_private_suite with slowfade
    show caelen uniform hurt at p_right
    show ren wounded normal at p_left
    with dissolve
    "Caelen thức, tất nhiên. Cậu ta ngồi trên bậc cửa sổ, nhìn xuống sân."
    if alden_open:
        ren normal "Cậu đọc lá thư rồi. Giờ tới lượt trang còn lại."
    else:
        "Tôi đặt mẩu giấy của Elise vào tay cậu ta. Tôi đợi cậu ta đọc hết ba lần. Tôi biết sẽ là ba lần."
        caelen cry "...Không phải đi khỏi con."
    ren normal "Tôi sẽ nói một câu, và cậu được nói không. Tôi muốn đọc trang này ở phòng họp, trước mặt cha cậu và người của Black Sun. Đêm nay. Trước ba giờ mười hai."
    caelen hurt "Ông ấy sẽ nhìn tôi."
    ren normal "Ừ."
    caelen remorse "Tôi không giữ được mặt đâu, Ren. Tôi hết mặt rồi."
    ren tired "Vậy thì vào mà không có nó."
    "Cậu ta đứng dậy. Ở cửa, cậu ta dừng lại, và làm một việc tôi chưa từng thấy trong bất kỳ lần nào."
    "Cậu ta đứng sang bên, giữ cửa, và chờ tôi quyết định có đi hay không."

    play music "audio/bgm_dread.wav" fadeout 1.0 fadein 1.0
    scene cg_tribunal_vane at cg_drift with slowfade
    alden cold "Hai giờ sáng. Con chó và đứa trẻ. Ta hy vọng có lý do."
    vespera curious "Để họ nói, Alden. Tôi ngửi thấy mùi giấy cũ."
    "Bàn tay tôi không run. Tôi trải trang giấy ra dưới đèn."
    ren normal "Trang số không. Ký mười một năm trước. Black Sun nhận một phần ba bến cảng. Trong khi đó, sổ của các người ghi là một phần năm."
    "Vespera ngừng đung đưa chân."
    vespera bored "...Đọc lại con số đó."
    ren normal "Một phần ba. Ông ta đã ăn bớt của các người mười một năm. Ông ta giết người mang tờ giấy này đi, rồi mời các người tới xem, và nói với các người rằng đó là vì lòng trung thành."
    alden pressure "Một tờ giấy lộn. Caelen. Nói cho họ biết đây là giả."
    "Mọi người nhìn sang cậu ta. Đây là chỗ cậu ta giỏi nhất: một câu nói dối, đúng lúc, không thở ở giữa."
    "Cậu ta hít vào. Thật to. Ai cũng nghe thấy."
    caelen cry "Là thật. Là chữ ký của cha. Đó là nét chữ của mẹ. Con đợi mẹ bốn ngày dưới sân, và cha biết mẹ ở đâu."
    "Tôi chưa từng nghe sự im lặng nào giống thế. Nó không phải là công cụ của ai cả."
    alden contempt "Một khoản lỗ. Cả hai mẹ con."
    vespera bored "Không, Alden. Khoản lỗ là ông."
    "Bà ta đứng lên, vuốt áo choàng. Bốn người hộ vệ của bà ta thôi đứng sau lưng mình, và chuyển sang đứng sau lưng ông ta."

    menu:
        vespera "Tôi có thể lo chuyện này ngay tại đây. Gọn lắm. Anh chỉ cần gật đầu."
        "Gật đầu.":
            "Tôi thấy đầu mình bắt đầu cúi xuống. Dễ thật. Rồi Caelen nói, rất nhỏ: “Đừng.” Cậu ta không nhìn cha mình. Cậu ta nhìn tôi."
            ren tired "...Không. Ông ta phải trả lời. Bằng tên thật, trước người sống."
        "“Không. Ông ta sẽ ra tòa.”":
            ren fierce "Không. Có mười chín cái tên cần được đọc trước mặt ông ta. Tôi mang theo danh sách."
    vespera mock "Chính nghĩa. Lãng phí quá. Được thôi, tôi lấy phần chênh lệch mười một năm, rồi chúng tôi rời Valkenhar. Một thành phố có người đọc kỹ thì buôn bán khó lắm."

    play music "audio/bgm_raid.wav" fadeout 1.0 fadein .5
    scene bg_vane_courtyard_raid with flashred
    play ambient "audio/amb_rain.wav" fadein 1.0
    "Ba giờ mười hai phút. Hàng rào nhấp nháy. Mười một giây. Tắt."
    show varek snarl at p_right
    show ren wounded normal at p_left
    with dissolve
    varek snarl "HỘI CHỮ THẬP TRO GỬI LỜI... Khoan. Sao cổng mở sẵn?"
    "Tôi đứng giữa sân, một mình, dưới mưa. Trong tay tôi là một cái túi."
    ren normal "Nửa tiền còn lại. Lão quỵt của các anh. Tôi rút từ két của lão, có biên nhận. Ký vào đây."
    show sera sly at p_mid with dissolve
    sera sly "Ủa. Tôi mất ba tuần để làm cái thuốc phá rào đó."
    varek grin "...Mày là thằng đầu bếp trong hẻm."
    ren normal "Ừ. Và anh là người rạch cổ tay một đứa trẻ để lấy tiền. Tôi trả cho xong nợ. Tôi không trả vì quý anh. Cảnh sát tới chân đồi trong hai mươi phút nữa."
    "Hắn đếm tiền. Hắn ký. Nét chữ của hắn đẹp bất ngờ."
    varek fierce "Một năm qua tao cứ nghĩ, lẽ ra nên gõ cửa cái quán đó, chỉ cho mày thằng nhóc nằm đâu. Tối đó lạnh thật."
    ren tired "Tôi vẫn tìm ra cậu ấy mà."
    hide varek
    hide sera
    with dissolve
    "Hắn đi. Trong hành lang nhà Vane, có một người trạc tuổi tôi đeo mặt nạ, đang ngáp, vác búa quay ra xe. Hắn sẽ không bao giờ biết vì sao tôi nhìn hắn như thế."
    show ren wounded cry at p_left with dissolve
    "Hắn còn sống. Tôi đứng dưới mưa và khóc, vì một người lạ còn sống."

    stop ambient fadeout 3.0
    play music "audio/bgm_dawn.wav" fadeout 2.0 fadein 3.0
    scene bg_skyline_dawn with slowfade
    "Mười chín cái tên được đọc trước tòa. Aldous Reeve. Cass Lindqvist. Elise Aurelia. Marcus đọc. Ông chỉ dừng lại một lần."
    "Marcus nhận phần của mình: sáu năm. Ông bảo như vậy là rẻ. Tháng nào tôi cũng tới thăm, mang theo mì. Ông vẫn chê tôi đi đứng nặng gót."
    if niko_safe:
        show tomas smile at p_right
        show niko happy at p_left
        with dissolve
        "Niko về, cao thêm ba phân, mang theo một bản vẽ. Mũi thuyền nhẹ, đuôi thuyền đẹp. Cậu nhóc và Tomas mở một xưởng nhỏ. Con thuyền đầu tiên sơn trắng, tên là “Ngân”. Cậu nhóc không biết vì sao tôi đòi đặt cái tên đó."
    scene bg_station with slowfade
    show caelen uniform gentle at p_right
    show ren work normal at p_left
    with dissolve
    caelen remorse "Dì bảo tôi có thể viết thư cho anh. Tôi bảo để tôi hỏi anh trước."
    "Đó là cả một câu. Không có cái móc nào bên trong. Tôi lật đi lật lại, theo thói quen, và không tìm thấy."
    menu:
        "Tàu còn bốn phút."
        "“Mỗi năm một lá. Tôi sẽ đọc.”":
            ren normal "Mỗi năm một lá. Tôi không hứa trả lời."
            caelen smile "Vậy là nhiều rồi."
        "“Đừng. Cậu viết cho những người khác đi.”":
            ren normal "Đừng viết cho tôi. Mười chín cái tên đó đều có người thân."
            caelen remorse "...Ừ. Phải rồi."
            "Cậu ta chịu được. Người ta vẫn sống được khi nghe chữ “không”."
    "Cậu ta lên tàu. Tôi ở lại sân ga. Không ai bỏ ai cả. Chỉ là có người đi, và có người về nhà."
    scene bg_alley_rain with slowfade
    play ambient "audio/amb_rain.wav" fadein 2.0
    show ren work normal at p_mid with dissolve
    "Đêm đó tôi đi lối hẻm sau cho đỡ ướt."
    "Thùng rác vẫn ở đó. Bức tường gạch vẫn ở đó. Tôi đứng một lúc, và chờ cái cảm giác quen thuộc kia, bài hát tôi biết lời mà chưa từng nghe."
    "Nó không tới. Từ chỗ này trở đi, tôi không biết chuyện gì sẽ xảy ra."
    ren smile "...Tốt."
    "Trong túi tôi có cuộn gạc mới mua. Phòng khi có ai cần. Lần này thì tôi biết cách băng rồi."
    stop ambient fadeout 3.0
    call finish_ending("I", "Trang số không")
    return
