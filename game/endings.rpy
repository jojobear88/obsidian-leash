## CÁC KẾT THÚC ##############################################################

screen ending_card(key, title):
    add "gui/chapter.png"
    vbox:
        align (.5, .48) spacing 22
        text "KẾT THÚC [key]" font gui.interface_text_font size 38 color "#c9a35a" xalign .5 kerning 8 at card_in(0.0)
        text title font gui.text_font size 70 color "#f3ecdc" xalign .5 textalign .5 at card_in(.4)
        add Solid("#c9a35a", xysize=(220, 2)) xalign .5 at card_in(.8)
        text "Lệ thuộc [devotion]     Tha hóa [corruption]     Chứng cứ [evidence]" font gui.interface_text_font size 28 color "#a89a86" xalign .5 at card_in(1.0)

label finish_ending(key, title):
    $ reach_ending(key)
    window hide
    scene black with slowfade
    show screen ending_card(key, title)
    with dissolve
    pause
    hide screen ending_card
    with dissolve
    stop music fadeout 2.0
    stop ambient fadeout 2.0
    ## Kết thúc có thể tới từ bất kỳ hồi nào, nên về thẳng menu chính.
    $ renpy.full_restart()

label ending_a:
    $ caelen_safe = True
    play music "audio/bgm_dawn.wav" fadeout 2.0 fadein 2.0
    show ren wounded normal at p_left
    ren normal "Tôi không giết cậu. Tôi cũng không cứu cậu nữa. Tôi chỉ nói ra."
    caelen jealous "Anh có biết họ sẽ làm gì với cái tên Vane không?"
    ren normal "Ghi nó đúng cột."
    scene cg_end_a_collapse at cg_drift with slowfade
    "Bản hợp đồng. Bảng lương. Giấy than. Những trang sổ cái. Mỗi thứ một mình chỉ là giấy. Đặt cạnh nhau, chúng là một cái thòng lọng, và lần này nó không ở cổ tôi."
    "Ông Hob mang bản sao tới ba tòa báo và Cục Kiểm soát Ma pháp Azria trong cùng một buổi sáng. Ông giấu chúng dưới đáy nồi nước dùng."
    if marcus_trust >= 2:
        "Marcus Thorne ra làm chứng, đầu còn quấn băng. Ông khai suốt chín tiếng, không xin giảm nhẹ một điều nào."
    if alden_alive:
        "Alden Vane ngồi ở hàng ghế bị cáo, vẫn thẳng lưng. Ông ta sửa lỗi chính tả trong bản cáo trạng. Khi người ta đọc tên Elise, ông ta nhìn đồng hồ. Đó là lần duy nhất tôi thấy tay ông ta run."
    elif watch_open:
        "Trang số không được đọc cuối cùng. Người ký đã chết, nhưng chữ ký thì chưa. Nó gỡ tên tôi, và tên những người trước tôi, ra khỏi từng dòng một."
    "Tập đoàn Vane & Aurelia sụp đổ trong mười sáu ngày. Bến số chín bị niêm phong. Black Sun mất đường dây ở Valkenhar. Vespera Nyx biến mất, để lại trên bàn điều tra một chiếc lông đen và lời nhắn: “Thú vị đấy.”"
    scene bg_skyline_dawn with slowfade
    if blade == "cut":
        "Tomas ngồi ở hàng ghế thứ ba, tay phải giấu trong áo khoác. Tôi khai cả chuyện đó. Luật sư của tôi bảo không cần. Tôi bảo cần."
    elif blade == "spare":
        show tomas smile at p_right with dissolve
        "Tomas về bằng thuyền để làm chứng. Anh ấy đứng cạnh tôi trên bậc thềm tòa án, không nói gì, rồi chìa ra nửa cái bánh mì."
        hide tomas with dissolve
    "Tôi cũng ra tòa. Chữ ký vẫn là chữ ký. Án treo ba năm, cấm làm việc ở cảng, và những đêm tôi giật mình vì tiếng thước gõ trong đầu."
    show caelen uniform remorse at p_right
    show ren work normal at p_left
    with dissolve
    "Caelen được giao cho người giám hộ bên họ ngoại, ở một thành phố không có biển. Trước khi lên tàu, cậu ta xin gặp tôi năm phút."
    caelen remorse "Tôi đã nghĩ, nếu tôi đủ tốt với anh thì anh sẽ ở lại."
    ren normal "Cậu không tốt với tôi. Cậu rất chu đáo. Hai chuyện đó khác nhau."
    caelen remorse "...Tôi sẽ học. Chỗ khác nhau đó."
    play sound "audio/sfx_chain.wav"
    "Tôi trả lại chiếc đồng hồ. Cậu ta nhìn nó, rồi thả tay. Sợi dây trượt xuống khe đường ray."
    hide caelen with dissolve
    ren tired "Lần đầu tiên trong một năm, tôi không biết mấy giờ rồi."
    if corruption >= 5:
        "Đôi khi tôi vẫn nhìn tay người ta khi họ nói chuyện. Tôi biết ai sắp vay tiền, ai sắp nói dối. Tôi tập không dùng tới nó, như người bỏ rượu đi ngang quán rượu."
    if devotion >= 6:
        "Tháng đầu tiên, đêm nào tôi cũng tỉnh dậy lúc ba giờ mười hai, và lắng nghe một cái chuông không còn ở đó."
    scene bg_ren_room with slowfade
    show ba gentle at p_right
    show ren work normal at p_left
    with dissolve
    "Bà tôi về nhà cũ. Căn nhà nhỏ hơn cái chăn ở viện dưỡng lão. Bà ngồi bên cửa sổ, tháo cổ cái áo trợ lý ra, may lại thành cái tạp dề."
    ba gentle "Vải tốt. Bỏ thì phí. Chỉ cần đừng để nó siết cổ con."
    scene bg_alley_rain with slowfade
    show ren work normal at p_mid with dissolve
    "Tôi đi bộ về quán. Trời bắt đầu mưa. Loại mưa chui vào giày."
    ren smile "Tôi thấy dễ chịu lạ lùng."
    call finish_ending("A", "Trang sổ dưới bình minh") from _call_finish_ending
    return

label ending_b:
    play music "audio/bgm_dread.wav" fadeout 1.5 fadein 1.5
    scene bg_throne_ledger with slowfade
    if caelen_safe:
        play sound "audio/sfx_chain.wav"
        "Tôi cầm lấy chùm chìa khóa. Nó vừa tay hơn cây chổi, vừa tay hơn cả con dao."
    else:
        "Họ mang Caelen đi. Tôi ở lại, một mình, với một dinh thự cháy dở và một cuốn sổ tôi đọc hiểu."
        "Tôi mua cậu ta về sau chín ngày. Tôi mặc cả. Cậu ta biết giá cuối cùng là bao nhiêu, vì tôi đã nói."
    show vespera curious at p_right
    show ren suit numb at p_left
    with dissolve
    vespera curious "Con chó hoang ngồi ghế. Chúng tôi giảm giá mười phần trăm cho người quen."
    ren numb "Tăng bốn mươi. Bà bán cho cả hai bên trong đêm đột kích. Tôi có số lô trên ống thuốc của Sera Bell."
    vespera mock "Và nếu tôi từ chối?"
    "Tôi không trả lời. Tôi mở một cuốn sách, và đọc. Hai phút một trang. Đến trang thứ tư, bà ta ngồi xuống."
    vespera bored "...Ba mươi lăm."
    ren numb "Bốn mươi. Và lần sau bà tới đúng giờ."
    hide vespera with dissolve
    scene cg_end_b_inversion at cg_drift with slowfade
    play music "audio/bgm_theme.wav" fadeout 2.0 fadein 2.0
    if blade == "cut":
        "Bức vẽ con thuyền vẫn nằm đâu đó trong tủ cũ. Có người hỏi có nên vứt đi không. Tôi bảo: tùy. Tôi nhận ra mình không nhớ nó vẽ gì."
    if marcus_trust >= 3:
        "Marcus đưa đơn xin nghỉ, viết tay, một dòng: “Tôi đã trông hai đứa trẻ.” Tôi ký. Tôi không tiễn. Sau này tôi thấy đôi găng của ông trong ngăn bàn mình, lót chì, đúng cỡ tay tôi."
    "Tôi cho sửa lại chiếc đồng hồ đứng trong thư phòng. Nó chạy tốt. Caelen đi ngang, dừng lại, nhìn nó chạy, và lần đầu tiên tôi thấy cậu ta trông thật sự sợ tôi."
    "Hội Mực Đen chưa bao giờ sổ sách gọn gàng đến thế. Varek Korv ký hợp đồng bảo vệ bến cảng. Các cây cầu có tên tôi. Bệnh viện cũng vậy."
    "Caelen giữ phòng cũ, trường cũ, họ cũ. Mọi thứ khác phải xin phép."
    caelen hurt "Tôi muốn ra phố chiều nay."
    ren numb "Với ai?"
    caelen "...Tôi nghĩ là..."
    ren numb "Cậu không nói “tôi nghĩ”."
    "Im lặng. Tôi nghe thấy câu đó bằng giọng của mình. Nó rất hợp."
    caelen hurt "Vâng, thưa ngài."
    ren numb "Tôi không cấm cậu. Tôi chỉ lo thôi."
    scene bg_throne_ledger with slowfade
    "Bà tôi mất vào mùa xuân. Ở viện dưỡng lão, y tá nói bà cứ hỏi đứa cháu phụ bếp của bà đâu rồi."
    "Tôi bảo họ ghi vào sổ: đã thanh toán đủ."
    call finish_ending("B", "Kẻ cầm sợi xích") from _call_finish_ending_1
    return

label ending_c:
    play music "audio/bgm_theme.wav" fadeout 1.5 fadein 1.5
    scene bg_dock_fog with slowfade
    show ren wounded tired at p_mid with dissolve
    "Black Sun tiếp quản dinh thự vào buổi trưa. Báo chí gọi đó là sáp nhập."
    "Không ai nhắc tới Caelen Vane. Tôi tới đồn cảnh sát, tới tòa báo, tới Cục Kiểm soát. Họ hỏi tôi có bằng chứng không."
    ren tired "Tôi có một câu chuyện."
    if evidence >= 10:
        "Tôi có cả giấy tờ. Nhưng người ta lật tới lật lui, rồi chỉ cho tôi thấy: tất cả các chữ ký đều là của tôi. Họ khuyên tôi, rất tử tế, là nên về nhà."
    "Họ cho tôi một ly nước, và chỉ lối ra."
    play sound "audio/sfx_chain.wav"
    "Mỗi đêm mưa, tôi ra bến số chín, nhìn chiếc đồng hồ. Ba phút. Cậu ta từng nói tôi luôn có ba phút."
    if watch_open:
        "Tôi mang lá thư của Elise trong túi áo. Bốn ngày, bà ấy viết. Tôi đợi bốn ngày. Rồi bốn tuần. Tôi bắt đầu hiểu một cậu bé dưới sân hiểu những gì."
    if devotion >= LE_THUOC_CAO:
        "Ông Hob cho tôi việc rửa nồi. Tôi rửa đến khi ông bảo dừng. Nếu ông không bảo, tôi không dừng. Ông học cách bảo dừng, mỗi tối, đúng chín giờ."
    else:
        "Ban ngày tôi rửa nồi cho ông Hob. Ông không hỏi. Có hôm ông đặt xuống một tô mì ở chỗ trống cạnh quầy, bốn đồng, để đến khi nguội rồi mới dọn đi."
    ren numb "Món nợ của tôi xóa sạch rồi. Không còn ai để đòi."
    "Tôi vẫn không biết đêm đầu tiên trong con hẻm đó, tôi có nên đi lối khác không. Tôi chỉ biết là tôi đã đi lối này, và đã không đi đến cùng."
    call finish_ending("C", "Món nợ không người đòi") from _call_finish_ending_2
    return

label ending_d:
    stop ambient fadeout 1.0
    play music "audio/bgm_theme.wav" fadeout 1.5 fadein 1.5
    "Cú thứ hai, tôi không thấy đau nữa."
    if devotion >= LE_THUOC_CAO:
        "Thật lạ. Tôi có thể tránh. Nhưng hình như tôi đã quên mất cơ thể này là của mình."
    else:
        "Tôi nghe tiếng Marcus ở rất xa, gọi tên ai đó. Không phải tên tôi. Tôi chưa từng cho ông ấy lý do để tới."
    play sound "audio/sfx_heart.wav"
    scene cg_bad_end_loss at cg_drift with slowfade
    play ambient "audio/amb_rain.wav" fadein 2.0
    "Còi hú dưới chân đồi. Bọn chúng bỏ chạy. Mưa dập dần ngọn lửa."
    caelen cry "Ren. Dậy đi. Tôi gọi anh rồi. Anh có ba phút."
    caelen cry "Hai phút."
    "Cậu ta lấy cuộn gạc trong túi áo tôi. Cậu ta chưa từng băng cho ai. Cậu ta băng ngược."
    caelen cry "...Nó vẫn cầm máu mà. Anh nói thế mà. Phải không?"
    "Chiếc đồng hồ vỡ mặt kính dừng ở phút thứ ba."
    if watch_open:
        "Khi mặt sau chiếc đồng hồ vỡ bật ra, có một mẩu giấy rơi xuống lòng bàn tay cậu ta. Cậu ta đọc nó dưới mưa. Mẹ cậu ta dặn hãy đưa đồng hồ cho người nào cậu ta tin."
        caelen cry "Con đưa rồi, mẹ. Con đưa rồi mà."
    if marcus_trust >= 3:
        "Marcus tìm thấy hai người lúc trời sáng. Ông ngồi xuống bậc thềm, tháo găng, và lần đầu tiên trong mười chín năm ông đến trễ."
    "Bà tôi nhận được một bó hoa đắt tiền, và một lá thư không có câu nào nhằm lấy lại thứ gì. Bà đọc rồi hỏi người đưa thư: “Cậu ấy đã ăn gì chưa?”"
    "Cậu ta ngồi đợi trong sân bốn ngày."
    call finish_ending("D", "Chiếc đồng hồ dừng lại") from _call_finish_ending_3
    return
